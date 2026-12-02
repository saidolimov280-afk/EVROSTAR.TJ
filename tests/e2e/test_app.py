"""EVROSTAR end-to-end tests (headless Chromium, Firebase replaced by in-page fakes).

Run:  pip install playwright && python -m playwright install chromium
      python tests/e2e/test_app.py
Covers: app registration by SMS (phone -> code -> profile -> purchase code),
website without registration, checkout prefill + code in WhatsApp text,
admin panel customers list, and that a phone-registered customer cannot open admin.
Registration is switched off by default (window.EVRO_REGISTRATION in index.html):
the registration tests switch it on, test_app_without_registration checks the default.
"""
import asyncio, functools, http.server, os, sys, threading, urllib.parse
from playwright.async_api import async_playwright

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PORT = 8765
BASE = f'http://127.0.0.1:{PORT}'
APP_UA = 'Mozilla/5.0 (Linux; Android 13; Pixel 7; wv) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36 EVROSTARApp/2'

# Fake Firebase SDK. Behaviour is driven by window.__FAKE set in an init script.
FAKE_APP = "export const getApps=()=>[];export const initializeApp=()=>({});"
FAKE_AUTH = r"""
const F=window.__FAKE||(window.__FAKE={});const subs=[];
const auth={currentUser:F.user||null};
export const getAuth=()=>auth;
export class RecaptchaVerifier{constructor(a,id,o){this.o=o||{};F.captchaSizes=(F.captchaSizes||[]).concat(this.o.size)}render(){setTimeout(()=>{F.captchaRendered=(F.captchaRendered||0)+1;if(!F.captchaUnticked)this.o.callback&&this.o.callback()},5);return Promise.resolve(1)}clear(){}}
export const onAuthStateChanged=(a,f)=>{subs.push(f);setTimeout(()=>f(auth.currentUser),10);return()=>{}};
const emit=()=>subs.forEach(f=>f(auth.currentUser));
export const signInWithPhoneNumber=async(a,phone,v)=>{if(F.failInvisible&&v.o.size==='invisible'){const e=new Error('captcha');e.code='auth/captcha-check-failed';throw e}F.sentTo=phone;return{confirm:async c=>{
  if(c!=='123456'){const e=new Error('bad');e.code='auth/invalid-verification-code';throw e}
  auth.currentUser={uid:'uidTEST1234567890',phoneNumber:phone,email:null,providerData:[{providerId:'phone'}]};emit()}}};
export const signInWithEmailAndPassword=async()=>{auth.currentUser={uid:'admin',email:'admin@example.com',providerData:[{providerId:'password'}]};emit()};
export const signOut=async()=>{auth.currentUser=null;emit()};
export const deleteUser=async()=>{F.deletedUser=true;auth.currentUser=null;emit()};
"""
FAKE_FS = r"""
const F=window.__FAKE||(window.__FAKE={});F.writes=F.writes||[];
export const getFirestore=()=>({});export const initializeFirestore=()=>({});
export const persistentLocalCache=()=>0;export const persistentMultipleTabManager=()=>0;
export const collection=(db,name)=>({name});export const doc=(a,b,c)=>(a&&a.name&&b===undefined)?{name:a.name,id:'auto'+Math.random().toString(36).slice(2,8)}:{name:b&&b.name?b.name:b,id:c||'auto'+Math.random().toString(36).slice(2,8)};
export const query=(c,...cs)=>({name:c.name,w:cs.filter(x=>x&&x.field)});export const where=(field,op,val)=>({field,val});export const limit=()=>0;export const orderBy=()=>0;export const serverTimestamp=()=>null;
const docs=n=>(F.data&&F.data[n]||[]).map((d,i)=>({id:d.id||String(i),data:()=>d}));
export const onSnapshot=(q,ok)=>{setTimeout(()=>ok({docs:docs(q.name)}),20);return()=>{}};
export const getDoc=async(r)=>{const d=(F.data&&F.data[r.name]||[]).find(x=>x.id===r.id);return{exists:()=>!!d,data:()=>d}};
export const setDoc=async(r,v)=>{F.writes.push({col:r.name,id:r.id,v})};
export const updateDoc=async()=>{};export const deleteDoc=async(r)=>{F.deletes=(F.deletes||[]).concat(r.name+'/'+r.id)};export const addDoc=async()=>{};export const getDocs=async(q)=>({docs:docs(q.name).filter(d=>(q.w||[]).every(w=>d.data()[w.field]===w.val))});
export const increment=n=>({__increment:n});
"""

failures = []
def check(cond, label):
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond:
        failures.append(label)

async def new_page(browser, ua=None, fake=None, init='', reg=False, **ctx_args):
    ctx = await browser.new_context(viewport={'width': 390, 'height': 844}, user_agent=ua or None, **ctx_args)
    page = await ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    await page.add_init_script(f'window.__FAKE={fake or "{}"};' + ('window.EVRO_REGISTRATION=true;' if reg else '') + init)

    async def route(r):
        u = r.request.url
        if u.startswith(BASE):
            await r.continue_(); return
        if 'gstatic.com/firebasejs' in u:
            body = FAKE_APP if 'firebase-app' in u else FAKE_AUTH if 'firebase-auth' in u else FAKE_FS if 'firestore' in u else ''
            await r.fulfill(status=200, content_type='application/javascript', body=body); return
        if 'wa.me' in u:
            await r.fulfill(status=204, body=''); return  # stay on the page so its state can be checked
        await r.abort()
    await page.route('**/*', route)
    return page, errors

async def skip_intro(page):
    if await page.locator('#entrySkip').count():
        try:
            await page.click('#entrySkip', timeout=3000)
        except Exception:
            pass
    await page.wait_for_timeout(600)

