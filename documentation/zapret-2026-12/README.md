# BULKA_v1: документация изменений Zapret

Сверка выполнена 15.12.2026: Zapret [`71a7c26`](https://github.com/danilka-revin/Zapret/commit/71a7c26) (точка прежней документации, 16.11) → [`fb912e8`](https://github.com/danilka-revin/Zapret/commit/fb912e8) (main, 13.12). Изучены история, diff, код и документация; физический робот не проверялся. Документы описывают **Zapret на указанном коммите**, а не гарантированную конфигурацию конкретного робота.

## Содержание

1. [Главные изменения и расхождения](01-obzor/IZMENENIYA.md) · [PDF](pdf/IZMENENIYA.pdf)
2. [Система, прошивка и безопасность](02-sistema/SISTEMA.md) · [PDF](pdf/SISTEMA.pdf)
3. [Эксплуатация и обновление](03-ekspluataciya/EKSPLUATACIYA.md) · [PDF](pdf/EKSPLUATACIYA.pdf)
4. [История изменений по коммитам](04-istoriya/KOMMITY.md) · [PDF](pdf/KOMMITY.pdf)
5. [Презентация для защиты](05-prezentaciya/README.md) · [PowerPoint](05-prezentaciya/BULKA_v1_презентация.pptx)
6. [Полный пакет новой стадии](06-polnyy-paket/README.md) — паспорт, архитектура, электрика, протокол, эксплуатация, испытания и смета, в Markdown и PDF.
7. [Схемы электроники](07-shemy-elektroniki/README.md) — общая топология, пины двухканального модуля, датчики и обзор питания.

[Старая документация и исходники](../../docs/) сохранены для истории. PDF нового пакета доступны и в [`docs/pdf/`](../../docs/pdf/README.md) под именами `01_…`–`07_…`, `IZMENENIYA.pdf`, `SISTEMA.pdf`, `EKSPLUATACIYA.pdf`, `KOMMITY.pdf` и отдельным PDF схем электроники. Старые PDF с прежними именами оставлены для совместимости и не считаются актуальными. При конфликте сначала проверяйте исходники на указанном коммите и фактическую сборку. Прошивки в этом репозитории **не синхронизированы** с Zapret. Указания не заменяют электрическую проверку и испытание с независимым физическим E-STOP.

## Создание PDF

Из корня BULKA_v1. Повторите генерацию для обеих папок, чтобы пакетные PDF и зеркала в `docs/pdf/` оставались синхронными:

```bash
python3 -m venv .venv
.venv/bin/pip install -r tools/pdf/requirements.txt
.venv/bin/python tools/pdf/md2pdf.py --out documentation/zapret-2026-12/pdf documentation/zapret-2026-12/01-obzor documentation/zapret-2026-12/02-sistema documentation/zapret-2026-12/03-ekspluataciya documentation/zapret-2026-12/04-istoriya documentation/zapret-2026-12/06-polnyy-paket
.venv/bin/python tools/pdf/md2pdf.py --out docs/pdf documentation/zapret-2026-12/01-obzor documentation/zapret-2026-12/02-sistema documentation/zapret-2026-12/03-ekspluataciya documentation/zapret-2026-12/04-istoriya documentation/zapret-2026-12/06-polnyy-paket
cp documentation/zapret-2026-12/07-shemy-elektroniki/BULKA_v1_электроника_схемы.pdf docs/pdf/
```
