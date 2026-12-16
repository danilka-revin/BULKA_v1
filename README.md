# BULKA_v1 — мобильная роботизированная платформа

Проект четырёхколёсной платформы 4WIS/4WID для внутренней логистики. Актуальная программная конфигурация сверена с [danilka-revin/Zapret](https://github.com/danilka-revin/Zapret), коммит `bcda258218de3ef98f4e4d3d83d153be284c6d87` от 16.12.2026.

![Система BULKA_v1: программные интерфейсы, контроллеры и датчики](docs/assets/diagrams/system-overview.svg)

## Текущая конфигурация

| Узел | Реализация |
| :--- | :--- |
| Приводы | Два двухканальных модуля fw30: FRONT = FL+FR, REAR = RL+RR |
| Рулевое положение | Оптический ноль; KY-040 на каждом колесе включается и калибруется по установленной конфигурации |
| Сенсорный модуль | Arduino Mega, протокол 5: свет, замок, RFID, датчик двери D42, IMU/барометр |
| Бортовое ПО | Пульт 8080, киоск 8090, управление, источники данных, карты и сервис |
| Лидар | ROS 2-супервизор/драйвер → поток `/scan` |
| Камеры / глубина | До четырёх назначенных камер, Kinect 360 для требуемых функций |
| Vision | Отображение наблюдений; модель не прошла формальный VAL-допуск для safety |
| Автономность | Ограниченный ручной сценарий закрытой трассы; не универсальный объезд |
| Доставка | Сухой прогон векторного маршрута без подачи тяги |

## Документация

| Раздел | Markdown | PDF |
| :--- | :--- | :--- |
| Конфигурация и ограничения | [`ZAPRET_SYNC.md`](docs/ZAPRET_SYNC.md) | [`PDF`](docs/pdf/ZAPRET_SYNC.pdf) |
| Архитектура ПО | [`SOFTWARE_ARCHITECTURE.md`](docs/SOFTWARE_ARCHITECTURE.md) | [`PDF`](docs/pdf/SOFTWARE_ARCHITECTURE.pdf) |
| Силовая/сигнальная схема и пины | [`ELECTRICAL_AND_PINOUTS.md`](docs/ELECTRICAL_AND_PINOUTS.md) | [`PDF`](docs/pdf/ELECTRICAL_AND_PINOUTS.pdf) |
| Серийный протокол | [`SERIAL_PROTOCOL.md`](docs/SERIAL_PROTOCOL.md) | [`PDF`](docs/pdf/SERIAL_PROTOCOL.pdf) |
| Причинно-следственная карта | [`CAUSAL_MAP.md`](docs/CAUSAL_MAP.md) | [`PDF`](docs/pdf/CAUSAL_MAP.pdf) |
| Пульт и бортовой экран | [`GUI.md`](docs/GUI.md), [`MAIN_SCREEN.md`](docs/MAIN_SCREEN.md) | [`Пульт PDF`](docs/pdf/GUI.pdf), [`экран PDF`](docs/pdf/MAIN_SCREEN.pdf) |
| Запуск и доступ | [`RUN_AND_ACCESS.md`](docs/RUN_AND_ACCESS.md) | [`PDF`](docs/pdf/RUN_AND_ACCESS.pdf) |
| Сервисная консоль | [`SERVICE_CONSOLE.md`](docs/SERVICE_CONSOLE.md) | [`PDF`](docs/pdf/SERVICE_CONSOLE.pdf) |
| Техническая спецификация | [`TECHNICAL_SPECIFICATION.md`](docs/TECHNICAL_SPECIFICATION.md) | [`PDF`](docs/pdf/TECHNICAL_SPECIFICATION.pdf) |
| Пояснительная записка | [`EXPLANATORY_NOTE_AVTOVAZ.md`](docs/EXPLANATORY_NOTE_AVTOVAZ.md) | [`PDF`](docs/pdf/EXPLANATORY_NOTE_AVTOVAZ.pdf) |
| Техническая книжка | [`sud_docs.md`](docs/sud_docs.md) | [`PDF`](docs/pdf/sud_docs.pdf) |
| Стоимость | [`COST_ESTIMATE.md`](docs/COST_ESTIMATE.md) | [`PDF`](docs/pdf/COST_ESTIMATE.pdf); исходные данные — [`estimate/README.md`](docs/estimate/README.md) |

## Схемы

| Схема | Для чего нужна | Документ |
| :--- | :--- | :--- |
| [Архитектура системы](docs/assets/diagrams/system-overview.svg) | Приложения, платы и сенсоры | [`SOFTWARE_ARCHITECTURE.md`](docs/SOFTWARE_ARCHITECTURE.md) |
| [Топология колёс](docs/assets/diagrams/wheel-topology.svg) | Распределение FL/FR/RL/RR по двум модулям | [`ELECTRICAL_AND_PINOUTS.md`](docs/ELECTRICAL_AND_PINOUTS.md) |
| [Питание и сигналы](docs/assets/diagrams/power-and-control.svg) | Границы силовой и сигнальной цепей | [`ELECTRICAL_AND_PINOUTS.md`](docs/ELECTRICAL_AND_PINOUTS.md) |
| [Цепочка безопасности](docs/assets/diagrams/safety-chain.svg) | Условия допуска и остановки | [`CAUSAL_MAP.md`](docs/CAUSAL_MAP.md) |

## Безопасность и испытания

Перед командами движения проверить роли модулей, направление каждого колеса, свежесть данных и доступность независимого физического E-STOP. Software E-STOP блокирует команды в приложении, но не размыкает силовую цепь. Первые проверки приводов выполнять с закреплённой рамой и вывешенными колёсами.

Полезная нагрузка 250 кг и параметры движения являются проектными целями, пока не подтверждены испытаниями изготовленного экземпляра. Карта, телеметрия, сухая симуляция и распознавание камеры не подтверждают безопасность физической машины.

## Стоимость

В ведомости указана оценка **381 214,41 ₽ (4 606,62 USD)** по ценовым наблюдениям от 11.11.2026. Это расчётная сумма; состав, актуальные предложения, монтаж и доставка требуют проверки перед закупкой.

## Содержимое репозитория

`docs/` — техническая документация и схемы; `firmware/` — материалы контроллеров; `gui/` — интерфейсные материалы; `pcb/` — проектирование электрических плат; `ros2_ws/` — ROS 2-разработка; `deploy/` — развёртывание; `tools/` — генераторы сметы и PDF.
