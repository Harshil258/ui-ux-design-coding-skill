# App redesign system — super-app, travel, food, fashion, fitness

Core: diagnose equal-weight competition, demote before adding, separate
verbs/state/records, promote the personal (favourites/recents/repeat), give
the worker element (map/restaurant/service) the background and first fixation,
promo last.

Evidence (2026-12-23): 137 posts (97 video/22 carousel/18 image), 44 redesign
captions, ~19–25 cases across ~19 apps; same app video+carousel = one
decision, not independent proof. Watched/listened verification supersedes
caption-only reading: shared 5-slide carousel (no audio) plus 25 of 28
redesign reels downloaded (3 unavailable), 200 frames read, 18 voiceovers
transcribed (short reels music/before-after, 1 no audio). Corpus spans
2021–2026; design-bearing set is detailed carousels + narrated videos, other
posts business/personal or title-only and excluded from rules. [O]=observed caption/transcript/on-screen/frames;
[S]=synthesis/starting spec, never a measured source value. Concept redesigns
only — no usability/metric/accessibility/shipped-outcome data; rules are a
critique method and plausible layout system, not validated results. Source
states almost no spacing/type/radius/colour values; relative hierarchy is the
evidence. Tail posts are mostly business content: product/process rules only
(detail file), never visual tokens. No source links; brand names identify the
pattern.

## 1. Diagnosis: competition for first fixation

Failures are stated in weight terms [O]: "a lot competing for attention the
moment you open it", "nothing tells you where to look first", "everything has
roughly the same level of importance", favourites "buried", hero "used to
promote rather than help you travel", "minimal doesn't always mean clear".

- **Worker rule [S]:** one worker per surface, rest is support — Home: the
  favourite/repeat service; Rides: map+pickup; Food: an orderable restaurant
  card. Worker not visible, largest, and first-fixated in the initial
  viewport = failed screen, however complete its filters/categories.
- **Blur test [S]:** squint/blur to ~10% detail; one element reads "start
  here". Ties in size+saturation+contrast: demote all but one. Fix by
  demotion before addition; never add a third element to solve competition.
  Budget: first viewport ≤1 saturated hero + 1 primary CTA; each extra loud
  element (promo, balance, chips) must quiet/remove another. Area is
  zero-sum — name what paid for what.
- Ask in order: frequent job visible without scroll/tap? Two elements, same
  job? Screen doing a different job than its name? Decoration stealing the
  job's space? Personal/state absent where it would decide the next tap?

## 2. Method

1. **Brand truth [O]:** one sentence — what walking in/holding the product
   feels like (teal-yellow gym, name handwritten on a cup, navy airline).
   "Still [brand]. Just with a much clearer direction": keep visual language,
   reorganise experience. A screen that could belong to any competitor fails.
2. **One-sentence diagnosis** before drawing.
3. **Three surfaces [O]:** Home → core task → menu/navigation, top-to-bottom
   ("Starting at the top…"). Moves spoken problem→verb: reduce/move up/
   combine/remove/replace/bring back/make prominent/simplify; never "add
   decoration". User thought: look first, tap first, repeat fast.
4. **Five moves:** remove/demote oversized or duplicated → group flat lists
   into named sections → promote personal → give core content space → at most
   one signature feature, only if it removes a decision burden.
