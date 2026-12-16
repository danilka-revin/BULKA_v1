# ДАННЫЕ РАСЧЁТА СТОИМОСТИ

Из таблиц каталога формируется [`../COST_ESTIMATE.md`](../COST_ESTIMATE.md) с позициями, количествами, ценовыми наблюдениями и расчётными итогами. Текущая структура состава сверяется с двухканальными fw30-модулями, сенсорным протоколом 5 и проектными материалами. KY-040 не включены в денежный итог, поскольку цена и поставщик не проверены.

## Файлы

| Файл | Содержание |
| :--- | :--- |
| [`parts.csv`](parts.csv) | Состав, количество, цена, статус и основание каждой позиции |
| [`price_observations.csv`](price_observations.csv) | Цена, продавец, ссылка и результат проверки предложения |
| [`estimate.json`](estimate.json) | Дата цен, курс, разделы и прочие расчётные суммы |
| [`photo_sources.json`](photo_sources.json) | Источники изображений позиций |
| [`cost_estimate_calculated.csv`](cost_estimate_calculated.csv) | Расчёт стоимости строк и разделов |

## Метод расчёта

![Четыре этапа формирования проектной сметы и проверки перед закупкой](../assets/diagrams/estimate-method.svg)

Цена позиции — медиана предложений с отметкой `да` в `price_observations.csv`; при двух предложениях используется среднее. Строки с оценочной ценой отмечены отдельно. Итог не является договорной ценой: проверьте наличие и стоимость на дату заказа, доставку, монтаж и соответствие компонентов требованиям актуальной конфигурации.

## Пересчёт

```bash
python3 tools/estimate/build_estimate.py
python3 tools/estimate/build_estimate.py --check
python3 tools/estimate/build_estimate.py --totals
```

После пересчёта синхронизируйте сумму в [`README.md`](../../README.md), [`TECHNICAL_SPECIFICATION.md`](../TECHNICAL_SPECIFICATION.md), [`EXPLANATORY_NOTE_AVTOVAZ.md`](../EXPLANATORY_NOTE_AVTOVAZ.md) и [`sud_docs.md`](../sud_docs.md). Генератор можно проверить командой `python3 -m pytest tools/estimate -q`.
