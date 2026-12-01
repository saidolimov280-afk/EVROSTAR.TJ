"""Tests for scripts/add_product.py with a fake Firestore (no network, no key).

Run:  python tests/scripts/test_add_product.py
"""
import io, json, os, sys, tempfile, types
from contextlib import redirect_stdout

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))


def doc(i, **f):
    enc = {k: ({'integerValue': str(v)} if isinstance(v, int) else {'stringValue': v}) for k, v in f.items()}
    return {'name': f'projects/p/databases/(default)/documents/products/{i}', 'fields': enc}


DOCS = [doc('3skTq7Am5Y2AHOYBYoLG', name='📶 Роутери сайёри Wi‑Fi MF688', price=150, desc='old text'),
        doc('HsvDlXBWcnOOI3ZCdtaP', name='📶 Роутери Wi‑Fi ZONCH B730', nameRu='📶 Wi‑Fi роутер ZONCH B730', price=400)]
calls = []


class Resp:
    def __init__(self, j=None):
        self.j = j or {}

    def raise_for_status(self):
        pass

    def json(self):
        return self.j


class Session:
    def patch(self, url, params=None, json=None, timeout=None):
        calls.append(('patch', url.rsplit('/', 1)[-1], [k for _, k in params], json))
        return Resp()

    def post(self, url, json=None, timeout=None):
        calls.append(('post', url, json))
        return Resp({'name': 'a/b/NEWID1234567'})


fake = types.ModuleType('remove_duplicates')
fake.DOCS = 'https://example/documents'
fake.all_products = lambda s: DOCS
fake.session = lambda: Session()
fake.text = lambda d, f: ((d.get('fields') or {}).get(f) or {}).get('stringValue', '')
sys.modules['remove_duplicates'] = fake
import add_product  # noqa: E402

failures = []


def check(cond, label):
    print(('PASS ' if cond else 'FAIL ') + label)
    if not cond:
        failures.append(label)


def run(data, apply='no'):
    calls.clear()
    tmp = tempfile.mkdtemp()
    os.makedirs(os.path.join(tmp, 'catalog', 'new'))
    with open(os.path.join(tmp, 'catalog', 'new', 't.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False)
    cwd = os.getcwd()
    os.chdir(tmp)
    os.environ.update(FILE='catalog/new/t.json', APPLY=apply)
    out = io.StringIO()
    try:
        with redirect_stdout(out):
            add_product.main()
        return out.getvalue()
    except SystemExit as e:
        return out.getvalue() + str(e)
    finally:
        os.chdir(cwd)


out = run({'id': '3skTq7Am5Y2AHOYBYoLG', 'name': 'Роутери сайёри Wi-Fi MF688', 'desc': 'new text'}, 'yes')
check(calls and calls[0][:3] == ('patch', '3skTq7Am5Y2AHOYBYoLG', ['name', 'desc', 'updatedAt']), 'id renames that exact product')
check('id' not in calls[0][3]['fields'], 'the id is not saved as a field')
check('(was «📶 Роутери сайёри Wi‑Fi MF688»)' in out and '"old text"' in out and '"new text"' in out, 'old and new values are printed')
out = run({'id': '3skTq7Am5Y2AHOYBYoLG', 'name': '📶 Роутери Wi‑Fi ZONCH B730'})
check('already has the name' in out, 'a rename to another product\'s name is refused')
check('no product with id' in run({'id': 'NOPEnope1234', 'name': 'x'}), 'unknown id is refused, nothing is added')
check('id must be' in run({'id': 'bad id!', 'name': 'x'}), 'id format is checked')
out = run({'name': '📶 роутери wi‑fi zonch   b730', 'price': 400})
check('[HsvDlXBWcnOOI3ZCdtaP]' in out and 'Dry run only' in out and not calls, 'same name (any case/spaces) updates; dry run writes nothing')
run({'name': 'New thing', 'price': 5}, 'yes')
check(calls and calls[0][0] == 'post', 'a new name is added as a new product')
print(f'\n{len(failures)} failed' if failures else '\nall passed')
sys.exit(1 if failures else 0)
