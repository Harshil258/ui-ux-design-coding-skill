> Detail file for `flutter-animation-settling-reels-20-39.md` — per-reel evidence, reels #20–#29 by plays descending. [O] observed/stated, [S] synthesis, [O-absent] not described in the digest (not proof of absence in the reel); no duration/easing/spring is observed unless marked [O]. The chunk file holds the cross-reel system and counts.

# @zeepalm.labs — reels #20–#29: per-reel evidence

### #20 — Netflix clone (9,569 plays)
- **App/domain [O]:** Streaming / media catalogue; personalised home "Good Morning Zeepalm 👋 / What's your next story?", featured series LAST LIGHT, NIGHT GLASS, "Trending Now" row (THE HOLLOW, NIGHT GLASS, IRONCLAD, VELVET VAULT), detail page, "My Netflix" profile tab ("Zeepalm Labs Premium Member").
- **Screens/flow [O]:** Home (hero + trending carousel) → tap THE HOLLOW → detail (2025 • 4 Seasons • 16+ • Sci-Fi, Play / + My List, synopsis, Rate/Like/Not for me/Share, Episodes / Trailers & More / More Like This tabs, Season 1 episode list) → back → profile tab (Next payment, My List, Downloads, Continue Watching, Account, App Settings, Help Center, Sign Out, Share Netflix).
- **Choreography:**
  - Trigger [O]: tap on poster card; tab tap for profile.
  - Entry order/stagger [O-absent]: no entrance sequence described.
  - From→to [O]: home → detail → home → profile; transition style not described.
  - Settle/overshoot/spring [O-absent].
  - Exit [O]: return to home (mechanism undescribed).
  - Hero/shared element [O-absent] — poster→detail is the canonical Hero candidate [S], but the digest never says the poster morphs/grows into the detail header.
  - Sheet/modal [O-absent]: none; profile is a full tab, not a sheet.
  - List/card motion [O]: horizontal "Trending Now" carousel exists; scroll physics, snap, parallax undescribed. Vertical episode list on detail.
- **Layout settling [O/S]:** Greeting header → full-bleed hero card (eyebrow "SERIES", big title, logline, Play + My List pair) → "Trending Now / See all >" → poster row [O]. Detail inverts to title block → metadata → actions → tab strip → episode rows [O]. Image-first, text-over-image; spacing not recoverable [O-absent]. Card anatomy [S]: poster art carries identity; title/meta/actions overlaid or beneath, never in a bordered container.
- **Components [O]:** Hero banner, poster carousel, Play/My List buttons, icon action row (Rate/Like/Not for me/Share), tab strip, episode list rows, profile menu list, bottom tab bar.
- **Flutter technique [S]:** `ListView` home, horizontal `ListView.builder`/`PageView` trending, `Navigator.push` detail, `Hero` on poster (candidate only), image `Stack` + gradient scrim, `TabBar` for Episodes/Trailers/More.

### #21 — "Suna" splash + sign-up (7,074 plays)
- **App/domain [O]:** Wellness/health ("A deeper understanding of you", hello@suna.health). Files: `splash.dart`, `morph.dart`, `moon.dart`.
- **Screens/flow [O]:** Blank white screen → Suna logo over abstract background → sign-up ("Sign up to start your journey with Suna", Continue with Apple / Google / Email, Terms/Privacy line) → email entry ("We will send you a sign-in link", typed hello@suna.health) → brief loading → "Welcome to Suna / Your journey starts today" with "Replay splash" button.
- **Choreography:**
  - Trigger [O]: app launch (splash); taps for auth choices; "Replay splash" re-triggers the splash — the demo is built to loop its hero animation.
  - Entry [O]: white → logo-over-abstract-background → sign-up. The morph/moon file names imply the logo/background *transforms* rather than cuts [S]; exact from→to shapes not described.
  - Settle/spring [O-absent]; caption claims "UNREAL" splash only.
  - Exit [O]: splash hands over to sign-up; loading state bridges email submit → welcome.
  - Hero/shared [O-absent]; logo persisting splash→sign-up would be the candidate [S].
  - Sheet/modal [O-absent]: email is a full screen, not a sheet.
  - List/card motion [O-absent]: three stacked auth buttons, no list motion described.
