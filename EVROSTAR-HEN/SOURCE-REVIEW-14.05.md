# EVROSTAR HEN 14.05 — матрица проверки источников

Дата фиксации: 2026-12-25  
Первая тестовая конфигурация: **PS4 Slim, firmware 14.05**.

## Что требуется для настоящего HEN

Нужны три независимо проверенных результата:

1. **WebKit userland** — воспроизводимое выполнение кода в браузерном процессе на 14.05.
2. **Kernel** — отдельный, совместимый и разрешённый к использованию путь получения нужных привилегий именно на 14.05.
3. **HEN payload loader** — проверенная передача управления и загрузка payload, чьи происхождение, хеш и совместимость подтверждены.

Успех одного пункта не доказывает остальные.

## Матрица кандидатов

| Компонент | Найденный источник / направление | Что известно | Решение EVROSTAR |
|---|---|---|---|
| WebKit userland | PS4 Dev Wiki: FontCascadeFonts / ShiroKlein | Вики указывает поддержку вплоть до 14.05; точный исходный код, commit и повторяемость ещё требуют отдельной проверки | Кандидат для независимого аудита |
| WebKit userland | PS4 Dev Wiki: CSSSegmentedFontFace::fontRanges() | Отмечена реализация, заявленная для 14.05 | Отдельный кандидат; не считать автоматически совместимым с другим PoC |
| Kernel | PF_ROUTE / iHaiDeeZ/1405KEX | README описывает private responsible-disclosure и запрещает публикацию/распространение до согласования; HEN/GoldHEN loading не входит в объём, HEN shellcode обозначен как inert stub | Не копировать, не зеркалить, не встраивать и не распространять |
| Kernel | WebKit + MSG_PEEK, 14.04 | Kernel-часть отмечена как исправленная в 14.05 | Не использовать как kernel-решение для 14.05 |
| HEN payload | Официальные GoldHEN releases | В истории релизов есть упоминание 14.05; это не доказывает существование публичной exploit-chain или готового EVROSTAR loader | Проверять отдельно по официальному источнику и конкретному релизу |
| Полный сторонний host | zecoxao.github.io/exlpo | Статический аудит выявил exploit-код, зависимости и запрос goldhen.bin; репозиторий не показывает распознанную лицензию, часть зависимостей не подтверждена | Не копировать и не запускать; сначала разрешение, аудит и происхождение файлов |

## Важные различия

- WebKit userland execution ≠ kernel privilege escalation.
- Kernel read/write primitive ≠ готовый HEN.
- Payload, заявленный совместимым с 14.05, ≠ публичный jailbreak для 14.05.
- Успешная загрузка страницы EVROSTAR ≠ успешный exploit.
- Диагностика браузера не может сама подтвердить kernel-доступ.

## Условия допуска компонента в EVROSTAR

Для каждого внешнего компонента требуется:
- первичный URL исходного репозитория;
- точный commit SHA и дата;
- лицензия или письменное разрешение на использование и распространение;
- полный список зависимостей и файлов, включая шрифты, worker-файлы и бинарные payload;
- SHA-256 каждого бинарного файла;
- независимый разбор исходного кода;
- точная поддерживаемая версия прошивки и аппаратная ревизия;
- воспроизводимый тест и журнал ошибок.

Если хотя бы один пункт неизвестен, компонент остаётся **не одобренным**.

## Ближайшая инженерная задача

Не объединять неподтверждённые PoC. Сначала проверить публично доступные WebKit-реализации по отдельности: точный commit, лицензия, зависимости, заявленная firmware coverage и возможность безопасного воспроизведения. Параллельно искать kernel-компонент для 14.05, который авторы явно разрешают исследовать и распространять. Пока совместимый kernel-компонент не подтверждён, HEN loader не включать.

## Текущий статус

**EVROSTAR HEN 14.05 находится на стадии исследования.** Для PS4 Slim 14.05 ещё не подтверждён полный, разрешённый к интеграции и воспроизводимый путь от браузера до загрузки HEN.


## Обновление после повторной проверки PS4 Dev Wiki (2026-12-25)

Повторная проверка разделов WebKit и Kernel уточнила картину:

- Для **CSSSegmentedFontFace::fontRanges()** вики указывает сокращённую реализацию zecoxao для PS4 14.05 и помечает её как работающую на 14.05.
- Для **FontCascadeFonts** вики указывает реализацию ShiroKlein, также помеченную как работающую на PS4 14.05. Ссылка на реализацию ведёт в пакет iHaiDeeZ/1405KEX.
- Для **PF_ROUTE** вики отдельно указывает реализацию ShiroKlein и подтверждение работы на PS4 14.05. Ссылка также ведёт в iHaiDeeZ/1405KEX.
- README iHaiDeeZ/1405KEX обозначает весь пакет как private responsible-disclosure material и запрещает публикацию/распространение до согласования. Поэтому наличие ссылки в вики не означает разрешение на включение кода в EVROSTAR.
- MSG_PEEK остаётся путём для 14.04 и отмечен как исправленный на 14.05.

### Точные ссылки для дальнейшего аудита

- PS4 Dev Wiki, WebKit и Kernel: https://www.psdevwiki.com/ps4/Vulnerabilities
- CSSSegmentedFontFace shortened reimplementation: https://github.com/zecoxao/zecoxao.github.io
- iHaiDeeZ disclosure README: https://github.com/iHaiDeeZ/1405KEX/blob/main/README.md
- PF_ROUTE implementation file (для изучения статуса/происхождения, не для копирования): https://github.com/iHaiDeeZ/1405KEX/blob/main/poc/fuzz/routeoob1405.js

### Решение

Технические сведения о WebKit и kernel-компонентах для 14.05 теперь лучше подтверждены внешней исследовательской документацией. Но это **не меняет решение по интеграции**: частный disclosure-пакет не копировать и не распространять, а у публичной сокращённой WebKit-реализации отдельно проверить лицензию, зависимости и происхождение. EVROSTAR пока не запускает эти файлы и не заявляет, что HEN активирован.


## Update: disclosure README reviewed (2026-12-25)

The README for iHaiDeeZ/1405KEX was fetched directly from the upstream repository. It states:

- The package is private responsible-disclosure material and must not be published or redistributed until coordinated with the vendor/program.
- Its reported PS4 14.05 result is a **root-only** chain.
- HEN and GoldHEN loading are explicitly out of scope; the package excludes loaders/payloads and uses an inert HEN shellcode stub.
- The README reports a small trial sample and describes the exploit as stochastic. Its listed root successes are not a broad reliability guarantee.

This confirms that the disclosure package is not an EVROSTAR HEN and cannot be treated as a redistributable public kernel module. We will not copy, mirror, embed, or execute it.

**Required next gate:** obtain written authorization from the responsible authors/program before any access or redistribution beyond public documentation; independently verify whether a separately licensed HEN loader and a public, compatible 14.05 chain exist. Until then, the EVROSTAR launch control stays disabled.