5. **Spare what works, say so [O]** (unchanged splash, pass "not redesigned
   for the sake of it", strong category page hierarchy-only). List what you
   are NOT changing; restraint protects learned behaviour.
6. **Close one line per surface [O]:** "A clearer Home, a bigger map on
   Rides, and restaurants sooner on Food." Tab job >6 words = IA unsettled
   [S]. Justify by first-seconds user sentence; "cleaner" banned unless
   followed by what became findable.

## 3. Settling order

Canonical stack [O]: **identity/greeting → state (balance/points/battery/next
event) → search/primary input → favourites/usual → main task → repeat/recents
→ named discovery → promo last → exhaustive lists.** Nothing floats without a
section label; personal state/shortcuts always above discovery/promotion.
Search sits header/under state/in hero by intent (§8), never below a promo.
Upsells may use leftover space only on high-frequency utility screens, after
the primary job is unmistakable.

- Frequency×urgency [S]: daily+urgent first viewport thumb-reachable; weekly
  one scroll/tap; rare Profile/overflow. Re-audit as usage data changes.
- Stable anchors [S]: search, favourites, balance, bottom nav at identical
  coordinates across sessions/tabs; personalisation changes content, never
  anchor position/size. Reserve final-size space/skeletons — layout shift
  recreates "nothing tells you where to look first".
- Bottom zone [O]: mid-task/door-moment only (basket/checkout, pass/QR,
  log/create, favourites, List item), one centre hero max. Persistent CTA
  bars carry state (count+total, spaces left); badges only claimable value.
  Search/filters top (starting tools), commitment bottom (finishing);
  destructive/rare actions top or overflow [S].
- Top-right profile/notifications frees a tab but is contested on thumb reach
  [O, unresolved]: frequent bottom; infrequent top-right only if bottom is
  full of higher-frequency destinations — test it [S].
- Tab surgery [O]: each tab one unique honest job. Delete duplicate (Browse
  into Home → Favourites takes slot; loyalty Home deleted, core earn/spend surface lands),
  rename liar (Search-that-is-Home → Home + real Search), remove fragmenting
  top tabs into one rich scroll. Freed slots to buried-but-loved features.
  Text-only tabs only for typographic brands; icon+label default.
- Two competing nav systems = defect; two nested levels (categories top,
  secondary row to narrow) = fix [O].
- Containers [S from O]: rails = personal/ranked, rows capped (posters 2);
  grid = comparable inventory after featured separated; accordion = deep
  taxonomy, popular first/pre-expanded; list = time-ordered/exhaustive,
  headers do hierarchy. Quick action on tile; common verb never needs detail.

## 4. Home and super-app IA

- **One focused job [O]:** overlapping screens merge/delete (Home+Browse,
  Home+Order); jobless Home deleted. Test [S]: "Home exists so the user can
  ___ in under 5 seconds", distinct from every tab, or merge/delete.
- **Payload [O]:** greeting/identity (name, time, "Hungry, [name]?", hand-
  written name) → state/next event (next flight when booked, progress+next
  workout, battery+parked location, club form/next fixture) → singular
  primary task → repeat/favourites → discovery demoted. Weight [S]:
  greeting+state ≈ top third, primary+repeat middle, discovery below.
  Header stays one quiet line (location/address + avatar/notifications). Promotion moves down,
  never deleted. Primary CTA is stateful/context-aware: in-restaurant Eat In
  leads else nearest Collection with inline location confirmation; live
  session changes race card; next-flight only when booked.
- **Separate kinds [O→S]:** service=verb, balance=state, recent=record. Never
  interleave in one rail (eye re-classifies every tile); group by kind, label,
  constant tile anatomy per group. Case: two sideways service rows with
  Balance+toll amongst them.
- **Money = persistent context [S]:** compact neutral own section under
  search/header, glanceable (label→amount→Top up/View), quieter than
  services; alert weight only when low/negative, then settles back. Never in
  a service grid at icon weight.
- **Favourites first service block [O]:** 3–4 large tiles (cap 4 [S]),
  personal frequency, stable order (muscle memory; re-rank only explicit edit
  or sustained shift), editable from section header, value sublabel ("Captains
  nearby", "50% off"). Duplicated in catalogue only with identical icon/name/
  destination.
- **Catalogue calm grid, not sideways rows [O→S]:** rails hide inventory and
  force a second axis; 8–16 services fit a grid, "See all" beyond ~12; rail
  only with ≥16dp peek + See-all header [S].
- **Recents = continuation [O]:** 2–3 rows (icon, summary, time/status,
  price+date), Repeat/Reorder/Track one tap to pre-filled flow, not service
  home; filterable by type. Weight [S]: favourites largest, recents medium,
  catalogue smallest; personal > generic > promotion. Personalisation is
  hierarchy, not decoration.
- **Cold start [S]:** no empty labelled sections (teach ignoring headers);
  catalogue first + pin affordance; sections appear at ≥1 real item; empty
  space to inspiration, never blank/generic promo.

## 5. Map-first rides and transit

- Map is background/canvas/primary input [O→S]; chrome floats, never frames.
  Header collapses to floating back + title pill or into sheet. Spec ≥55–65%
  viewport height idle [S].
- Pickup is a fact to confirm, not a field to fill [O→S]: GPS pin + address
  row ("Pickup: <street> · Change"), one-tap correction. Pre-answer device-
  known (location, home/work, last destination); never empty "Where from?"
  with location permission.
- Destinations before typing [O]: recent/favourite (Home, Work, last 2–3)
  under "Where to?", visible before keyboard, field in thumb zone. Typing is
  fallback for new places.
- Sheet [S]: 2–3 detents (search+saved; vehicles+price; details/payment);
  map visible except full detent; re-centre pin/route into remaining visible
  map — pin under sheet is broken. Vehicle rows: price+ETA together, same
  baseline. States (searching→assigned→arriving→in-trip) keep same map/pin,
  sheet swaps in place [S].
- Transit [O]: street/tube toggle, nearest stations + walk minutes,
  line-coloured markers, draggable sheet, results duration/changes/price
  first, expand step-by-step/live departures/stop count.

## 6. Food discovery

Order [O]: delivery context (quiet) → search → cuisines under search →
filters **including Favourites** → featured restaurants, first card visible
without scrolling → promo → full list.

- Categories are a means, restaurants the end [S]: time-to-first-orderable-
  item target 0 scrolls. Taxonomy visible, zero inventory = named defect
  ("plenty of categories and filters, but not a single restaurant in sight").
- Personalisation as filter [O]: Favourites/Ordered before/Offers chips
  compose with cuisine/sort; ≤5 visible chips [S].
- Promo only after something orderable seen [O→S]: below first restaurant
  block, one per viewport, never carousel above content. Same on Home.
- Favourite = reorder speed [O→S]: last-order/Reorder on card or one tap
  deep, else it's a bookmark. QSR repeat settles above exploration. Sticky
  taxonomy only after first card seen [S].

## 7. Background vs text weight

- Levels [S]: L1 worker largest/full saturation/boldest; L2 decision data
  (price/ETA/rating/balance) semibold tabular; L3 labels/taxonomy medium
  secondary 13–15sp; L4 chrome/marketing quietest. One L1 per viewport.
- Background groups, text names [S]: tint/elevation/spacing show belonging so
  headers stay small; if header must be large to read, fix container. One
  tinted band = scroll landmark replacing dividers/headings [O].
- Hero budget [O]: shrink when it pushes job down (airline hero, busy clothing
  hero, EV graphic, rides header, logo/balance ring); enlarge when imagery
  is product (fashion campaign, food, posters, map, hotel hero with booking
  embedded). Rule [S]: image helps choose → space; only brand recognition →
  shrink/rotate/delete. Logo never hero in own app ("We already know we're
  in the app"). Decoration shrinks a little, control/value grows a lot. Hero
  earns space by personal/recognisable (flown-to destination, your gym, your
  name) or smaller. Primary + first content visible after hero, unless
  full-bleed product carries 1 CTA + escapes [S].
- Text over image [O→S]: simplify/crop photo + enlarge words as one move;
  quiet zone or solid band; shorten headline before shrinking, one line,
  often question ("Where to next?"); 1 headline, 1 CTA, ≤3 text routes;
  scrim/solid chip; only L2 overlays imagery, body/address on solid below;
  survive worst rotating frame. Image shrinks → headline bolder: weight
  conserved picture→type [O].
- Brand colour bands, not floods [O]: dark top band = identity/anchor (navy),
  content light below; muted app vs loud physical brand → saturation up on
  headers/accents/bands, reading calm. Structure screens carry colour field,
  content screens neutral (photography supplies colour). Flat field + equal
  white cards = colour without hierarchy. Colour-as-state full-field untested:
  mode changes only. Darken background last, for foreground contrast.
  Persistent chrome lightest; saturated dark tab bar out-shouts content —
  soften to brand tint. Budget [S]: one brand colour L1/CTA, semantic
  sparingly, rest neutral; services by icon+label in unified container, not
  rainbow tiles.
- Real content over illustration [O]: purchasable tiles show photo/poster/
  logo, icons for actions; add count/rating/price cue. Photo privilege top
  few + See-all; uniform photo grid = equal weight prettier. Top zone human
  terms [O→S]: street address not postcode, store+distance/closing, gate,
  busyness; precision deeper. Dark backgrounds: marks/posters carry scanning.

## 8. Hierarchy, cards, forms, disclosure

1. Shrink loud, don't just grow quiet [O] (balance/boost, progress wheel,
   heading, logo, hero cut to fund fix). Equal options ≠ equal weight:
   group/order — "You can still access everything. You just don't need to see
   everything at once." Differentiate ≥2 of size/position/colour/imagery/type.
   Group before styling.
2. Labels on primary/consequential icons, quick actions editable [O];
   icon-only only memorised marks (logos, line colours).
3. Outcome not number [O]: what balance buys, search-by-balance, shortfall,
   goal %; reward distance + next reward named; earn progress/checkpoints
   ("how close you are", "exactly what you need to do") in the tile.
4. Cards [O→S]: deciding number biggest; metadata on card (rating/ETA/fee/
   kcal/spaces/form), not detail; anatomy image/logo→name→deciding number→
   1–2 meta→one quick action, identical everywhere, scan by position. Large
   only primary/state/single featured; list compact ≥2–3 per viewport.
   Competing deal tiles → one featured carousel.
5. Search by intent [O]: prominent/dedicated when primary (film/journey/menu,
   scope chips All/Cuisines/Restaurants/Dishes, search-in-category, inline
   category expand); out of oversized header when browse-first, own structured
   screen. Strong category page: only Filter+Sort controls survive.
6. Forms defer decisions [O]: two key fields first; mode never pre-choice
   (return/one-way/multi-city) — optional add/remove, open-return on demand,
   multi-city escape hatch kept (deletion contested). Secondary selectors in
   sheets, result visible on form; flexible-dates toggle inline. Preference = one question/screen, radio
   cards/chips, Next pinned; known data = one sectioned card. Helper explains
   why plainly. Computed result: narrate loading in user language, show
   reasoning, fully editable before commitment. Draft + persistent CTA.
7. Disclosure [O→S]: hide settings, surface comparisons. Layer 1 status + one
   urgent action (charging stop, PIN); weekly controls behind named expander;
   pop-up-hidden comparisons surfaced inline; daily status never behind tap.
8. State-aware Home [O→S]: state machine not fixed layout — booked/none,
   reward ready, low battery (Find charger only then), at venue, charging
   expands only while charging, boarding pass on today's card.

## 9. Domain patterns

Travel: question search + status shortcuts + renamed travel updates +
next-trip when booked; booking one card optional return; companion, not only
funnel. Food/QSR: repeat/favourites/rewards above exploration, basket bottom
nav, context mode. Fashion/marketplace: inventory imagery is interface,
chrome shrinks until products in first viewport, membership wallet card, sell
uploader+draft+pinned CTA. Fitness: progress+next session are home, pass/QR
bottom-centre door element, streaks in status zone. EV: status > control >
configuration, state re-settles screen. Media: sectioned scroll capped rails
named by intent, search = structured browse. Worked per-app examples: detail.

## 10. Anti-patterns

Equal weight/nothing first · hero/logo first viewport, actions below fold ·
promo above state/shortcuts/inventory · filters with zero results · two nav
systems/two tabs one job · favourites/basket/pass buried, comparisons in
pop-up · mode pre-choices, long-form quick task · flat ungrouped lists ·
illustrations for product photos · flat brand field + equal white cards ·
dark tab bar out-shouting content · muted app vs loud physical brand ·
minimal directionless home · system language headers · rare controls on daily
screen · equal login hierarchy · number without meaning · redesigning working
screen for its sake.

## 11. Audit checklist

Home job distinct or merge/delete? State/next event first viewport? One
primary, one first-read (blur)? Favourites/repeat above catalogue, promo below
usefulness? What oversized element funds fix? Equal grid → featured+compact?
Chrome lightest? Hero choice-bearing sized so? Text-over-image quiet/short/
one CTA/worst frame? Stack identity→state→search→favourites→repeat→discovery
→promo→exhaustive? Bottom mid-task, one centre, CTA carries state? Tabs unique
honest? Rails capped/grid comparable/accordion deep? Deciding number largest,
one quick action, numbers on tiles? Settings hidden/comparisons surfaced/
status not behind tap? Two form fields first, modes optional? State-aware?
Anchors fixed, no shift, no empty cold-start sections? NOT changing what, why?

## 12. Gaps

No accessibility evidence (contrast/targets/dynamic type/screen reader; tab
size/thumb critique unresolved) — pair HIG/Material 3/WCAG before shipping.
Contested/untested: deleting multi-city, top-right profile, text-only tabs,
full-field colour, glass (chrome over photo/gradient only, never body/prices).
Strongest core: equal-weight diagnosis → remove/group/promote-personal →
settling stack → hero budget → state-aware home → decision-deferral. Weakest:
glass/colour-field — accents not skins until tested. Implementation specs:
detail file.

## Detail Files

- `references/app-redesign-per-app-cases.md` — per-app worked cases (super-app,
  loyalty, food, travel, fashion, marketplace, media, sport, fitness, EV,
  pet, glass). Open with `muse.read` for a named domain or worked example.
- `references/app-redesign-specs-and-tail.md` — starting specs (type, spacing,
  catalogue/food, motion), Compose/Flutter implementation, presentation
  evidence, tail product/process rules (MVP, shortcuts, game loop). Open with
  `muse.read` when implementing sizes/code or for MVP/process questions.
