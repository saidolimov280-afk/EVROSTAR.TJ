# EVROSTAR HEN — план разработки

**Цель:** независимый проект homebrew-загрузчика для PlayStation 4.  
**Текущая целевая консоль:** PS4, системное ПО 14.05.  
**Статус:** исследование и подготовка; рабочий эксплойт для 14.05 пока не подтверждён.

## Важное разделение компонентов

1. **Entry point / exploit** — проверенный способ получить необходимый уровень выполнения на конкретной версии прошивки.
2. **Payload loader** — безопасная передача и запуск совместимого payload.
3. **GoldHEN payload** — отдельный компонент; наличие payload для версии прошивки само по себе не означает, что для неё существует публичный exploit.
4. **EVROSTAR интерфейс** — меню, проверка версии, журнал состояния и инструкции. Интерфейс не должен выдавать себя за эксплойт.

## Этапы

- [x] Создана отдельная страница EVROSTAR HEN.
- [x] Добавлена безопасная диагностика браузера: WebGL, Canvas, WebAssembly, User-Agent, выбранные модель/прошивка и журнал ошибок; отчёт можно скопировать.
- [x] Добавлен PS4-совместимый запасной способ просмотра и выделения полного диагностического отчёта, если скачивание TXT не поддерживается.
- [x] Зафиксировано, что версия 14.05 требует отдельной проверки exploit-chain.
- [x] Собрать первичные источники и точные сведения о состоянии 14.05.
- [ ] Определить совместимый и воспроизводимый entry point.
- [ ] Разработать отдельный загрузчик payload с проверкой целостности.
- [ ] Добавить журнал ошибок и безопасный отказ при неподдерживаемой версии.
- [ ] Провести тесты на физической PS4 14.05.
- [ ] Опубликовать релиз только после независимого повторения теста.

## Правила безопасности и качества

- Не обновлять тестовую консоль ради эксперимента.
- Не запускать payload, предназначенный для другой прошивки.
- Не загружать бинарные файлы из непроверенных зеркал.
- Не показывать статус «HEN активирован», пока это не подтверждено проверкой на самой консоли.
- Не называть внешний host собственным компонентом EVROSTAR.
- Хранить исходный код и инструкции отдельно от готовых бинарных payload-файлов.

## Что нужно для подтверждения релиза

Для каждого релиза фиксируются:
- точная версия системного ПО;
- модель PS4 (Fat / Slim / Pro);
- источник и версия exploit-компонента;
- SHA-256 каждого бинарного файла;
- шаги воспроизведения;
- результат минимум двух повторных запусков;
- известные ограничения и способы восстановления после зависания.

## Текущий вывод

На этом этапе проект **не содержит собственного проверенного эксплойта для 14.05**. Работа начинается с технического исследования и воспроизводимой проверки, а не с имитации запуска кнопкой на веб-странице.


## Дополнение: проверка источников 14.05 (2026-12-25)

- [x] Сверить текущую страницу PS4 Developer Wiki по WebKit и Kernel.
- [x] Проверить полный список файлов в upstream-папке zecoxao/exlpo.
- [x] Проверить наличие запрашиваемого шрифта f.ttf — в проверенном Git tree он отсутствует.
- [x] Проверить README iHaiDeeZ/1405KEX: пакет обозначен как private responsible-disclosure, root-only; HEN/GoldHEN loading не входит в объём.
- [x] Зафиксировать запрет на копирование/зеркалирование/встраивание неразрешённых компонентов.
- [ ] Получить письменное разрешение и полную ведомость активов от авторов, если планируется интеграция стороннего кода.
- [ ] Найти отдельный публичный и разрешённый loader/payload-путь для PS4 14.05.
- [ ] Проверить все компоненты на тестовой PS4 Slim 14.05 и получить повторяемые результаты.

### Текущие блокирующие факты