- **Layout [O/S]:** Centred logo splash → headline + subline → full-width stacked provider buttons → legal microcopy at foot [O]; welcome reduces to headline + replay action [O]. Whitespace is the layout device [S].
- **Components [O]:** Animated logo/abstract backdrop, provider auth buttons, email field, Continue button, loading indicator, replay button.
- **Flutter technique [S]:** `CustomPainter` morph (per `morph.dart`/`moon.dart`) driven by a single `AnimationController`, `AnimatedSwitcher`/route fade splash→auth, form validation + loading state swap on the Continue button.

### #22 — AI-identity orbital splash (6,776 plays)
- **App/domain [O]:** AI aggregation / identity ("One identity for every AI — Your preferences and context travel with you, to whichever AI you use next"). Files: `cluster.dart`, `splash_screen.dart` (+ `art.dart` in OCR).
- **Screens/flow [O]:** Single splash/onboarding screen, looping: black circular logo with white "M" appears → expands → six colourful AI service icons orbit around it → headline + subline + Continue button. No navigation beyond Continue shown.
- **Choreography:**
  - Trigger [O]: launch / loop.
  - Entry order [O]: centre logo first, then expansion revealing satellites — a clear centre-out stagger: anchor settles, children emerge.
  - From→to [O]: collapsed single disc → expanded cluster with six icons in orbit. Orbit is continuous motion, not a one-shot entrance [O: "orbital animation", "animation loops"].
  - Settle/spring [O-absent] for parameters; digest does state "custom painter logic controlling the orbital animation, blur effects, and satellite positioning" [O] — blur is part of the choreography (satellites presumably blur/scale with depth [S]).
  - Exit [O-absent]: Continue destination not shown.
  - Hero/shared, sheet/modal, list motion [O-absent].
- **Layout [O/S]:** Animated cluster occupies upper/centre field; copy block below it; Continue pinned at bottom [O]. One focal object, one message, one action — the splash template in its purest form in this chunk [S].
- **Components [O]:** Logo disc, six service-icon satellites, headline, subline, Continue button.
- **Flutter technique [O/S]:** `CustomPainter` + orbital maths and blur are stated [O]; implementation [S]: repeating `AnimationController`, per-satellite angle/radius/phase offsets, `ImageFilter.blur` or painter blur scaled by orbital depth, icons as positioned widgets or painted images.

### #23 — Fitness "Today" dashboard (6,097 plays)
- **App/domain [O]:** Fitness/health dashboard, "good morning maya". Files: `today_screen.dart`, `arc_header.dart`, `nav_bar.dart`, `fitness_card.dart`.
- **Screens/flow [O]:** Single Today screen, vertically stacked, with a swipeable top carousel of scheduled workouts (Strength 6:00 pm "Upper body push", Cycle 7:15 am "Power loop", Yoga 8:00 am "Open the hips"); below: Workouts this week (M–S, 5 of 6 goal), Body today (7,842 steps, 58 bpm), readiness 82 "Pinned to train" (7h 45m sleep, 64 ms HRV), Fuel 1,640/3,000 kcal with protein/carbs/fat/water bars, Up next (Leg day, tomorrow 7:00 am). Bottom nav: Today, Progress, + others.
- **Choreography:**
  - Trigger [O]: horizontal swipe on workout carousel.
  - Entry/stagger [O-absent]; no entrance described despite "SO CLEAN" caption.
  - From→to [O]: carousel card → next workout card; each card carries category, time, title, subtitle, and set chips (Bench 4x8, Press 3x10, Dips 3x12).
  - Settle/spring [O-absent]: snap/overshoot behaviour of the carousel not described — do not assume `PageView` physics.
  - Hero/sheet [O-absent]. List motion [O]: vertical dashboard scroll implied by stacked sections [S]; only carousel swipe is explicit.
- **Layout settling [O/S]:** Greeting + weekly summary line → hero carousel card → two-up metric cards (week / body) → readiness card → fuel card with macro bars → up-next card → bottom nav [O]. Card anatomy is the chunk's clearest dashboard grammar [S]: eyebrow label ("Body today", "Fuel"), one dominant number, supporting meta, progress bar/chips; generous card separation, sentence-case microcopy ("4 workouts done this week. One to go.").
- **Components [O]:** Arc header (per filename), workout carousel cards, week dots, metric tiles, readiness score, macro progress bars, up-next card, custom nav bar.
- **Flutter technique [S]:** `PageView`/horizontal `ListView` carousel, `CustomPainter` arc header, reusable `fitness_card`, custom progress bars and bottom nav.

