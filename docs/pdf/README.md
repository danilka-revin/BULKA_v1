# PDF-документация BULKA_v1

> **Актуальная редакция:** срез исходников Zapret `fb912e8` от 13.12.2026. Это документирование программных исходников, а не подтверждение комплектации, схемы проводки или готовности физического робота. Перед монтажом и испытаниями сверяйте фактическую машину; обязательны независимый физический E-STOP и безопасная зона.

В этой папке сохранены PDF прежней редакции (файлы с историческими именами, например `TECHNICAL_SPECIFICATION.pdf` и `SERIAL_PROTOCOL.pdf`) и добавлен полный актуальный пакет. Старые PDF **не удалены**, чтобы не ломать ссылки и сохранить исторический материал; они не являются текущей инструкцией. При расхождении приоритет у документов ниже и исходников по указанному срезу.

## Актуальный полный пакет

| Документ | PDF |
| --- | --- |
| Паспорт и постановка задачи | [01_PASPORT_I_POSTANOVKA.pdf](01_PASPORT_I_POSTANOVKA.pdf) |
| Архитектура и функции | [02_ARHITEKTURA_I_FUNKCII.pdf](02_ARHITEKTURA_I_FUNKCII.pdf) |
| Электрика и модули | [03_ELEKTRIKA_I_MODULI.pdf](03_ELEKTRIKA_I_MODULI.pdf) |
| Протокол и диагностика | [04_PROTOCOL_I_DIAGNOSTIKA.pdf](04_PROTOCOL_I_DIAGNOSTIKA.pdf) |
| Интерфейс и запуск | [05_INTERFEYS_I_ZAPUSK.pdf](05_INTERFEYS_I_ZAPUSK.pdf) |
| Испытания и риски | [06_ISPYTANIYA_I_RISKI.pdf](06_ISPYTANIYA_I_RISKI.pdf) |
| Смета и план дальнейших работ | [07_SMETA_I_PLAN.pdf](07_SMETA_I_PLAN.pdf) |
| Обзор изменений | [IZMENENIYA.pdf](IZMENENIYA.pdf) |
| Система, прошивка и безопасность | [SISTEMA.pdf](SISTEMA.pdf) |
| Эксплуатация и обновление | [EKSPLUATACIYA.pdf](EKSPLUATACIYA.pdf) |
| История коммитов | [KOMMITY.pdf](KOMMITY.pdf) |
| Указатель пакета | [README.pdf](README.pdf) |
| Схемы электроники (4 листа) | [BULKA_v1_электроника_схемы.pdf](BULKA_v1_электроника_схемы.pdf) |

Markdown-источники и пояснения: [актуальная документация Zapret](../../documentation/zapret-2026-12/README.md). См. также [обзор документации репозитория](../README.md). Схемы электроники описывают исходники и требуют физической проверки; они не являются готовой монтажной схемой.

## Сборка актуальных PDF из Markdown

Из корня репозитория, после установки зависимостей из `tools/pdf/requirements.txt`:

```bash
.venv/bin/python tools/pdf/md2pdf.py --out docs/pdf \
  documentation/zapret-2026-12/01-obzor \
  documentation/zapret-2026-12/02-sistema \
  documentation/zapret-2026-12/03-ekspluataciya \
  documentation/zapret-2026-12/04-istoriya \
  documentation/zapret-2026-12/06-polnyy-paket
```

Этот вызов пересобирает PDF-документы Markdown-пакета. PDF схем электроники собирается отдельно по инструкции в [README раздела схем](../../documentation/zapret-2026-12/07-shemy-elektroniki/README.md). Исторические PDF с прежними именами не обновляются из новых источников автоматически.