async def test_app_registration(browser):
    page, errors = await new_page(browser, APP_UA, reg=True)
    await page.goto(BASE + '/index.html')
    await page.wait_for_timeout(800)
    check(await page.locator('#evroGate:visible').count() == 0, 'gate waits for the welcome video')
    await skip_intro(page)
    check(await page.locator('#gPhoneStep:visible').count() == 1, 'app shows phone step')
    check(await page.evaluate('window.__FAKE.captchaSizes[0]') == 'invisible' and await page.locator('#gRecaptcha.gCaptchaOn').count() == 0,
          'no "I am not a robot" checkbox by default (invisible check)')
    await page.fill('#gPhone', '12345')
    await page.click('#gSend')
    check('9' in await page.inner_text('#gErr1'), 'short number rejected')
    await page.fill('#gPhone', '90 000 0001')
    check(await page.input_value('#gPhone') == '900000001', 'phone field keeps digits only')
    await page.click('#gSend')
    await page.wait_for_selector('#gCodeStep:visible')
    check(await page.evaluate('window.__FAKE.sentTo') == '+992900000001', 'code sent to +992 number')
    await page.fill('#gCode', '111111')
    await page.wait_for_timeout(300)
    check(len(await page.inner_text('#gErr2')) > 0, 'wrong code rejected')
    await page.fill('#gCode', '123456')
    await page.wait_for_selector('#gProfileStep:visible')
    await page.click('#gFinish')
    check(await page.locator('#gProfileStep:visible').count() == 1
          and await page.evaluate("!document.getElementById('gName').checkValidity()"), 'profile requires a name')
    await page.fill('#gName', 'Алӣ Валиев')
    await page.select_option('#gCity', 'Ҳисор')
    await page.click('#gFinish')
    await page.wait_for_selector('#gDoneStep:visible')
    code = await page.inner_text('#gMyCode')
    check(bool(__import__('re').fullmatch(r'EVRO-[A-Z2-9]{6}', code)), f'purchase code issued ({code})')
    writes = await page.evaluate('window.__FAKE.writes.filter(w=>w.col==="customers")')
    check(len(writes) == 1 and writes[0]['v']['phone'] == '+992900000001' and writes[0]['v']['code'] == code, 'profile saved to customers')
    await page.click('#gToShop')
    await page.wait_for_timeout(300)
    check(await page.locator('#evroGate:visible').count() == 0, 'gate closes')
    check(code in await page.inner_text('#evroCodeChip'), 'code chip shown')
    check(await page.input_value('#customerName') == 'Алӣ Валиев', 'checkout name prefilled')
    check(await page.input_value('#customerPhone') == '+992900000001', 'checkout phone prefilled')
    check(not errors, 'no page errors in app: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_captcha_required(browser):
    page, errors = await new_page(browser, APP_UA, '{failInvisible:true,captchaUnticked:true}', reg=True)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.fill('#gPhone', '900000001')
    await page.click('#gSend')
    await page.wait_for_timeout(300)
    check(await page.locator('#gRecaptcha.gCaptchaOn').count() == 1 and 'робот' in (await page.inner_text('#gErr1')).lower(),
          'if the invisible check fails, the checkbox appears')
    await page.click('#gSend')
    await page.wait_for_timeout(200)
    check(not await page.evaluate('window.__FAKE.sentTo'), 'code is not sent until the checkbox is ticked')
    await page.context.close()

async def test_account_page(browser):
    fake = ('{user:{uid:"uidTEST1234567890",phoneNumber:"+992900000001",providerData:[{providerId:"phone"}]},'
            'data:{customers:[{id:"uidTEST1234567890",name:"Алӣ",phone:"+992900000001",city:"Ҳисор",code:"EVRO-ABCDEF"}],'
            'orders:[{id:"ord1",no:"AB12CD",uid:"uidTEST1234567890",status:"done",total:5000,items:[{name:"Инвертор 5кВт",qty:1}],createdAt:{seconds:1767225600},statusAt:{seconds:1767225600}},'
            '{id:"ord2",no:"ZZ99ZZ",uid:"someoneElse",status:"new",total:1,items:[{name:"Бегона",qty:1}]}]}}')
    page, errors = await new_page(browser, APP_UA, fake, reg=True)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.click('#g3AccountLink')  # home card replaces the floating chip on the home screen
    await page.wait_for_selector('#account:visible')
    await page.wait_for_selector('.accOrder')
    txt = await page.inner_text('#account')
    check('EVRO-ABCDEF' in txt and 'Алӣ' in txt, 'account shows profile and code')
    check('AB12CD' in txt and 'Расонида шуд' in txt, 'account lists own order with status')
    check('ZZ99ZZ' not in txt, 'account hides other customers orders')
    check('Кафолат то 01.01.2027' in txt, 'warranty end date shown for delivered order')
    await page.wait_for_timeout(900)
    check(await page.locator('#evroCodeChip:visible').count() == 0, 'code chip hidden on account page')
    await page.screenshot(path='/tmp/claude-0/-home-claude-evrostar-tj/b52afe6b-1fc9-5b08-9122-35f54a10a685/scratchpad/account.png') if os.environ.get('EVRO_SHOTS') else None
    check(await page.locator('#account a[href="/privacy.html"]').count() == 1, 'privacy link on account page')
    await page.click('#accDeleteBtn')
    check(not await page.evaluate('!!window.__FAKE.deletedUser'), 'first tap only asks to confirm deletion')
    await page.click('#accDeleteBtn')
    await page.wait_for_timeout(300)
    check(await page.evaluate('!!window.__FAKE.deletedUser') and 'customers/uidTEST1234567890' in await page.evaluate('window.__FAKE.deletes||[]'),
          'second tap deletes profile and account')
    await page.context.close()
    page, errors = await new_page(browser, APP_UA, fake, reg=True)
    await page.goto(BASE + '/index.html#account')
    await skip_intro(page)
    await page.wait_for_selector('#accLogoutBtn')
    await page.click('#accLogoutBtn')
    await page.wait_for_timeout(300)
    check(await page.locator('#evroCodeChip').count() == 0 and 'Ворид шудан' in await page.inner_text('#account'), 'logout clears the account')
    check(not errors, 'no page errors on account: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_returning_customer(browser):
    fake = ('{user:{uid:"uidTEST1234567890",phoneNumber:"+992900000001",providerData:[{providerId:"phone"}]},'
            'data:{customers:[{id:"uidTEST1234567890",name:"Алӣ",phone:"+992900000001",code:"EVRO-ABCDEF"}],'
            'products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}],'
            'orders:[{id:"ord1",no:"AB12CD",uid:"uidTEST1234567890",status:"done",total:5000,items:[{name:"Инвертор 5кВт",qty:1}],createdAt:{seconds:1767225600},statusAt:{seconds:1767225600}},'
            '{id:"ord2",no:"ZZ99ZZ",uid:"someoneElse",status:"new",total:1,items:[{name:"Бегона",qty:1}]}]}}')
    cart = "try{localStorage.setItem('evrostar_cart',JSON.stringify([{id:'p1',name:'Панели офтобӣ 630W',price:950,qty:1}]))}catch(e){}"
    page, errors = await new_page(browser, APP_UA, fake, cart, reg=True)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(400)
    check(await page.locator('#evroGate:visible').count() == 0, 'registered customer is not asked again')
    check('EVRO-ABCDEF' in await page.inner_text('#evroCodeChip'), 'saved code shown to returning customer')
    check((await page.inner_text('#g3Code')) == 'EVRO-ABCDEF' and await page.locator('#g3Guest').is_hidden(), 'home card shows purchase code')
    check(await page.locator('.g3Cat.promo-open').count() == 12, 'home shows 12 category buttons')
    # Checkout: the WhatsApp order text carries the purchase code and the verified phone.
    wa = []
    page.on('request', lambda r: wa.append(r.url) if 'wa.me' in r.url else None)
    await page.evaluate("location.hash='#cart'")
    await page.wait_for_selector('#customerAddress:visible')
    await page.fill('#customerAddress', 'Ҳисор, кӯчаи 1')
    await page.evaluate("document.getElementById('order').click()")
    await page.wait_for_timeout(5000)
    text = urllib.parse.unquote(wa[-1]) if wa else ''
    check('EVRO-ABCDEF' in text and '+992900000001' in text, 'WhatsApp order includes purchase code')
    ow = await page.evaluate('window.__FAKE.writes.filter(w=>w.col==="orders").map(w=>w.v)')
    check(bool(ow) and ow[-1].get('uid') == 'uidTEST1234567890' and ow[-1].get('customerCode') == 'EVRO-ABCDEF', 'order saved with customer uid and code')
    await page.context.close()

async def test_privacy_page(browser):
    page, errors = await new_page(browser)
    r = await page.goto(BASE + '/privacy.html')
    txt = await page.inner_text('body')
    check(r.ok and 'Сиёсати махфият' in txt and 'Политика конфиденциальности' in txt and 'Нест кардани аккаунт' in txt,
          'privacy policy page (tg + ru, account deletion section)')
    check(not errors, 'no page errors on privacy page')
    await page.context.close()
    page, errors = await new_page(browser, APP_UA, reg=True)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    check(await page.locator('#evroGate .gConsent a[href^="/privacy.html"]').count() == 1, 'registration shows privacy consent link')
    await page.context.close()

async def test_app_without_registration(browser):
    # Default setting: registration is off, the app opens straight to the shop.
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}]}}'
    cart = "try{localStorage.setItem('evrostar_cart',JSON.stringify([{id:'p1',name:'Панели офтобӣ 630W',price:950,qty:1}]))}catch(e){}"
    page, errors = await new_page(browser, APP_UA, fake, cart)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(600)
    check(await page.locator('#evroGate').count() == 0, 'app does not ask to register when registration is off')
    check(await page.locator('#evroCodeChip').count() == 0, 'no purchase code chip when registration is off')
    card = await page.inner_text('#g3Card')
    check('Ҳама чиз барои барқи офтобӣ' in card and 'ворид' not in card.lower(), 'home card has no sign-in text')
    check(await page.get_attribute('#g3GetApp', 'href') == '#catalog' and 'каталог' in (await page.inner_text('#g3GetApp')).lower(),
          'home card button opens the catalog')
    await page.evaluate("location.hash='#account'")
    await page.wait_for_selector('#account:visible')
    check('Ворид шудан' not in await page.inner_text('#account') and (await page.inner_text('#accountTitle')).strip() == 'Профил',
          'profile page has no login')
    wa = []
    page.on('request', lambda r: wa.append(r.url) if 'wa.me' in r.url else None)
    await page.evaluate("location.hash='#cart'")
    await page.wait_for_selector('#customerAddress:visible')
    await page.fill('#customerName', 'Алӣ')
    await page.fill('#customerPhone', '+992 900 000 001')
    await page.fill('#customerAddress', 'Ҳисор, кӯчаи 1')
    await page.evaluate("document.getElementById('order').click()")
    await page.wait_for_timeout(5000)
    text = urllib.parse.unquote(wa[-1]) if wa else ''
    check(bool(text) and 'EVRO-' not in text and 'Коди харидор' not in text and 'Алӣ' in text, 'WhatsApp order works and has no purchase code')
    check(not errors, 'no page errors in app without registration: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_website_has_no_gate(browser):
    page, errors = await new_page(browser)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(500)
    check(await page.locator('#evroGate').count() == 0, 'public website does not ask to register')
    bg = await page.evaluate('getComputedStyle(document.body).backgroundColor')
    check(bg == 'rgb(242, 243, 245)', 'light background applied')
    check(not errors, 'no page errors on website: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_admin(browser):
    fake = ('{data:{customers:[{id:"u1",name:"Алӣ",phone:"+992900000001",city:"Ҳисор",code:"EVRO-ABCDEF"},'
            '{id:"u2",name:"Бобо",phone:"+992900000002",city:"Душанбе",code:"EVRO-ZZZZZZ"}]}}')
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/admin.html')
    await page.fill('#email', 'admin@example.com')
    await page.fill('#password', 'x')
    await page.click('#loginBtn')
    await page.wait_for_selector('#customersBox:visible')
    await page.wait_for_timeout(200)
    txt = await page.inner_text('#customerList')
    check('EVRO-ABCDEF' in txt and 'EVRO-ZZZZZZ' in txt, 'admin sees registered customers')
    await page.fill('#customerSearch', 'zzzz')
    txt = await page.inner_text('#customerList')
    check('EVRO-ZZZZZZ' in txt and 'EVRO-ABCDEF' not in txt, 'admin search by code')
    check(not errors, 'no page errors in admin: ' + '; '.join(errors[:3]))
    await page.context.close()

    fake2 = '{user:{uid:"c1",phoneNumber:"+992900000001",email:null,providerData:[{providerId:"phone"}]}}'
    page, errors = await new_page(browser, None, fake2)
    await page.goto(BASE + '/admin.html')
    await page.wait_for_timeout(500)
    check(await page.locator('#adminBox:visible').count() == 0 and await page.locator('#customersBox:visible').count() == 0,
          'phone-registered customer cannot open admin')
    await page.context.close()

async def test_empty_categories_and_stock_warning(browser):
    # Shop: a category without products is hidden, so customers never open an empty list.
    fake = ('{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"},'
            '{id:"p2",name:"Аккумулятор 12V",price:300,category:"battery"}]}}')
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(400)
    hidden = lambda sel: page.locator(sel + '.catEmpty').count()
    check(await hidden('.categoryChip[data-category="stabilizer"]') == 1 and await hidden('.g3Cat[data-category="stabilizer"]') == 1,
          'empty category (stabilizers) is hidden')
    check(await hidden('.categoryChip[data-category="battery"]') == 0 and await hidden('.categoryChip[data-category="panels"]') == 0,
          'categories with products stay visible')
    check(await hidden('.categoryChip[data-category="all"]') == 0, '"all" chip is never hidden')
    check(not errors, 'no page errors with hidden categories: ' + '; '.join(errors[:3]))
    await page.context.close()
    # Admin: products without a stock status are flagged.
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/admin.html')
    await page.fill('#email', 'admin@example.com')
    await page.fill('#password', 'x')
    await page.click('#loginBtn')
    await page.wait_for_selector('#listBox:visible')
    await page.wait_for_timeout(200)
    txt = await page.inner_text('#productList')
    check('Наличие не указано у 1' in txt, 'admin flags products without stock status')
    check(not errors, 'no page errors in admin product list: ' + '; '.join(errors[:3]))
    await page.context.close()

def make_xlsx(rows):
    """A minimal real .xlsx (zip + XML, deflate) with shared strings, like Excel writes."""
    import io, zipfile
    from xml.sax.saxutils import escape
    strings = []
    def cell(ref, v):
        if isinstance(v, (int, float)):
            return f'<c r="{ref}"><v>{v}</v></c>'
        strings.append(v)
        return f'<c r="{ref}" t="s"><v>{len(strings) - 1}</v></c>'
    sheet_rows = ''.join(f'<row r="{i + 1}">' + ''.join(cell(chr(65 + j) + str(i + 1), v) for j, v in enumerate(r)) + '</row>'
                         for i, r in enumerate(rows))
    ns = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
    rel = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
    files = {
        '[Content_Types].xml': '<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"/>',
        'xl/workbook.xml': f'<?xml version="1.0"?><workbook xmlns="{ns}" xmlns:r="{rel}"><sheets><sheet name="Товары" sheetId="1" r:id="rId1"/></sheets></workbook>',
        'xl/_rels/workbook.xml.rels': '<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                                      '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/></Relationships>',
        'xl/worksheets/sheet1.xml': f'<?xml version="1.0"?><worksheet xmlns="{ns}"><sheetData>{sheet_rows}</sheetData></worksheet>',
        'xl/sharedStrings.xml': f'<?xml version="1.0"?><sst xmlns="{ns}">' + ''.join(f'<si><t>{escape(s)}</t></si>' for s in strings) + '</sst>',
    }
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)
    return buf.getvalue()

async def test_admin_import(browser):
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}]}}'
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/admin.html')
    await page.fill('#email', 'admin@example.com')
    await page.fill('#password', 'x')
    await page.click('#loginBtn')
    await page.wait_for_selector('#importBox:visible')
    await page.wait_for_timeout(200)
    # Rows pasted from Excel (tab-separated): one new, one existing (price/stock update), one broken.
    await page.fill('#importText', 'Название\tЦена\tКатегория\tНаличие\n'
                                   'Стабилизатор 10 кВт\t1 200\tСтабилизаторы\tесть\n'
                                   'панели офтобӣ 630W\t990\t\tнет\n'
                                   '\tабв\t\t\n')
    await page.click('#importCheck')
    txt = await page.inner_text('#importPreview')
    check('Новых: 1' in txt and 'обновится: 1' in txt and 'с ошибкой: 1' in txt, 'import preview: 1 new, 1 update, 1 error')
    await page.click('#importSave')
    await page.wait_for_timeout(300)
    new = await page.evaluate('window.__FAKE.writes.filter(w=>w.col==="products").map(w=>w.v)')
    check(len(new) == 1 and new[0]['name'] == 'Стабилизатор 10 кВт' and new[0]['price'] == 1200
          and new[0]['category'] == 'stabilizer' and new[0]['availability'] == 'in_stock', 'import saves the new product with parsed fields')
    check('Добавлено: 1, обновлено: 1' in await page.inner_text('#importStatus'), 'import reports added and updated')
    # A real .xlsx file.
    data = make_xlsx([['Название', 'Цена', 'Категория', 'Количество'],
                      ['Камера AOV 4G', 550, 'Камеры', 3], ['Телевизор 43"', 2500, 'ТВ / Электроника', 0]])
    await page.set_input_files('#importFile', files=[{'name': 'tovary.xlsx', 'mimeType': 'application/octet-stream', 'buffer': data}])
    await page.wait_for_timeout(500)
    txt = await page.inner_text('#importPreview')
    check('Новых: 2' in txt and 'Камера AOV 4G' in txt and 'TV / Электроника\tнет' in txt and 'Камеры\tесть' in txt,
          'import reads .xlsx (categories and stock from quantity)')
    check(not errors, 'no page errors in admin import: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_share_links(browser):
    fake = ('{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"},'
            '{id:"p2",name:"Аккумулятор 12V",price:300,category:"battery"}]}}')
    page, errors = await new_page(browser, None, fake)
    # Only p1 has a share page (made by scripts/build_share.py); p2 was added today.
    await page.route('**/p/pages.json', lambda r: r.fulfill(status=200, content_type='application/json', body='{"ids":["p1"],"images":{}}'))
    await page.goto(BASE + '/index.html#catalog')
    await skip_intro(page)
    await page.wait_for_timeout(500)
    await page.evaluate("location.hash='#catalog'")
    await page.wait_for_selector('#products button.details.productName[data-id="p1"]')
    await page.click('#products button.details.productName[data-id="p1"]')
    await page.wait_for_selector('#detailBody .productShare a')
    wa = await page.get_attribute('#detailBody .productShare a[href*="wa.me"]', 'href') or ''
    check('%2Fp%2Fp1.html' in wa, 'WhatsApp share uses the product page with photo and price')
    await page.evaluate("document.getElementById('detail').close()")
    await page.click('#products button.details.productName[data-id="p2"]')
    await page.wait_for_timeout(200)
    wa2 = await page.get_attribute('#detailBody .productShare a[href*="wa.me"]', 'href') or ''
    check('product%3Dp2' in wa2 and '%2Fp%2Fp2.html' not in wa2, 'product without a page yet shares the normal link')
    check(not errors, 'no page errors with share links: ' + '; '.join(errors[:3]))
    await page.context.close()
    # GitHub Pages answers a missing /p/<id>.html with 404.html, which opens the product in the shop.
    page, errors = await new_page(browser, None, fake)
    body = open(os.path.join(ROOT, '404.html'), encoding='utf-8').read()
    await page.route('**/p/zz9.html', lambda r: r.fulfill(status=404, content_type='text/html', body=body))
    await page.goto(BASE + '/p/zz9.html')
    await page.wait_for_url('**/?product=zz9', timeout=5000)
    check(page.url.endswith('/?product=zz9'), 'missing share page opens the product in the shop')
    await page.context.close()

async def test_visit_stats(browser):
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}]}}'
    # Service workers off: after a reload the page's fake Firebase must still be used.
    page, errors = await new_page(browser, APP_UA, fake, service_workers='block')
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(500)
    stats = lambda: page.evaluate('(window.__FAKE.writes||[]).filter(w=>w.col==="stats").map(w=>Object.keys(w.v)[0])')
    s = await stats()
    check(s.count('visits') == 1 and s.count('app') == 1, 'visit from the app counted once')
    check(s.count('appNew') == 1, 'first open of the installed app counted (new install)')
    await page.evaluate("location.hash='#catalog'")
    for _ in range(2):
        await page.click('#products button.details.productName[data-id="p1"]')
        await page.wait_for_timeout(200)
        await page.evaluate("document.getElementById('detail').close()")
    check((await stats()).count('views') == 1, 'product view counted once per visit')
    await page.evaluate("document.querySelector('a[href*=\"wa.me/992405555530\"]').click()")
    await page.wait_for_timeout(300)
    check((await stats()).count('wa') == 1, 'tap on the shop WhatsApp counted')
    day = await page.evaluate('window.__FAKE.writes.find(w=>w.col==="stats").id') or ''
    check(len(day) == 10 and day[4] == '-' and day[7] == '-', 'counters are kept per day')
    await page.reload()
    await skip_intro(page)
    await page.wait_for_selector('#products button.details.productName[data-id="p1"]', state='attached')  # database loaded
    await page.wait_for_timeout(300)
    check(await page.evaluate('Array.isArray(window.__FAKE.writes)') and (await stats()).count('visits') == 0,
          'second visit the same day is not counted again')
    check((await stats()).count('appNew') == 0, 'the same phone is not counted as a new install again')
    check(not errors, 'no page errors with visit counters: ' + '; '.join(errors[:3]))
    await page.context.close()