### #24 — "Repday" gym-tee shop (5,979 plays)
- **App/domain [O]:** E-commerce, apparel ("NEW DROP TRAINING COTTON", tees hanging on a line).
- **Screens/flow [O]:** Browse: scroll through black/gray/navy/green/beige shirts → tap → product page "Heather Tee $34.00" → cycle colour options (white/blue/orange) and sizes (S/M/L/XL), select XL → "Add to bag" → confirmation "Added to bag".
- **Choreography:**
  - Trigger [O]: scroll, tap product, tap colour/size, tap Add to bag.
  - Entry/stagger [O-absent].
  - From→to [O]: hanging-tee browse → product detail; colour tap changes the garment colourway; size tap changes selection; CTA label/state flips to "Added to bag" — a confirmation micro-state in place, no cart navigation [O].
  - Settle/spring [O-absent]; the "hanging on a line" presentation suggests sway/pendulum or scroll-linked swing [S] — not stated, do not claim.
  - Hero/shared [O-absent]; tee image browse→detail is the candidate [S].
  - Sheet/modal [O-absent]: size/colour are inline selectors, not sheets.
  - List/card motion [O]: shirt scroll (direction/physics undescribed).
- **Layout [O/S]:** Editorial drop header → product-as-hero (garment large, minimal chrome) → name + price → colour row → size row → full-width CTA [O/S]. Selection state must read at a glance (XL chosen) [O]; exact selected styling undescribed.
- **Components [O]:** Product rail/line, product image, price, colour swatches, size chips, Add-to-bag button with success state.
- **Flutter technique [S]:** Product `ListView`, `AnimatedSwitcher`/colour-tween on garment, chip selection state, button state machine (idle → added), possible `Hero` (unconfirmed).

### #25 — Travel/social map (5,963 plays)
- **App/domain [O]:** Travel + social mapping; map centred Ikeja/Lagos with photo pins ("Baja/Boja Trip", "Kriss Pa", "Waterfall"), stats "9 places / 8 cities", Feed of traveller posts. Files: `map_screen.dart`, `map_layer.dart`, `feed_screen.dart`, `post_card.dart`.
- **Screens/flow [O]:** Map (search field, Pins, "Shared with friends") → scroll/pan map → tab switch → Feed (posts by Sarah Ana @sarahana, Kriss Ade @krissade). Bottom tabs: Map, Explore, Gallery, Profile.
- **Choreography:**
  - Trigger [O]: map pan/scroll, tab taps.
  - Entry/stagger, settle/spring, exit, Hero, sheet [O-absent]. Pin tap → detail is not described; pins are presentational in the digest.
  - List/card motion [O]: feed is a post-card list (`post_card.dart`); entrance/scroll motion undescribed. Map layer separation (`map_layer.dart`) implies pins/labels composite over base map [S].
- **Layout [O/S]:** Full-bleed map with floating search + pin cards; stats strip (places/cities); feed switches to conventional social card stack (avatar, name, handle, photo, caption) [O]. Two layout modes: spatial canvas vs. chronological cards, unified by bottom tab bar [S].
- **Components [O]:** Map canvas, photo pins, search field, stat counters, post cards, bottom tab bar.
- **Flutter technique [S]:** Painted/image map layer with positioned pins (`Stack` + `Positioned`), pan handling, `IndexedStack` tab shell, reusable post card. No evidence of a real maps SDK [O-absent].

