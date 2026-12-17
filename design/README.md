# Design

The design system and mockups in the Open Design package format (`nexu-io/open-design`,
`design-systems/_schema`). Built by the Veai agent following the Open Design crafts
`craft/state-coverage.md`, `craft/accessibility-baseline.md`, `craft/anti-ai-slop.md`; inputs were
`docs/product/PRD.md` and `api/openapi.yaml`.

`DESIGN.md` is the design system itself: principles, colour, typography, states. Tokens live in
`tokens.css` (the only source of colours and spacing) and its mirror `tokens.json`. Components and
their kit are `components.css` and `kit.html`: SlotChip, SlotGrid, BookingCard, WindowHeader,
AttendanceRow, Banner. Screen mockups are `screens/student.html` and `screens/teacher-day.html`.
`state-map.md` is the bridge to development: an API field or error → a component variant → text and
action. `manifest.json` describes the package in the Open Design format, `png/` keeps screenshots
for 1280 and 390 px.

## Checks

```sh
cd design
python3 check_contrast.py                       # WCAG AA for every token pair
python3 check_tokens.py                         # tokens.json mirrors tokens.css
npm install && npx playwright install chromium  # once
npm run shoot                                   # screenshots to png/, overflow, target size, Tab focus
```

`npm run shoot` exits with code 1 if it finds a problem. `SCALE=2 npm run shoot` produces retina
screenshots (three times heavier; not committed).
