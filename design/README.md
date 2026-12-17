# Дизайн «Очереди на сдачу»

Дизайн-система и прототипы в формате пакета Open Design (`nexu-io/open-design`, `design-systems/_schema`).
Сделано агентом Veai по правилам Open Design `craft/state-coverage.md`, `craft/accessibility-baseline.md`,
`craft/anti-ai-slop.md`; вход — `docs/product/PRD.md` и `api/openapi.yaml`.

`DESIGN.md` — сама дизайн-система: принципы, цвет, типографика, состояния. Токены — `tokens.css`
(единственный источник цветов и отступов) и повторяющий его `tokens.json`. Компоненты и их кит —
`components.css` и `kit.html`: SlotChip, SlotGrid, BookingCard, WindowHeader, AttendanceRow, Banner.
Прототипы экранов — `screens/student.html` и `screens/teacher-day.html`. `state-map.md` — мост к
разработке: поле или ошибка API → вариант компонента → текст и действие. `manifest.json` описывает
пакет в формате Open Design, `png/` хранит скриншоты для 1280 и 390 px.

## Проверки

```sh
cd design
python3 check_contrast.py                       # WCAG AA для всех пар токенов
python3 check_tokens.py                         # tokens.json повторяет tokens.css
npm install && npx playwright install chromium  # один раз
npm run shoot                                   # скриншоты в png/, переполнение, размер целей, фокус по Tab
```

`npm run shoot` завершается с кодом 1, если найдена проблема. `SCALE=2 npm run shoot` даёт retina-скриншоты
(в три раза тяжелее; в репозиторий не коммитим).