### #26 — "REPLINE" workout logger (5,791 plays)
- **App/domain [O]:** Strength-training logger; black splash "REPLINE".
- **Screens/flow [O]:** Splash → home ("TODAY 3 Nov, Tue", "6 exercises Lower Body", Let's go, "Do another workout >", 725 KCAL calorie deficit +1,425/−700, Log Intake) → workout detail (Squat, Smith Leg Press, Leg Extension, Machine Hamstring Curls, Standing Calf Raise, Vertical Barbell Walk, each with set counts) → "Let's go" → "Starting workout" countdown 3→2→1→Go ("First up: Squat (Barbell), 4 sets", "Tap to skip") → logging screen (1 of 6, Squat (Barbell), How to / Swap, Last: 90 kg x 7, set rows #1–#4 weight/reps, + Add set, "Log set N: 60 kg x 10") → back home.
- **Choreography:**
  - Trigger [O]: launch (splash), taps, countdown auto-advance with tap-to-skip.
  - Entry [O]: splash → home; countdown numerals replace each other 3-2-1-Go. Numeral transition style (scale/fade/slide) [O-absent].
  - From→to [O]: list → countdown interstitial → per-exercise logger; set rows fill sequentially as sets are logged (#1…#4 each becoming "60 kg x 10").
  - Settle/spring [O-absent].
  - Hero/sheet [O-absent]; countdown is a full-screen interstitial, not a modal [O].
  - List motion [O]: exercise list and set-row list; row-add animation for "+ Add set" undescribed.
- **Layout [O/S]:** Big-number home (giant "6", exercises/Lower Body, kcal block) → dense but scannable exercise rows (name left, sets right) → centred countdown → logger with exercise title, last-performance reference, tabular set rows, sticky log CTA [O]. Hierarchy alternates poster-scale numbers with table-scale data [S].
- **Components [O]:** Splash wordmark, stat blocks, exercise rows, countdown, set-input rows, Add-set button, Log-set CTA, How to/Swap actions.
- **Flutter technique [S]:** Timed splash route, `AnimationController`/timer-driven countdown with `AnimatedSwitcher` numerals, list builders for exercises/sets, numeric input fields, stateful set-logging flow.

### #27 — Weather with dotted skyline (5,207 plays)
- **App/domain [O]:** Weather, dark mode. Files: `weather_screen.dart`, `temperature.dart`, `picker.dart`, `chart.dart`, `scene.dart`.
- **Screens/flow [O]:** Single screen cycled through conditions: 18° Light rain → 16° Sunny → 10° Sunny → −2° Partly cloudy → 27° Partly cloudy → 31° Clear → 14° Light rain; "Search city", daypart labels 6 AM / Noon / 6 PM. Background gradient shifts cool blue-gray → warm gold with temperature; animated dotted city skyline at bottom changes with weather.
- **Choreography:**
  - Trigger [O]: picker/cycle through temperatures (input gesture not specified — scroll, drag, or auto-cycle all possible [O-absent]).
  - Entry/from→to [O]: temperature value, condition label/icon, background gradient, and skyline scene all change together per state — a whole-scene cross-state morph rather than isolated widget animation.
  - Settle/spring [O-absent]; whether numbers tween/count or snap is not stated.
  - Hero/sheet/list [O-absent]; `chart.dart` implies a temperature chart component [S] not described in narrative.
- **Layout [O/S]:** Giant temperature numeral + condition label as hero, search affordance, daypart/chart zone, skyline anchored to bottom edge [O/S]. Scene-as-background, data-as-foreground; gradient does the emotional work [S].
- **Components [O]:** Temperature display, condition icons, gradient backdrop, dotted skyline, city search, daypart labels, (chart [S]).
- **Flutter technique [O/S]:** `scene.dart`/`temperature.dart` separation implies painted dotted skyline (per-dot variation) + tweened gradient [S]; picker state rebuilds scene parameters.

### #28 — Step Tracker UI Kit "innur" (5,089 plays) ★ labelled animations
- **App/domain [O]:** Step/activity tracker, dark mode; "Step Tracker UI Kit — Pure Flutter · every pixel animated". Today: 8,412 steps, #3 of 12, 6.24 km, 412 kcal, 84% of goal, "Synced from Health · 2 min ago"; leaderboard Noah Feldman 12,740 / Amara Okafor 9,155 / You 8,412 / Leo Marchetti 7,980 / Sofia Ramos 7,412 / Kenji Watanabe 6,890.
- **Screens/flow [O]:** Splash/logo → Today dashboard → group filter (Global / My team) → ranking/podium → scroll interactions → splash handover; closes on floating mockups + title card.
- **Choreography — the ten named animations [O labels]:**
  1. **Self-drawing mark** — logo stroke draws itself in (path-draw entrance).
  2. **Swept week rings** — circular progress rings sweep to value.
  3. **Staged entrance** — dashboard elements enter in sequence (explicit stagger; order/interval not given).
  4. **Count-up steps** — numeral counts up to 8,412.
  5. **Group filters** — Global/My team toggle animates the ranking set.
  6. **Podium rise** — top-3 podium bars/avatars rise into place (vertical from→to).
  7. **Momentum scroll** — list scroll carries inertia.
  8. **Rubber-band pull** — overscroll stretches and rebounds (explicit overshoot-and-return quality).
  9. **Numbers bounce** — numerals settle with a bounce (explicit overshoot on numeric change).
  10. **Splash handover** — splash transitions into home (shared-element-style handover implied by name [S]; mechanism not stated).
  - Triggers [O/S]: launch (1–4, 10), filter tap (5), rank reveal (6), scroll/pull gestures (7–8).
  - Hero/sheet [O-absent] as named items; no modal in flow.
  - Durations/curves/spring constants [O-absent] for all ten.
- **Layout [O/S]:** Dark dashboard: date/steps hero number → secondary stats row (km/kcal/%) → sync microcopy → segmented filter → ranked list with podium emphasis for top 3 [O]. "You" row is identity-anchored inside the ranking [O]. Card anatomy: big tabular number first, context second [S].
- **Components [O]:** Logo mark, week rings, step counter, stat row, segmented filter, podium, leaderboard rows.
- **Flutter technique [S]:** `CustomPainter` path-draw (dash/trim), arc sweep painter, staggered `AnimationController` intervals, `Tween<int>` count-up, animated list/filter transition, podium height tween, `BouncingScrollPhysics`/custom overscroll for rubber-band, spring/bounce curve on number change.

### #29 — Nutrition "Nouriva UI Kit" (4,943 plays) ★ labelled animations
- **App/domain [O]:** Nutrition onboarding + dashboard; custom painter code shown. "Good Food, Good You" (floating avocado/broccoli/tomato/chickpeas over salad bowl) → "Healthy choices, made simple" (High-Protein 25g, Low Sugar 5g, Rich in Fiber) → "Nourish Every Day" dashboard (Daily Calories 1800, Water Intake 2.5L, Meal Logs, Today's Plate, Weekly Goal: Achieved).
- **Screens/flow [O]:** Onboarding pages (Skip) → dashboard; dark bokeh presentation, multiple phone mockups, closing title card.
- **Choreography — ten named animations [O labels]:**
  1. **Spring-in copy** — headline/body enter with spring settle (explicit overshoot quality on text).
  2. **Brush underline** — underline draws/brushed in under copy (path-draw accent).
  3. **Elastic paging** — page transitions stretch/overshoot between onboarding pages.
  4. **Morphing dots** — page-indicator dots morph (size/shape) with page change.
  5. **Video cross-fade** — backdrop media cross-fades.
  6. **Spring press** — buttons/cards compress-and-rebound on press (explicit press feedback).
  7. **Living backdrops** — ambient background motion (floating ingredients/bokeh [S] linkage).
  8. **Peek & settle** — next element peeks in then settles (overshoot-then-rest entrance).
  9. **Swipe up flick** — vertical flick gesture transition.
  10. **Swipe to flick** (label variant in ON-SCREEN) — flick-dismiss/advance.
  - Triggers [O/S]: page swipe/flick (3,4,9,10), press (6), entrance (1,2,8), ambient loop (7).
  - Hero/sheet [O-absent]; onboarding is full-screen paging.
  - Parameters [O-absent] throughout.
- **Layout [O/S]:** Food imagery as hero with floating ingredient layer → headline + subline → benefit tag cards (nutrient + grams) → dashboard stat cards [O]. Copy sits low, imagery high; dashboard converts the same card grammar to numbers [S].
- **Components [O]:** Floating ingredient layer, headline copy, brush underline, tag/stat cards, page dots, dashboard tiles.
- **Flutter technique [S]:** Spring/`Curves.elasticOut`-family for copy and press (choice, not observed), painted brush stroke, `PageView` custom physics for elastic paging, animated dots, `FadeTransition` cross-fade, parallax floating elements.
