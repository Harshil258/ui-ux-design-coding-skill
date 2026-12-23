# App redesign — starting specs, tail-post and process rules (detail)

Detail for `app-redesign-superapp-complete-account.md`. Open when implementing
sizes/spacing, or for MVP/shortcut/process questions. Every number here is
synthesis [S] — a starting spec to validate on real screens, never a measured
value from the source redesigns, which state almost no spacing, type, radius,
or colour values. Concept redesigns only; no metric data.

## Starting specs [S]

- **Super-app catalogue grid:** e.g. 4 columns, 2–4 rows for 8–16 services.
- **Balance strip:** two half-width cells or one row; label 12–13sp muted →
  amount 17–20sp semibold → chevron/small action. Compact strip sits under
  search, before favourites; a large balance block goes below favourites
  unless the product is wallet-first.
- **Food:** at least one complete restaurant card (image, name, rating, ETA,
  fee) above the fold on a ~700dp viewport.
- **Type scale:** screen title 20–22sp semibold (or absent when tab bar names
  the surface); section header 15–17sp semibold; tile label 13–14sp medium,
  max 2 lines; card title 16–17sp semibold, 1 line truncated; meta
  (rating/ETA/fee) 12–13sp regular secondary; amount/price 16–20sp semibold
  tabular numerals. Line-height ≈1.25–1.4×. Never shrink below 12sp to fit
  taxonomy — cut taxonomy.
- **Spacing rhythm:** 16–20dp screen margins; 24–32dp between sections;
  12–16dp between cards; 8dp icon-to-label; section header 12dp above its
  content and 24dp+ above the header (proximity: header belongs to what
  follows). Inconsistent gaps make equal elements look unequal.
- **Card anatomy:** restaurant image (fixed 16:9 or 4:3, reserved before
  load) → title+rating → cuisine·ETA·fee → optional offer; activity icon →
  summary → time/status → action; service tile icon → label.
- **Motion settling [S, not source evidence]:** sheets/cards ease-out
  ≈200–300ms, no overshoot on data surfaces; map camera eases to frame
  pin+destination then stops (drift reads as instability); reserve final-size
  skeletons for images/balances/ETAs — no layout shift after first paint.
  Source corpus has no durations/easings/gesture specs; do not cite it for
  motion values. Observed only: handwritten name-write welcome, gently
  changing hero photo, rotating banners, narrated loading. Rules: one
  signature motion tied to brand ritual beats generic transitions; ambient
  motion in hero/background only, never moving text/CTAs; carousel pauses on
  interaction and is never the only place a primary action lives.

## Presentation evidence (how redesigns were shown, not product UI)

Frames show Figma cursor/selection boxes mid-edit — live surgery on the real
screen, before-state first, element by element. On-screen captions highlight
one spoken word at a time; phone centred on plain beige background so the
screen is the only saturated object — background deliberately boring so UI
carries all attention. Before frames: equal-weight tiles, giant heroes, flat
white lists, promo above content. After: one saturated CTA, neutral cards,
larger readable numbers. Useful for design reviews: brand truth → plain-
language complaint → change → one-line summary ("A clearer Home, a bigger
map, restaurants sooner"), before/after always paired, complaint framed on
the user's first seconds.

## Tail posts: transferable product rules

Posts ~#100–#136 are mostly business/talking-head/podcast content; only 6 of
37 carry narrative understanding, the rest caption-only. Do not mine them for
visual tokens. Caption-only redesign mentions (fitness app, coffee brand)
must not be cited for layout claims until frames are supplied.

- **Lean MVP:** minimum feature set for early adopters, launch fast, learn
  from real users; sequence write-it-down → vision → audience → revenue model
  → MVP features → sketch → pitch → validate. Categorise must/should/could/
  won't; cut anything not solving the core problem. UI translation: super-app
  Home is an MVP problem — favourites + recents + catalogue is the minimum,
  every extra rail/promo must argue past the competition budget; validation =
  observed first-tap behaviour, not stakeholder preference.
- **One-tap shortcuts/widgets:** stacked glanceable widgets (calendar, journal
  prompt, reminders, news) + custom one-tap actions (create note, new meeting,
  play playlist) opening a single pre-filled prompt, not the full app. Same
  principle as favourites/recents/reorder: one tap → confirm/edit pre-filled
  values → done. A "shortcut" landing on generic Home is not a shortcut.
- **Single-mechanic game loop:** one target number, small set of playable
  numbers, four operators, level progression; menu = level + one PLAY button.
  UI translation: focused surface = one goal + exact inputs + one primary
  action; progression shown as "current + next", not a full map of everything.
- **Idea→product order:** splash/tone → onboarding (capture preferences, earn
  trust) → Home as control centre, instantly usable → full happy path first
  tap to outcome → only then other flows. Success: painful real problem, aha
  moment fast without hoops, habit via streaks/reminders/progress, launch
  small and refine from behaviour, something talkable. Copying a working app
  and fixing its weaknesses for an underserved niche beats "super unique".
- **AI design tools:** prompt-to-UI generators "great for wireframes and
  getting the idea out of your head", not polished design; outputs needed
  correction. Sketch-to-flow wireframe tools endorsed for validation speed.
- **Store screenshots are UI:** poor screenshots prevent downloads; judge the
  screenshot as the product's first screen.
- Combined order: validate → happy path → Home as control centre → hierarchy
  pass → one signature feature.

## Implementation notes (Compose/Flutter) [S]

- Model Home as one lazy list of typed sections (Header, State, Search,
  Favourites, BalanceStrip, Catalogue, Recents, Promo); order data-driven and
  A/B-testable; render a section only when it has content; state slot
  conditional (next trip/workout/reward only when present).
- Encode weight in tokens: one `featured` card size, one `compact` list card,
  no third size without a hierarchy reason; hero height cap so task actions
  stay in first viewport. Every state tile ships its "so what" as a required
  field, not optional copy.
- Tile/card composables anatomy-identical across sections; pass content, not
  layout variants. Fixed image aspect ratios and reserved heights for
  balances/ETAs prevent layout shift.
- Rides: map full-bleed background layer, header/sheet overlays; on sheet
  detent change animate camera padding so pin stays in visible region.
- Persist favourites order local + server, never silently re-sort. Log
  first-tap target on Home/Food/Rides to validate settling against frequency.