1. WebKit FontCascadeFonts и kernel PF_ROUTE отдельно указаны в исследовательской Wiki как работающие на 14.05, но это не означает, что их реализация разрешена для распространения.
2. Найденный PF_ROUTE disclosure-пакет является частным и не содержит HEN/GoldHEN loader.
3. Публичная папка zecoxao/exlpo неполная относительно запрашиваемого ею f.ttf; бинарный payload не проверен по происхождению и хешу.
4. Поэтому полный EVROSTAR 14.05 chain и загрузчик пока не готовы. Кнопка запуска остаётся выключенной.


## Дополнение: проверка GoldHEN для 14.05 (2026-12-25)

- [x] Проверен официальный публичный репозиторий `GoldHEN/GoldHEN`, README, CHANGELOG и GitHub Releases API.
- [x] Зафиксировано: публичный список релизов репозитория сейчас показывает v2.4b18; опубликованный список поддерживаемых прошивок в этом релизе заканчивается на 11.00.
- [x] Проверено: публичный CHANGELOG репозитория не содержит записи v2.4b19.2.
- [x] Отдельно отмечено вторичное сообщение от 22.12.2026 о hotfix v2.4b19.2 для 14.05; в нём же воспроизводится предупреждение разработчика об отсутствии публичного jailbreak.
- [ ] Получить проверяемую официальную ссылку на v2.4b19.2 и её контрольные суммы, если релиз будет опубликован в официальном канале.
- [ ] Не считать поддержку payload равной наличию exploit-chain.
- [ ] Не включать GoldHEN и не включать кнопку запуска до подтверждения полного разрешённого userland + kernel + loader пути.

**Вывод:** наличие заявления о совместимости GoldHEN с 14.05 не решает главную проблему — отсутствие подтверждённой публичной цепочки запуска на этой прошивке. EVROSTAR остаётся в режиме исследования.


## Обновление интерфейса диагностики (2026-12-25)

- Пользователь подтвердил разрешение экрана браузера PS4: **1920 × 1080**.
- В диагностике убрана зависимость от скачивания TXT как основного способа передачи отчёта: добавлено текстовое поле полного отчёта и кнопка его выделения для ручного копирования.
- Изменения синхронизированы в `EVROSTAR-HEN/index.html` и `ps4-hen.html`.
- Это улучшение интерфейса диагностики; оно не является проверкой exploit, kernel-доступа или активации HEN.

## User console identification update — 2026-12-25

The user confirmed the PS4 system-information screen shows:
- Console name: `PS4-884` (this is a configurable device name, not the factory CUH model).
- System software: `14.05`.

The exact CUH hardware model was not available in that menu and has not been identified. This does not block continued documentation or browser-level testing for the already confirmed PS4 Slim / 14.05 target. Do not request or publish the user's IP address, MAC address, serial number, or account information.

The test plan records this distinction in `TEST-PLAN-PS4-SLIM-14.05.md`.

## Browser API diagnostics expansion — 2026-12-25

The PS4 browser diagnostic now additionally reports these API capabilities without executing any exploit or payload:
- BigInt
- FontFace API
- document.fonts
- Web Worker
- DataView BigInt read/write methods
- navigator.sendBeacon

These checks were added because a newly reported 14.05 browser-chain candidate appears to rely on several of these browser APIs. The diagnostic also reports whether sendBeacon exists; it does not transmit any report. This is a capability check only and cannot prove that the exploit itself works.


## User-confirmed browser API retest — 2026-12-25

The user reran the six read-only diagnostics on PS4 Slim / system software 14.05 and reported **“Доступен”** for all six:
- BigInt
- FontFace API
- document.fonts
- Web Worker
- DataView BigInt read/write methods
- navigator.sendBeacon

This confirms that the browser reports these APIs as available on the user's console. It is capability-level evidence only: it does not establish exploit reliability, kernel access, loader compatibility, or HEN activation. EVROSTAR's sendBeacon check only detects API availability and does not send the diagnostic report. No third-party exploit host or payload was run during this test.

The detailed observations are recorded in `TEST-PLAN-PS4-SLIM-14.05.md`. The project remains research-only and the launch control remains disabled.