TG_SDK = ("window.__TG={calls:[],back:false};window.Telegram={WebApp:{"
          "ready(){__TG.calls.push('ready')},expand(){__TG.calls.push('expand')},disableVerticalSwipes(){},"
          "setHeaderColor(c){__TG.calls.push('header:'+c)},setBackgroundColor(){},setBottomBarColor(){},"
          "openLink(u){__TG.calls.push('link:'+u)},openTelegramLink(u){__TG.calls.push('tglink:'+u)},"
          "BackButton:{show(){__TG.back=true},hide(){__TG.back=false},onClick(f){__TG.onBack=f}}}};")
TG_UA = 'Mozilla/5.0 (Linux; Android 13; Pixel 7; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/120.0 Mobile Safari/537.36'

async def test_telegram_mini_app(browser):
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}]}}'
    cart = "try{localStorage.setItem('evrostar_cart',JSON.stringify([{id:'p1',name:'Панели офтобӣ 630W',price:950,qty:1}]))}catch(e){}"
    page, errors = await new_page(browser, TG_UA, fake, cart, service_workers='block')
    await page.route('https://telegram.org/js/telegram-web-app.js',
                     lambda r: r.fulfill(status=200, content_type='application/javascript', body=TG_SDK))
    navigations = []
    page.on('request', lambda r: navigations.append(r.url) if 'wa.me' in r.url else None)
    await page.goto(BASE + '/index.html?tg=1#tgWebAppData=query_id%3DAAA%26auth_date%3D1&tgWebAppVersion=8.0'
                    '&tgWebAppPlatform=android&tgWebAppThemeParams=%7B%22bg_color%22%3A%22%23000000%22%7D')
    await skip_intro(page)
    await page.wait_for_timeout(600)
    params = await page.evaluate("JSON.parse(sessionStorage.getItem('__telegram__initParams')||'{}')")
    check('tgWebApp' not in page.url and params.get('tgWebAppPlatform') == 'android'
          and params.get('tgWebAppData', '').startswith('query_id=AAA'), 'Telegram launch data kept for its script, address cleared')
    calls = await page.evaluate('window.__TG.calls')
    check('ready' in calls and 'expand' in calls and 'header:#06110d' in calls, 'mini app is opened full height in shop colours')
    check('EVROSTAR.apk' in (await page.get_attribute('#g3GetApp', 'href') or ''), 'Telegram on Android: home card button downloads the app')
    await page.evaluate("document.getElementById('g3GetApp').click()")
    await page.evaluate("document.querySelector('.installStrip [data-install]').click()")
    await page.wait_for_timeout(300)
    apk = [c for c in await page.evaluate('window.__TG.calls') if c.startswith('link:') and c.endswith('EVROSTAR.apk')]
    check(len(apk) == 2 and await page.locator('.installStrip').is_visible(), 'app download opens outside Telegram (home card and install strip)')
    check(await page.evaluate("(()=>{const l=[...document.querySelectorAll('.tgBotLink')];return l.length>0&&l.every(e=>getComputedStyle(e).display==='none')})()"),
          'link to the bot is hidden inside the bot')
    await page.evaluate("location.hash='#catalog'")
    await page.wait_for_timeout(200)
    on_catalog = await page.evaluate('window.__TG.back')
    await page.evaluate('window.__TG.onBack()')
    await page.wait_for_timeout(300)
    check(on_catalog and not await page.evaluate('window.__TG.back'), "Telegram's back button goes back to the home page")
    await page.evaluate("document.querySelector('a[href*=\"wa.me/992405555530\"]').click()")
    await page.wait_for_timeout(300)
    calls = await page.evaluate('window.__TG.calls')
    check(any(c.startswith('link:https://wa.me/992405555530') for c in calls) and not navigations,
          'WhatsApp link opens outside Telegram')
    await page.evaluate("location.hash='#cart'")
    await page.wait_for_selector('#customerAddress:visible')
    await page.fill('#customerName', 'Алӣ')
    await page.fill('#customerPhone', '+992 900 000 001')
    await page.fill('#customerAddress', 'Ҳисор, кӯчаи 1')
    await page.evaluate("document.getElementById('order').click()")
    await page.wait_for_timeout(1500)
    calls = await page.evaluate('window.__TG.calls')
    order = [urllib.parse.unquote(c) for c in calls if c.startswith('link:https://wa.me/992405555530?text=')]
    check(bool(order) and 'Алӣ' in order[-1] and not navigations, 'order from Telegram opens WhatsApp with the order text')
    check(not errors, 'no page errors in Telegram: ' + '; '.join(errors[:3]))
    await page.context.close()
    # A normal browser is not affected: no Telegram script, links work as before.
    page, errors = await new_page(browser, None, fake)
    asked = []
    page.on('request', lambda r: asked.append(r.url) if 'telegram.org' in r.url else None)
    await page.goto(BASE + '/index.html')
    await page.wait_for_timeout(600)
    check(not asked and await page.evaluate('window.evroInTelegram === false'), 'website outside Telegram does not load Telegram code')
    check(await page.locator('a[href="https://t.me/evrostar_tj_bot"]').count() >= 2, 'website links to the Telegram bot (shop card in Profile and contacts)')
    await page.context.close()
    # Telegram on iPhone: nothing to install, the home card opens the catalog.
    ios = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148'
    page, errors = await new_page(browser, ios, fake, service_workers='block')
    await page.route('https://telegram.org/js/telegram-web-app.js',
                     lambda r: r.fulfill(status=200, content_type='application/javascript', body=TG_SDK))
    await page.goto(BASE + '/index.html?tg=1#tgWebAppPlatform=ios&tgWebAppVersion=8.0')
    await skip_intro(page)
    await page.wait_for_timeout(500)
    check(await page.get_attribute('#g3GetApp', 'href') == '#catalog' and not await page.locator('.installStrip').is_visible(),
          'Telegram on iPhone: no app offer, home card opens the catalog')
    await page.context.close()

IOS_SAFARI = ('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) '
              'Version/17.0 Mobile/15E148 Safari/604.1')

async def test_iphone(browser):
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"solar"}]}}'
    # Safari on iPhone: «Насб кардан» explains how to put the EVROSTAR icon on the home screen.
    page, errors = await new_page(browser, IOS_SAFARI, fake, service_workers='block')
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(500)
    check(await page.locator('link[rel="apple-touch-icon"][href="/apple-touch-icon.png"]').count() == 1
          and await page.locator('meta[name="apple-mobile-web-app-capable"]').count() == 1, 'iPhone home-screen icon and app mode')
    await page.click('#g3GetApp')
    await page.wait_for_selector('#installHelp[open]')
    help_text = await page.inner_text('#installInstructions')
    check('Safari' in help_text and 'Домой' in help_text and page.url.endswith('/index.html'), 'iPhone: install button shows the home-screen steps')
    stats = await page.evaluate('(window.__FAKE.writes||[]).filter(w=>w.col==="stats").map(w=>Object.keys(w.v)[0])')
    check(stats.count('install') == 1, 'tap on install is counted')
    check(not errors, 'no page errors on iPhone: ' + '; '.join(errors[:3]))
    await page.context.close()
    # Telegram on iPhone (Bot API 8.0+): the strip offers «add to home screen» through Telegram.
    sdk = TG_SDK.replace("BackButton:", "isVersionAtLeast(v){return true},addToHomeScreen(){__TG.calls.push('homescreen')},"
                                         "checkHomeScreenStatus(f){f('missed')},onEvent(){},BackButton:")
    page, errors = await new_page(browser, IOS_SAFARI, fake, service_workers='block')
    await page.route('https://telegram.org/js/telegram-web-app.js',
                     lambda r: r.fulfill(status=200, content_type='application/javascript', body=sdk))
    await page.goto(BASE + '/index.html?tg=1#tgWebAppPlatform=ios&tgWebAppVersion=8.0')
    await skip_intro(page)
    await page.wait_for_timeout(600)
    btn = page.locator('.installStrip [data-home-screen]')
    check(await page.locator('.installStrip').is_visible() and (await btn.inner_text()).strip() == 'Ба экрани асосӣ илова кардан',
          'Telegram on iPhone: offer to add EVROSTAR to the home screen')
    await btn.click()
    await page.wait_for_timeout(200)
    check('homescreen' in await page.evaluate('window.__TG.calls') and not await page.locator('#installHelp[open]').count(),
          'Telegram adds the icon (no Safari steps inside Telegram)')
    check(not errors, 'no page errors in Telegram on iPhone: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_admin_duplicates(browser):
    # The whole catalogue was imported a second time: the admin deletes the copies in one tap, keeping the one with a photo.
    fake = ('{data:{products:['
            '{id:"orig",name:"Панели офтобӣ 630W",price:950,image:"https://evrostarshop.com/p/orig.jpg",createdAt:1000},'
            '{id:"copy",name:"Панели офтобӣ 630W",price:950,image:"",createdAt:5000},'
            '{id:"old",name:"Камера AOV",price:550,createdAt:2000},'
            '{id:"old2",name:"камера  AOV",price:550,createdAt:9000},'
            '{id:"cam",name:"Камераи офтобии AOV бо 5 линза",price:800,image:"https://evrostarshop.com/assets/products/aov-5-lens-solar.jpg"}]}}')
    page, errors = await new_page(browser, None, fake)
    page.on('dialog', lambda d: asyncio.ensure_future(d.accept()))
    await page.goto(BASE + '/admin.html')
    await page.fill('#email', 'admin@example.com')
    await page.fill('#password', 'x')
    await page.click('#loginBtn')
    await page.wait_for_selector('#dupFix', timeout=5000)
    check('(2)' in await page.inner_text('#dupFix'), 'admin warns about 2 products added twice')
    await page.click('#dupFix')
    await page.wait_for_timeout(400)
    deletes = await page.evaluate('window.__FAKE.deletes||[]')
    check('products/copy' in deletes and 'products/old2' in deletes, 'the copies are deleted (no photo / newer)')
    check(not any(d in deletes for d in ('products/orig', 'products/old', 'products/cam')), 'originals and the new camera stay')
    # Import never adds a name that already exists, even with different letter case.
    await page.fill('#importText', 'Название\tЦена\nпанели офтобӣ 630W\t990\n')
    await page.click('#importCheck')
    await page.click('#importSave')
    await page.wait_for_timeout(300)
    added = await page.evaluate('window.__FAKE.writes.filter(w=>w.col==="products").length')
    check(added == 0 and 'обновлено: 1' in await page.inner_text('#importStatus'), 'import updates an existing name instead of adding it again')
    check(not errors, 'no page errors in admin duplicates: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_market_home(browser):
    # Light home screen like a big online shop: search first, category icons, all menu labels shown.
    fake = '{data:{products:[{id:"p1",name:"Панели офтобӣ 630W",price:950,availability:"in_stock",category:"panels"}]}}'
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(400)
    order = await page.evaluate("""() => ['.homeSearch', '.evroAd', '.g3Cats', '.homePromo', '.homeActions', '.g3Card']
        .map(s => document.querySelector('#home ' + s).getBoundingClientRect().top)""")
    check(order == sorted(order), 'home: search, EVROSTAR advert, categories, banners, quick cards, app card — in this order')
    ad = page.locator('#home .evroAd')
    check(await ad.locator('a[href="#catalog"]').count() == 1 and await ad.locator('a[href^="https://wa.me/992405555530"]').count() == 1
          and await ad.locator('.evroAdProd').count() == 3, 'advert: three EVROSTAR products, catalogue and WhatsApp buttons')
    check(await page.locator('#home .homeLatest, #newProducts').count() == 0, 'no «new products» list on the home screen')
    check(await page.locator('#homeSavedSystem').count() == 0, 'no saved calculation on the home screen')
    check(await page.locator('.g3Cat .g3Ico').count() == 13, 'every category has its own icon')
    labels = await page.evaluate("""() => [...document.querySelectorAll('.bottomNav a > span:not(.navBadge)')]
        .map(s => { const r = s.getBoundingClientRect(); return r.width > 20 && r.height > 8 })""")
    check(len(labels) == 5 and all(labels), 'menu shows the names of all five buttons')
    check(not await page.locator('#badge').is_visible(), 'empty cart: no number on the cart button')
    await page.evaluate("location.hash='#catalog'")
    await page.wait_for_timeout(300)
    await page.click('#products .add')
    await page.wait_for_timeout(200)
    check(await page.locator('#badge').is_visible() and (await page.locator('#badge').inner_text()) == '1', 'cart number appears after adding')
    await page.evaluate("location.hash='#home'")
    await page.wait_for_timeout(300)
    await page.click('#homeDiscounts')
    await page.wait_for_timeout(300)
    check(await page.evaluate("location.hash") == '#catalog', 'discounts card opens the catalogue')
    manifest = await page.evaluate("fetch('/manifest.webmanifest').then(r => r.json())")
    check(any(i.get('purpose') == 'maskable' for i in manifest['icons']) and manifest['theme_color'] == '#ffffff',
          'app icon for phones (maskable) and light colours in the manifest')
    check(not errors, 'no page errors on the new home screen: ' + '; '.join(errors))

async def test_product_groups(browser):
    # Hybrid inverters, solar floodlights and chargers have their own groups (found by name), «Other» keeps the rest.
    fake = ('{data:{products:['
            '{id:"h1",name:"Инвертори гибридии EVROSTAR 6.2KW 48V",price:4000,availability:"in_stock",category:"solar"},'
            '{id:"i1",name:"Инвертор ва пуркунандаи Energycity EN-1000C UPS",price:900,availability:"in_stock",category:"solar"},'
            '{id:"i2",name:"Инвертори Himastar 1000W",price:700,availability:"in_stock",category:"solar"},'
            '{id:"f1",name:"Прожектори офтобӣ — 4 модули COB",price:250,availability:"in_stock",category:"other"},'
            '{id:"c1",name:"Пуркунандаи аккумулятор 12/24V — 10A",price:150,availability:"in_stock",category:"other"},'
            '{id:"c2",name:"Пуркунандаи интеллектуалии аккумулятор FON-1206D",price:200,availability:"in_stock",category:"solar"},'
            '{id:"o1",name:"Инвертори автомобилии LONY LY-220",price:300,availability:"in_stock",category:"other"},'
            '{id:"o2",name:"Повербанк LiFePO₄ 500W",price:2500,availability:"in_stock",category:"other"}]}}')
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.wait_for_timeout(400)
    shown = lambda c: page.locator(f'.g3Cat[data-category="{c}"]:not(.catEmpty)').count()
    check(await shown('hybrid') == 1 and await shown('floodlights') == 1 and await shown('chargers') == 1 and await shown('tv') == 0,
          'home shows tiles for hybrid inverters, floodlights and chargers; empty TV stays hidden')
    await page.evaluate("location.hash='#catalog'")
    await page.wait_for_timeout(300)
    async def names(c):
        await page.click(f'.categoryChip[data-category="{c}"]')
        await page.wait_for_timeout(150)
        return sorted(await page.evaluate("() => [...document.querySelectorAll('#products .productCard button.details.productName')].map(b => b.innerText.trim())"))
    check(await names('hybrid') == ['Инвертори гибридии EVROSTAR 6.2KW 48V'], 'hybrid inverters have their own group')
    check(await names('inverters') == ['Инвертор ва пуркунандаи Energycity EN-1000C UPS', 'Инвертори Himastar 1000W'],
          'inverters group keeps ordinary and UPS inverters, without hybrids')
    check(await names('floodlights') == ['Прожектори офтобӣ — 4 модули COB'], 'solar floodlights moved out of «Other»')
    check(await names('chargers') == ['Пуркунандаи аккумулятор 12/24V — 10A', 'Пуркунандаи интеллектуалии аккумулятор FON-1206D'],
          'chargers from «Other» and «Solar» are in one group')
    check(await names('other') == ['Инвертори автомобилии LONY LY-220', 'Повербанк LiFePO₄ 500W'], '«Other» keeps the car inverter and the power bank')
    kit = await page.evaluate("() => [...document.querySelectorAll('#kit_inverters option')].map(o => o.value).filter(Boolean).sort()")
    check(kit == ['h1', 'i1', 'i2'], 'kit builder still offers hybrid inverters with the other inverters')
    await page.evaluate("localStorage.setItem('evrostar_language','ru')")
    await page.reload()
    await skip_intro(page)
    await page.wait_for_timeout(400)
    check((await page.inner_text('.g3Cat[data-category="hybrid"]')).strip() == 'Гибридные инверторы'
          and (await page.inner_text('.g3Cat[data-category="chargers"]')).strip() == 'Зарядные устройства', 'group names in Russian')
    check(not errors, 'no page errors with the new groups: ' + '; '.join(errors[:3]))
    await page.context.close()
    # Admin import: category names map to the new groups; a charge controller stays solar.
    page, errors = await new_page(browser, None, '{data:{products:[]}}')
    await page.goto(BASE + '/admin.html')
    await page.fill('#email', 'admin@example.com')
    await page.fill('#password', 'x')
    await page.click('#loginBtn')
    await page.wait_for_selector('#importBox:visible')
    await page.wait_for_timeout(200)
    await page.fill('#importText', 'Название\tЦена\tКатегория\n'
                                   'Прожектор 200W\t300\tСолнечные прожекторы\n'
                                   'Зарядка 12V\t150\tЗарядные устройства\n'
                                   'Контроллер MPPT\t400\tКонтроллер заряда\n')
    await page.click('#importCheck')
    rows = await page.evaluate("() => [...document.querySelectorAll('#importPreview tr')].map(r => r.innerText)")
    check(any('Прожектор 200W' in r and 'Солнечные прожекторы' in r for r in rows)
          and any('Зарядка 12V' in r and 'Зарядные устройства' in r for r in rows)
          and any('Контроллер MPPT' in r and 'Солнечные системы' in r for r in rows), 'admin import maps floodlights and chargers')
    check(await page.locator('#category option[value="floodlights"]').count() == 1 and await page.locator('#category option[value="chargers"]').count() == 1,
          'admin product form offers the new groups')
    check(not errors, 'no page errors in admin import: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_catalog_search(browser):
    # Search: every word in any order, Tajik or Russian, with or without ҳ/ӣ/ҷ letters, hyphens and word endings.
    fake = ('{data:{products:['
            '{id:"p1",name:"Панели офтобии LONGi 615W",nameRu:"Солнечная панель LONGi 615W",price:1150,availability:"in_stock",category:"panels"},'
            '{id:"p2",name:"Стабилизатори EUROSKY SVT45-20KVA",nameRu:"Стабилизатор EUROSKY SVT45-20KVA",price:3000,availability:"in_stock",category:"stabilizer",desc:"Барои хона",descRu:"Для дома"},'
            '{id:"p3",name:"Стабилизатори РЕСАНТ DVR45-15KVA",nameRu:"Стабилизатор РЕСАНТ DVR45-15KVA",price:2500,availability:"in_stock",category:"stabilizer",desc:"Баромад 220 В",descRu:"Выход 220 В"},'
            '{id:"p4",name:"Роутери 4G LTE LB-LINK BL-CPE450H",nameRu:"4G LTE роутер LB-LINK BL-CPE450H",price:350,availability:"in_stock",category:"internet"},'
            '{id:"p5",name:"Инвертори гибридии EVROSTAR 6.2KW 48V",nameRu:"Гибридный инвертор EVROSTAR 6.2KW 48V",price:4000,availability:"in_stock",category:"solar"},'
            '{id:"p6",name:"Роутери сайёри Wi-Fi MF688",nameRu:"Карманный Wi-Fi роутер MF688",price:150,availability:"in_stock",category:"internet"},'
            '{id:"p7",name:"Прожектори офтобӣ — 4 модули COB",nameRu:"Солнечный прожектор — 4 модуля COB",price:250,availability:"in_stock",category:"other"},'
            '{id:"p8",name:"Камераи офтобии 4G",nameRu:"Солнечная камера 4G",price:550,availability:"in_stock",category:"camera"}]}}')
    page, errors = await new_page(browser, None, fake)
    await page.goto(BASE + '/index.html')
    await skip_intro(page)
    await page.evaluate("location.hash='#catalog'")
    await page.wait_for_timeout(400)
    async def found(q):
        await page.fill('#search', q)
        await page.wait_for_timeout(80)
        return await page.evaluate("() => [...document.querySelectorAll('#products .productCard button.details.productName')].map(b => b.dataset.id)")
    check(len(await found('')) == 8, 'empty search shows every product')
    check(await found('панель') == ['p1'], 'Russian «панель» finds the Tajik «Панели офтобии»')
    check(await found('солнечная панель') == ['p1'], 'two words must both match: «солнечная панель» skips the solar camera and floodlight')
    check(await found('панели офтобӣ') == ['p1'] and await found('панели офтоби') == ['p1'], 'Tajik search works with and without ӣ')
    check(await found('ПАНЕЛҲО') == ['p1'], 'capital letters and the ҳ letter are ignored («ПАНЕЛҲО»)')
    r = await found('стабилизатор 20')
    check(r[:1] == ['p2'], 'the 20 kVA stabilizer comes first for «стабилизатор 20»: ' + ','.join(r))
    check(await found('lb link') == ['p4'] and await found('LB-LINK') == ['p4'], 'brand found with a space or a hyphen')
    check(await found('гибридный инвертор') == ['p5'] and await found('инвертори гибридӣ') == ['p5'], 'hybrid inverter in Russian and Tajik')
    check(await found('wifi') == ['p6'] and await found('вай фай') == ['p6'] and await found('Wi Fi') == ['p6'], 'Wi-Fi in any spelling')
    check(await found('прожектор солнечный') == ['p7'], 'words in any order and the group name count')
    check(sorted(await found('4g')) == ['p4', 'p8'], 'model words like 4G are found')
    await page.click('.categoryChip[data-category="internet"]')
    check(await found('4g') == ['p4'], 'search stays inside the chosen group')
    await page.click('.categoryChip[data-category="all"]')
    check(await found('нестнест') == [] and await page.locator('#products .catalogEmpty').count() == 1, 'no results shows the «not found» message')
    await page.fill('#search', '')
    await page.wait_for_timeout(80)
    # Compare box only after a product is picked; product window has a top bar and no app-download button.
    check(await page.locator('#catalog .compareTools').is_hidden(), 'compare box is hidden until a product is chosen')
    await page.click('#products .compareToggle[data-id="p1"]')
    await page.wait_for_timeout(100)
    check(await page.locator('#catalog .compareTools').is_visible(), 'compare box appears after choosing a product')
    await page.click('#products button.details.productName[data-id="p2"]')
    await page.wait_for_selector('#detail[open]')
    check(await page.locator('#detail .detailTop #closeDetail').is_visible(), 'product window has the close button on its top bar')
    check(await page.locator('#detail .apkDownload').count() == 0, 'no app-download button in the product window')
    await page.click('#detailAdd')
    await page.evaluate("document.querySelector('#detail').scrollTop = 10000")
    await page.wait_for_timeout(100)
    look = await page.evaluate('''() => [getComputedStyle(document.querySelector('#detail')).paddingBottom,
        getComputedStyle(document.querySelector('#detail .detailActions')).boxShadow]''')
    check(look == ['0px', 'none'] and await page.locator('#detailFeedback').is_visible()
          and 'Ба сабад' in await page.inner_text('#detailFeedback'),
          'cart bar sticks to the bottom edge and hides nothing below it («added» message visible): ' + str(look))
    await page.click('#closeDetail')
    check(not errors, 'no page errors in catalog search: ' + '; '.join(errors[:3]))
    await page.context.close()

async def test_qr_link(browser):
    # Printed QR codes open /qr/, which must send people to the app download page.
    page, errors = await new_page(browser)
    await page.goto(BASE + '/qr/')
    await page.wait_for_url('**/download.html?src=qr', timeout=5000)
    check('download.html' in page.url and await page.locator('a[href*="EVROSTAR.apk"]').count() >= 1,
          'QR link /qr/ opens the download page: ' + page.url)
    check(not errors, 'no page errors on the QR link: ' + '; '.join(errors[:3]))
    await page.context.close()

async def main():
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    handler = functools.partial(Quiet, directory=ROOT)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', PORT), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for t in (test_app_registration, test_captcha_required, test_account_page, test_returning_customer, test_privacy_page, test_app_without_registration, test_website_has_no_gate, test_admin, test_empty_categories_and_stock_warning, test_admin_import, test_share_links, test_visit_stats, test_telegram_mini_app, test_iphone, test_market_home, test_admin_duplicates, test_product_groups, test_catalog_search, test_qr_link):
            try:
                await t(browser)
            except Exception as e:
                check(False, f'{t.__name__} crashed: {e}')
        await browser.close()
    srv.shutdown()
    print(f'\n{len(failures)} failed' if failures else '\nall passed')
    sys.exit(1 if failures else 0)

asyncio.run(main())
