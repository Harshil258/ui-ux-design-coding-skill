> Detail file for `flutter-animation-settling-complete-account.md` — per-reel evidence, reels #40–#59 by plays descending. [O] observed/stated, [S] synthesis/reconstruction, ND not described; no duration/easing/spring below is observed unless marked [O]. Open when a specific reel, chunk count, or labelled effect is needed; the main file holds the system.

# @zeepalm.labs — Chunk 2 Analysis (Reels #40–#59 by plays)

Source: `/tmp/zeepalm/digest/chunk2.md` (20 reels, 4,238 → 2,817 plays).
Method / honesty rule: **[O]** = explicitly stated in caption/narrative/on-screen text of the digest.
**[S]** = synthesis / implied Flutter technique / plausible mechanism — NOT observed.
**ND** = not described in the digest. The digest is a narrative summary, not frame-by-frame
inspection: entry order, stagger, easing curves, durations, overshoot and exit choreography are
almost never described. Where ND, do not treat any [S] reconstruction as fact. No duration/easing
below is presented as observed; the only motion vocabulary actually named on-screen is in #59
("spring picker", "morphing face", "fluid colour") and #41/#59 title cards ("every pixel animated").

---

## Per-reel extraction

### #40 PocketChef — recipe app (4,238 plays)
- **Domain [O]:** Food / home cooking. Mascot-led consumer app.
- **Screens/flow [O]:** White loading → splash (tomato-chef mascot, "Small Bites, Big Smiles!",
  Get Started / Sign In) → Home ("Good morning, John Doe", search, Today's Pick card, category
  row Breakfast/Lunch/Dinner/Snacks, Popular Recipes) → Recipe detail (Creamy Pasta: time,
  difficulty, servings, kcal/protein/carbs, ingredients) → Guided cooking steps 1/4→4/4
  (Next step / Finish, per-step minutes) → Profile tab (stats, Premium Chef). Bottom nav
  Home/Recipes/Favorites/Profile.
- **Choreography:** Trigger = taps (Get Started, recipe card, Start Cooking, Next step, tab) [O].
  Entry order/stagger ND. From→to: loading→splash→home→detail→step sequence [O as sequence,
  transition style ND]. Settle/overshoot/spring ND. Exit ND. Hero/shared element ND (recipe
  image home→detail is a candidate only [S]). Sheet/modal: none described [O-absence].
  List/card motion ND. Step advance is a discrete 1/4…4/4 state change [O]; whether it slides,
  fades or pages is ND.
- **Layout settling:** ND. [S] Fixed bottom nav + scrollable home; detail reserves stat row
  (kcal/protein/carbs) so content below does not jump when values load — inference only.
- **Components [O]:** Search field, hero pick card w/ CTA, category chips/tiles, recipe cards,
  nutrition stat trio, ingredient rows, progress fraction (1/4), primary CTA, profile stat trio.
- **Flutter technique [S]:** `PageView`/indexed step state or `AnimatedSwitcher` for cooking
  steps; `ListView`/`CustomScrollView` home; bottom `NavigationBar`; named-route push to detail.
  Mascot is an asset illustration, not evidence of custom painting.

### #41 CareCircle — Family Care UI Kit (4,117)
- **Domain [O]:** Family caregiving / medication adherence. Explicitly a sold UI kit
  ("Family Care UI Kit — Pure Flutter · every pixel animated", comment CODE CTA).
- **Screens/flow [O]:** Onboarding ("Care for the people who cared for you", Create your circle /
  I was invited!) → Home greeting Sara + circular "Family orbit" (Grandpa Joe, Nana Rose, Mom,
  Dad, Leo; 5 members, 4 of 5 doing well, 11/12 meds, next visit) + Quick actions
  (Meds/Timeline/Messages/Profile) → Shared Timeline (breakfast logged, missed 9:00 Metformin,
  "Nudge Grandpa" → "Nudge sent") → Grandpa Joe profile (78, bpm/BP/steps/sleep, visits) →
  Medicine Sheet (Metformin schedule Morning/Afternoon/Evening, "Who's on it?" Mom/Dad assign,
  Send gentle reminder → "Reminder sent to Mom", Mark as taken → "Dose logged") → Timeline
  filters Meds/Activity/Visits → Daily Progress 99% adherence (12/12) → Quick Add menu
  (log dose / share moment / reading / visit) → title cards.
- **Choreography:** Triggers = taps on orbit member, Nudge, assign, mark-taken, filter, Quick Add
  [O]. Button label/state morphs in place: Nudge Grandpa→Nudge sent, reminder→sent,
  taken→Dose logged [O] — same-slot state replacement, no navigation. Entry/stagger ND.
  Settle/spring ND. Exit ND. "Hero profile" in narrative [O wording] is ambiguous — NOT evidence
  of a Flutter `Hero` shared-element flight. Sheet/modal: "Medicine Sheet" + Quick Add menu [O
  as surfaces; presentation animation ND]. List motion: timeline/filter change [O as state;
  animation ND].
- **Layout settling:** ND. [S] Orbit is a fixed-geometry radial layout (avatars on a circle,
  centre summary) so member state changes don't reflow the page; adherence % in a fixed card.
- **Components [O]:** Radial avatar orbit, summary stat chips, quick-action grid, timeline rows
  w/ status colour (Missed), vitals quad, schedule rows, assignee picker rows w/ distance,
  progress ring/bar (99%), quick-add action list.
- **Flutter technique [S]:** `CustomPainter` or `Stack`+trig positioning for orbit;
  `showModalBottomSheet` for medicine/quick-add; `AnimatedSwitcher` for button label morphs;
  filter chips driving list rebuild. Highest feature-density reel in chunk [S].

### #42 Trailglow — running app (4,132)
- **Domain [O]:** Running / GPS fitness, dark neon-blue.
- **Screens/flow [O]:** Pre-run (Riverside Loop, weather, distance/time/pace, FREE RUN/DISTANCE/
  TIME modes, START RUN) → switch route to Midtown Sprints (also Harlem Hills named) → Live Run
  (current pace ~4:50/km, distance, duration, heart rate updating) → Run Summary (3.01 km,
  14:34, avg pace, max HR 170, calories, elevation, cadence, pace-per-km, splits, HR zones,
  Share/Done) → Lifetime Heatmap tab (WEEK/MONTH/YEAR/ALL toggle; total distance/runs/time/
  elevation; monthly volume). Filenames on-screen: pre_run_screen, live_run_controller,
  trail_painter, run_summary_screen, lifetime_heatmap_screen [O].
- **Choreography:** Triggers = route switch, START RUN, run end, period toggle [O]. Live metrics
  update continuously [O] — the only truly continuous motion described besides #54/#59.
  Entry/stagger/settle/exit ND. Hero ND. Sheet/modal none described. Card/list: splits + zones
  listed [O], motion ND. Period toggle replaces totals [O]; crossfade vs count ND.
- **Layout settling:** ND. [S] Live screen must reserve fixed-width metric slots or tabular
  figures to avoid jitter as digits change — design requirement, not observed.
- **Components [O]:** Route card, mode segmented control, big START CTA, live metric grid,
  summary stat grid, splits list, HR-zone bars, heatmap grid, period segmented control.
- **Flutter technique [S]:** `CustomPainter` (trail_painter [O filename] strongly implies route/
  heatmap painting), timer/stream-driven `setState`/notifier for live metrics, segmented control
  state. Dark theme + neon accent as identity.

### #43 MediWise — health onboarding (4,080)
- **Domain [O]:** Healthcare booking onboarding only (no app interior shown).
- **Screens/flow [O]:** 3 onboarding pages cycled repeatedly by cursor clicks: (1) "Your Health,
  Perfectly Planned" — Dr. Arjun Mehta card + appointment cards Cardiology/Blood Test/Eye Exam/
  Vaccination; (2) "Consult Doctors Anywhere" — doctor illustrations over world map, "1.2k+
  online now"; (3) "Stay Updated with Top Clinics" — clinic list w/ prices. Each has Get Started.
  Filenames: appointments_illustration, onboarding_screen, doctors_map_illustration,
  top_clinics_illustration [O].
- **Choreography:** Trigger = click advancing page, looped repeatedly [O]. Page transition style
  ND (slide/fade/parallax unknown). Entry order of the floating appointment cards ND — they are
  the visual hook [S]. Settle/spring/exit/Hero/sheet ND/none. List: clinic rows static [O].
- **Layout settling:** ND. [S] Illustration occupies top ~half, headline/body/CTA anchored bottom
  across all 3 pages so text block doesn't jump between pages.
- **Components [O]:** Floating appointment cards, doctor avatar card, world-map illustration,
  clinic rows w/ price, Get Started CTA (repeated per page).
- **Flutter technique [S]:** `PageView` + page indicator (indicator itself ND); per-page custom
  illustration widgets (filenames [O] suggest hand-built widget illustrations, possibly
  `CustomPainter`/stacked cards rather than image assets — [S]).

### #44 DORM/DORMI — bedtime stories + collectibles hybrid (3,985)
- **Domain [O]:** Ambiguous mashup: bedtime-story splash ("LET MAGICAL STORIES CARRY YOU AWAY",
  child sleeping on cloud) then collectible-card onboarding ("Find your next obsession",
  "Collect what you love", "Make your collection uniquely yours", "Show off your taste. Own your
  vibe" — mystery box/cards/camera/sneakers) then Activity feed. Files: intro_screen,
  cards_screen, activity_screen, caterpillar.dart [O].
- **Choreography:** "Colorful logo animation" at launch [O that it exists; form ND].
  "Caterpillar timing" and "splash animation" / "new curl. Two spins" appear only as fake
  notification copy [O text] — not observed motion; do not cite as choreography. Tap-through
  onboarding [O]; transition ND. Entry/stagger/settle/exit/Hero/sheet ND. Activity list w/
  All/Mentions/Comments/Likes filter tabs [O]; filter motion ND.
- **Layout settling:** ND.
- **Components [O]:** Logo splash, illustrated onboarding cards, activity rows (mention/like/
  comment/resolved/shared), filter tab row.
- **Flutter technique [S]:** Splash `AnimationController` sequence; onboarding `PageView`;
  activity `ListView` + chip filter. Note [S]: narrative incoherence (stories→collectibles→
  social activity) suggests template reuse across concepts — weakest product story in chunk.

### #45 Stride — physio / step recovery (3,976)
- **Domain [O]:** Rehabilitation + activity tracking, light-blue medical.
- **Screens/flow [O]:** Splash: blue line-drawn human silhouette "animates into a full body
  outline", then wordmark + "RECOVER MOVE THRIVE" → Home ("Good Morning, Zee Palm", 3D anatomical
  figure, "Shoulder Pain Improving", weekly calendar 05–11 Jan) → tapping dates updates circular
  progress meter (steps ~5,000–19,538, distance, kcal, % of 8,000 goal) → bottom tabs
  Home/Exercises/Progress/Profile.
- **Choreography:** Splash draw-on: line silhouette → complete outline → wordmark/tagline
  [O sequence — clearest entry-order description in chunk besides #47/#54]. Trigger = launch,
  then date taps [O]. Meter/values update per date [O]; whether ring sweeps/counts up or snaps
  ND. Settle/spring/exit/Hero/sheet ND. List/card motion ND.
- **Layout settling:** ND. [S] Ring + centre number is fixed-geometry; date strip fixed height,
  so value changes don't reflow.
- **Components [O]:** Line-art splash, anatomy figure w/ pain callout, week date strip,
  circular goal ring, stat row (km/kcal/Share), bottom nav.
- **Flutter technique [S]:** `CustomPainter` path-draw (stroke fraction) for silhouette —
  strongly implied by "line-drawn… animates into outline" [O description, S mechanism];
  ring via `CustomPainter` arc or `CircularProgressIndicator` variant; date state → metric state.

### #46 Pizza delivery (3,844)
- **Domain [O]:** Food delivery / commerce checkout.
- **Screens/flow [O]:** Home (location California, search, filter chips All/Pepperoni/Sicilian,
  featured card Pepperoni $35, 20% OFF) → tap Sicilian chip → featured card becomes Sicilian
  Square Pie $40 → Details (large image, kcal/protein/fats/carbs, description, Buy Now) →
  Order (items x2/x1, address, subtotal/tax/total, Process Transaction) → modal "Order placed —
  Your pizza is in the oven. Tap to close."
- **Choreography:** Triggers = chip tap, card tap, Buy Now, Process Transaction [O]. Chip tap
  replaces featured card content in place [O]; animation (flip/slide/fade) ND. Modal appears
  after transaction [O]; entry style ND. Entry/stagger/settle/Hero ND (pizza image home→detail
  = Hero candidate [S] only). List: order items static [O].
- **Layout settling:** ND. [S] Featured card fixed size across filter states prevents home reflow.
- **Components [O]:** Location header, search, filter chips, featured product card w/ discount
  badge, nutrition quad, cart rows w/ qty, price summary, confirmation modal.
- **Flutter technique [S]:** Chip state + `AnimatedSwitcher` on featured card; `showDialog`/
  bottom sheet for confirmation; route push to detail/order. Complete commerce funnel in one
  reel: browse→filter→detail→cart→pay→confirm [O sequence].

### #47 Reward unlock — gift box (3,807)
- **Domain [O]:** Gamification moment (fitness XP), single-screen micro-interaction.
- **Screens/flow [O]:** One screen, looped several times: beige gift box "TAP TO OPEN" → cursor
  clicks → box "animates open with sparkles" → reveals golden stopwatch → text appears
  "BONUS UNLOCKED / 2x XP Boost — Double XP on your next run for the first 20 minutes" +
  Continue button.
- **Choreography:** Trigger = tap on box [O]. Entry order [O]: box → open+sparkles → prize →
  headline/body → CTA. From→to: closed box → open box + revealed object [O]. Settle/overshoot/
  spring ND (a bounce is plausible [S], not described). Exit ND; loop resets to closed box [O].
  Hero/sheet/list: none. This is the chunk's purest single-interaction reel [S].
- **Layout settling:** ND. [S] Text/CTA space likely reserved or faded in below prize so reveal
  doesn't push layout — unknown.
- **Components [O]:** Gift box illustration, sparkle particles, prize icon, headline, body, CTA.
- **Flutter technique [S]:** One `AnimationController` with interval-curved sub-animations
  (lid, prize scale/translate, sparkles, text fade) or Rive/Lottie asset — indistinguishable
  from digest; do not claim either. Particle sparkles imply painter/particle widget [S].

### #48 Notion redesign (3,711)
- **Domain [O]:** Productivity / workspace (brand redesign concept).
- **Screens/flow [O]:** Home ("Build better with Notion", architectural hero, My Workspace
  Projects/Personal/Archive, Recently Viewed) → tap + New Page → toast "New page created in
  Personal" → open Project Roadmap → tabs Overview/Tasks/Notes/Files/Calendar → check off tasks
  until 3/5 → 5/5 → back home.
- **Choreography:** Triggers = taps, checkbox toggles [O]. Toast appears [O]; entry/exit ND.
  Progress fraction updates with each check [O]; bar animation ND. Tab switching [O]; transition
  ND. Entry/stagger/settle/Hero/sheet ND. List: task rows toggle state in place [O].
- **Layout settling:** ND. [S] Task rows fixed height; checking doesn't reorder/remove rows,
  so list never jumps — consistent with 5/5 screenshot listing all tasks [O].
- **Components [O]:** Hero image header, workspace rows, recently-viewed rows, toast/snackbar,
  tab bar, goals card, checkbox task list, progress fraction.
- **Flutter technique [S]:** `SnackBar`/custom toast overlay; `TabBar`/`IndexedStack`;
  checkbox state list. Only reel built on an existing famous brand's IA [O].

### #49 MoveQuest — fitness quest (3,703)
- **Domain [O]:** Gamified fitness, cartoon illustration.
- **Screens/flow [O]:** Splash (logo, "Real Movement. Bigger Goals.", Tap to Begin) → Onboarding
  "Choose Your Path" (Run/Walk/Yoga/Gym/Cycling selectable, Skip, Next) → Home ("Hey, Ayesha!",
  Level 3, calories/steps/distance, Today's Quest card Riverside Park Loop) → Route detail
  (rating, Epic badge, description, distance/time/kcal, Route Highlights chips, Start Quest).
  Bottom nav Home/Quests/Progress/Shop/Profile (5 tabs).
- **Choreography:** Triggers = Tap to Begin, activity selection, Next, quest card [O]. Selection
  state change [O implied by "can be selected"]; visual feedback ND. Entry/stagger/settle/exit/
  Hero/sheet ND. Card→detail push [O sequence, style ND].
- **Layout settling:** ND.
- **Components [O]:** Illustrated splash, selectable activity tiles, level/XP indicator, stat
  trio, quest card, highlight chips, 5-tab nav.
- **Flutter technique [S]:** Multi-select chip/tile state; `PageView` or route pushes for
  onboarding; standard detail push. Gamification vocabulary (Level, Quest, Epic) mirrors #47/#57.

### #50 FITZI — workout app (3,528)
- **Domain [O]:** Fitness, mascot-led (cartoon fox/dog).
- **Screens/flow [O]:** Onboarding ("Let's make fitness fun!", Get Started / Sign in) → Home
  ("Good morning, John Doe", Today's Goal Stay Active 0/1,000 kcal, quick icons
  Workouts/Nutrition/Progress/More, Recommended Full Body Blast, Healthy Eating Guide) →
  Workout detail (20 min, 250 kcal, no equipment, Warm Up/Circuit 1/Circuit 2/Cool Down list,
  Start Workout) → active screen "Warm Up, Step 1 of 4, 03:00" with 3-2-1-GO countdown →
  back → Progress tab (calories, steps, active time, weekly bar chart, recent workouts).
- **Choreography:** Triggers = Get Started, card tap, Start Workout, back, tab [O]. Countdown
  3→2→1→GO is a timed sequence [O]; per-number scale/fade ND. Entry/stagger/settle/exit/Hero/
  sheet ND. Chart: weekly bars present [O]; grow-in animation ND.
- **Layout settling:** ND. [S] Countdown number centred fixed slot; timer tabular.
- **Components [O]:** Mascot onboarding, goal card, quick-access icon grid, recommendation
  cards, phase list, countdown display, metric trio, bar chart, recent-workout rows.
- **Flutter technique [S]:** Timer-driven countdown state; chart via `CustomPainter` or chart
  package (unknown); tab shell. Note on-screen numbers differ between narrative and OCR
  (679 vs 677 kcal; 12,094 vs 5,900 steps) [O discrepancy] — values animate/change between
  captures or digest error; either way don't cite exact values as stable.

### #51 SHEIN redesign — fashion commerce (3,454)
- **Domain [O]:** Fashion e-commerce (brand clone/redesign).
- **Screens/flow [O]:** Home ("New Season Drops", category row Women/Men/Bags/Dresses/Beauty/
  Home/Kids, Flash Sale up to 70% OFF w/ countdown 54:34:56, Trending For You grid) → product
  detail (crop top $18.99, 4.7 rating, colour Black/Sand, size XS–XL select M, Add to Cart,
  trust row) → add to cart → back home → Profile tab (Sophia Carter, orders/wallet/wishlist
  stats, order-status row, menu list).
- **Choreography:** Triggers = product tap, colour/size selection, Add to Cart, tab [O].
  Colour/size selection state changes [O]; whether product image swaps on colour ND.
  Add-to-cart feedback (badge fly/toast) ND — notable omission vs #41/#46 feedback beats [S].
  Countdown timer present [O]; ticking ND. Entry/stagger/settle/Hero/sheet ND. Grid motion ND.
- **Layout settling:** ND. [S] Dense commerce grid; price/rating rows fixed to avoid card jitter.
- **Components [O]:** Category icon row, sale banner + countdown, product grid cards, image
  pager indicator (1/6), colour swatches, size chips, trust badges, profile stat trio, menu rows.
- **Flutter technique [S]:** `GridView`, `PageView` image gallery (1/6 indicator [O]), chip
  selection state, tab shell. Highest comments in chunk (48) [O] despite mid plays.

### #52 Emma — dark workout + meals (3,399)
- **Domain [O]:** Fitness + nutrition, dark theme.
- **Screens/flow [O]:** Home ("Hello Emma", 2 Weeks of Energy challenge 85%, Quick Start
  Warm Up/Cardio/Strength/Stretching, Recent Activity Walking/Workout/Cycling) → exercise
  detail (Concentration Curl video, seated dumbbell instructions, target muscle, My Progress
  graph 47.7 kg peak Thu) → Meals tab (Daily Nutrition kcal/protein/carbs, Cooking Community
  feed w/ follow buttons, likes).
- **Choreography:** Triggers = workout tap, tab [O]. Exercise "video" present [O]; autoplay/
  loop ND. Progress graph present [O]; draw-in ND. Entry/stagger/settle/exit/Hero/sheet ND.
  Feed list scroll ND.
- **Layout settling:** ND.
- **Components [O]:** Challenge card w/ % , quick-start tiles, activity rows, video header,
  instruction text, progress graph, nutrition trio, community post cards.
- **Flutter technique [S]:** Video player widget or animated asset (unknown); chart painter/
  package; tab shell. Two unrelated surfaces (exercise detail, social meals feed) in one reel
  [O] — breadth-over-depth demo [S].

### #53 Icon Packs — developer asset store (3,048)
- **Domain [O]:** Dev-tool / design-asset product (not a consumer app): 6 icon styles × 48
  vector SVGs, $6/pack. Only B2B/dev reel in chunk.
- **Screens/flow [O]:** Gallery: style chips Hairline/Clay/Brutalist/Glass/Neon/Gold; tapping
  each "reskins in one tap" the same 12-icon grid + pack header (name, tagline, 48 SVGs/24×24/
  6 categories, price, Get CTA): Swiss Hairline → Sculpted 3D Clay → Neo-Brutalist Pop → Liquid
  Glass → Cyberpunk Neon → Champagne Gold → tap heart icon → detail (heart.svg, tabs
  SVG/Flutter/Figma, code snippet `SvgPicture.asset('icons/gold/heart.svg', width: 24)`,
  Copy Flutter code) → "Copied to clipboard" confirmation.
- **Choreography:** Trigger = chip taps, icon tap, tab, copy [O]. Whole-grid + header reskin per
  chip [O] — the motion claim is instant theme replacement; crossfade/morph between styles ND.
  Copy feedback text [O]. Entry/stagger/settle/Hero/sheet ND. Grid items keep positions across
  styles [O implied by same grid] — layout-stable reskin is the point [S].
- **Layout settling:** [O/S] Same grid geometry across 6 skins = zero reflow by design; the one
  reel where layout stability is itself the demonstrated feature.
- **Components [O]:** Style filter chips, pack header card, icon grid tiles, price/CTA, code
  block w/ tabs, copy button + confirmation.
- **Flutter technique [S]:** Theme/state-driven asset swap (`SvgPicture.asset` per style folder,
  snippet [O]); `AnimatedSwitcher` per tile possible but ND. Caption is a product pitch, not
  "this UI is…" formula [O].

### #54 GlowLens — AI skin scan (3,045)
- **Domain [O]:** Beauty-tech / AI face analysis.
- **Screens/flow [O]:** Splash (logo, "Your skin, decoded.", privacy line) → Home ("Hello,
  Wilson", Skin Health Score 78 Good, Detected Areas w/ severity+scores, Today's Routine 1/3,
  Start Face Scan) → Face Scan (woman's face, mesh of tracking points, "Hold still, mapping 65
  facial points…", Scanning 13%→38%→63%→88%→100%, "3 areas detected", View Analysis) →
  Analytic (score animates 56→73→78, Poor→Good, detected areas list). Tabs
  Home/Analyze/Products/Profile.
- **Choreography:** Triggers = Start Face Scan, View Analysis [O]. Scanning % progresses in
  steps [O]; mesh/scanline motion ND beyond "mesh of tracking points" + "scanning animation"
  [O]. Score count-up 56→73→78 explicitly "animates" [O] — clearest numeric tween in chunk.
  Entry/stagger/settle/spring/exit/Hero/sheet ND.
- **Layout settling:** ND. [S] Score in fixed slot while counting; severity rows pre-listed on
  home so analytic screen layout is familiar/stable.
- **Components [O]:** Score display, severity rows (Moderate/Mild), routine checklist, face
  mesh overlay, progress %, result CTA.
- **Flutter technique [S]:** `CustomPainter` mesh/points overlay; `TweenAnimationBuilder<int>`
  or controller-driven count-up; timer-driven scan progress. Simulated AI (canned %) [S].

### #55 Helora — health trends (3,032)
- **Domain [O]:** Health metrics dashboard (Apple Watch companion style).
- **Screens/flow [O]:** Today tab (resting HR 52→62 bpm, HRV 37→48 ms, Sleep, Steps
  5,243→6,840/8,000, Breathing — values change between captures; meds summary) → Trends tab
  (7D/30D/90D segmented, resting-HR chart w/ range band + annotations, sleep stages, HRV) →
  Meds tab (08:00 taken, 20:00 due, privacy "Show names" toggle explanation) → Profile tab
  (Apple Watch sync, privacy toggle).
- **Choreography:** Triggers = tab taps, period segmented tap [O]. Metric values differ across
  frames [O] — count-up vs cut ND. Chart present [O]; draw-in/scrub ND. Entry/stagger/settle/
  exit/Hero/sheet ND. Toggle state [O]; animation ND.
- **Layout settling:** ND. [S] Metric cards fixed grid; value changes in-slot.
- **Components [O]:** Metric cards w/ delta captions ("+4 vs 30-day avg"), weekday strip,
  range-banded line chart, sleep-stage breakdown, med schedule rows, privacy toggle.
- **Flutter technique [S]:** Chart painter/package with range band; segmented period state;
  tab shell. Most "quiet/clinical" visual register in chunk [S]; identical caption to #58
  ("Health Trends UI… UNREAL") [O] — caption reuse across different apps.

### #56 safe space — mental-health onboarding (2,966)
- **Domain [O]:** Mental wellness onboarding only.
- **Screens/flow [O]:** 3 onboarding pages: (1) "Take a breath. You're in a safe space" +
  Continue/Skip; (2) "Notice the patterns in your feelings" — Calm/Heavy/Hopeful chips, week
  strip, "Soft trend"; (3) "You never have to carry it alone" — feature rows Guided reflections/
  Night check-ins/Soft community w/ badges, Get Started, privacy line.
- **Choreography:** Trigger = Continue taps [O]. Page transition ND. Entry/stagger/settle/exit/
  Hero/sheet ND. Chips/trend are illustrative, not interacted with per digest [O-absence].
  Calm pacing is asserted by tone/music, not described motion [S].
- **Layout settling:** ND. [S] Same headline/body/CTA scaffold as #43 across pages.
- **Components [O]:** Headline+body, mood chips, week strip, soft-trend graphic, feature rows
  w/ badges, Continue/Get Started, Skip.
- **Flutter technique [S]:** `PageView` onboarding; trend line painter. Pair with #43: onboarding-
  only reels are a recurring format (2/20 here, + #44/#57 onboarding-led).

### #57 Ascend — level-up / streak onboarding (2,848)
- **Domain [O]:** Gamified habit/fitness onboarding.
- **Screens/flow [O]:** Level-up screen (LVL 10 → LVL 24 after Sunday Run +150 XP, "Tiny wins,
  big momentum", Continue) → 100 DAYS streak badge ("Day one of your best streak", Continue) →
  "Rise with your crew" leaderboard (Maya/You/Leo podium 2/1/3, Continue with Apple/Google) →
  tap Google → "Signed in with Google". Back-and-forth navigation demonstrated [O].
- **Choreography:** "Level-up animation from LVL 10 to LVL 24" [O that it animates; form ND —
  count-up, bar fill, badge pop all unknown]. Badge screen static per digest [O]. Podium ranks
  [O]; rise-in animation ND. Sign-in feedback text [O]. Entry/stagger/settle/spring/exit/Hero/
  sheet ND.
- **Layout settling:** ND. [S] Podium fixed heights encode rank spatially.
- **Components [O]:** XP card, level display, streak badge, podium avatars, social auth buttons.
- **Flutter technique [S]:** Controller-driven level/XP tween; auth buttons as UI only.
  Celebration screens (#47 gift, #57 level/streak) are standalone shareable moments [S].

### #58 innur — steps leaderboard (2,836)
- **Domain [O]:** Step tracking + social ranking.
- **Screens/flow [O]:** Splash (walking-person logo) → Home Today (6,616 → 8,412 steps,
  6.24 km, 412 kcal, 84% of goal) → Today's rank podium (top 3) + leaderboard list (Leo
  Marchetti 7,980 … Idris Bello 4,888) → toggle Global / My team filters.
- **Choreography:** Triggers = filter taps [O]. Step total changes between captures [O];
  count-up vs cut ND. Podium/list entry ND; filter list replacement animation ND.
  Settle/exit/Hero/sheet ND.
- **Layout settling:** ND. [S] Podium fixed; list rows fixed height across filter states.
- **Components [O]:** Logo splash, big step count + goal %, podium, ranked rows, segmented
  filter, + button.
- **Flutter technique [S]:** Count-up tween candidate; segmented state + list rebuild.
  Same caption as #55 [O] despite different app — see patterns.

### #59 Mood Tracker UI Kit — ADHD mood check-in (2,817)
- **Domain [O]:** Mental-health / ADHD mood logging; sold UI kit, feature-tour format
  (numbered overlays 01/10 … 09/10).
- **Screens/flow [O]:** Single core screen toured by feature: "How are you feeling right now?"
  large morphing emoji face + 5-point scale Overwhelmed (red) / Drained (orange) / Okay
  (yellow) / Focused (lime) / Energized (green); word + description swap; optional note
  ("Three deadlines, skipped lunch", Save note → "Note saved"); one-tap log → "Logged -
  focused."; mood legend screen listing all five. Title/CTA cards bookend.
- **Choreography:** Richest motion vocabulary in chunk, all [O as named features]: morphing face
  (expression changes with selection), spring picker, scrubbing the scale, swipeable word,
  fluid colour transitions (background colour follows mood), expressive eyes, mood legend.
  Triggers = scrub/swipe/tap selection, save, log [O]. From→to: face expression + bg colour +
  word/description all interpolate between the five states [O]. "Spring" is the label [O];
  stiffness/damping/overshoot values ND — do not invent. Entry/stagger/exit/Hero ND.
  Sheet: note entry surface [O]; presentation ND.
- **Layout settling:** [S] Face/word/description occupy fixed slots while morphing — layout
  stability is what makes continuous scrubbing readable; not explicitly described.
- **Components [O]:** Morphing face, 5-state scale picker, mood word + description, legend rows,
  note field, Submit/log CTA, feature-number overlays.
- **Flutter technique [S]:** `CustomPainter` face with lerped parameters (mouth/eye curves)
  driven by a continuous value; `Color.lerp` background; gesture scrub (`GestureDetector` pan)
  + spring simulation (`SpringSimulation`/physics) for picker settle — mechanism inferred from
  feature names, parameters unknown. Only reel where interaction is continuous/gestural rather
  than tap-to-next-screen [S].

---

## Cross-reel patterns (counts, n=20)

**Format / packaging**
- Split-screen proof (iPhone simulator left + Dart/VS Code right): **20/20** [O].
- "Comment CODE for code" CTA in caption: **20/20** [O] (#53: "for the pack").
- Caption formula "This X UI is SO CLEAN / TOO SMOOTH / NEXT LEVEL…": **17/20** [O];
  exceptions #53 (product pitch), #54/#59 variant phrasing. Duplicate caption reused for two
  different apps (#55 = #58 verbatim) [O].
- Bookend title cards naming a sellable UI kit: **2/20** (#41, #59) — also the two most
  feature-dense, motion-named reels [S]. #53 is a priced product without title cards.
- Music bed, no narration: stated in most narratives [O]; voiceover **0/20**.

**Domain**
- Health / fitness / wellness (incl. caregiving, skin, mood, habits, steps): **14/20**
  (#41,42,43,45,47,49,50,52,54,55,56,57,58,59) [O classification].
- Food: **2/20** (#40 recipes, #46 pizza). Commerce-led: **2/20** (#46, #51 SHEIN).
  Productivity: **1/20** (#48 Notion). Dev asset: **1/20** (#53). Hybrid/unclear: **1/20** (#44).
- Named-brand redesign/clone: **2/20** (#48 Notion, #51 SHEIN); invented brand names otherwise
  (PocketChef, CareCircle, Trailglow, MediWise, DORM, Stride, MoveQuest, FITZI, GlowLens,
  Helora, safe space, Ascend, innur) [O].

**Flow structure**
- Splash and/or onboarding as entry: **11/20** (#40,41,43,44,45,49,50,54,56,57,58) [O].
- Onboarding-only (no app interior): **2/20** (#43, #56); onboarding-led celebration: #57.
- Home/dashboard hub after entry: **13/20** [O].
- Push to detail screen: **10/20** (#40,41,42-summary,46,49,50,51,52,53,54) [O].
- Bottom tab bar / tab shell: **10/20** (#40,42,45,48,49,50,51,52,54,55; #41 quick actions
  are a grid, not counted) [O].
- Full funnel to a completion state (order placed, dose logged, logged, signed in, copied,
  run summary): **8/20** (#41,42,46,48-5/5,53,57,59 + #47 unlock) [O]. The demo almost always
  ends on a success/feedback beat, not mid-task [S].

**Interaction & motion (as described — absence = ND, not absence in video)**
- Tap-driven discrete state change as primary interaction: **19/20** (all but #59's scrub) [O].
- Continuous/gestural interaction (scrub, swipe): **1/20** (#59) [O].
- In-place state morph with feedback text (Nudge sent, Dose logged, Order placed, toast,
  Copied, Signed in, Logged): **8/20** (#41,46,47,48,53,57,59 + #51 add-to-cart action w/o
  described feedback) [O].
- Chip/segmented/filter replacing content in place: **9/20** (#42 route+period, #44 activity,
  #46 pizza, #48 tabs, #51 size/colour, #53 style, #55 period, #58 Global/team, #59 scale) [O].
- Numeric change/count-up/updating metrics: **9/20** (#42 live, #45 per-date, #48 3/5→5/5,
  #50 countdown, #51 sale timer, #54 scan% + score, #55 metric deltas, #57 LVL, #58 steps) [O];
  explicitly called an animation only in #54 (score) and #57 (level) [O].
- Sheet/modal/toast surface: **4/20** explicit (#41 medicine sheet + quick add, #46 modal,
  #48 toast; #59 note surface = 5th) [O].
- Celebration/reward moment (sparkles, badge, level-up, unlock): **3/20** (#47, #57, + #49
  quest framing) [O].
- Looped/repeated demo of same sequence: **3/20** explicit (#43 cycles, #47 repeats,
  #57 back-and-forth) [O].
- Hero/shared-element transition explicitly described: **0/20**. Spring/overshoot named:
  **1/20** (#59 "spring picker" label only). Stagger/entry-order described: **3/20** partial
  (#45 splash draw-on, #47 reveal order, #54 scan→score). Easing/duration values: **0/20**.
  → Any skill/guide built from this chunk must source timing/spring parameters elsewhere;
  this digest cannot support them [S].

**Components / layout vocabulary**
- Greeting header ("Good morning, <name>"): **6/20** (#40,41,45,50,52,54) [O].
- Stat trio/quad row (kcal/protein/steps/HR…): **11/20** [O]. Progress ring/bar/%:
  **8/20** (#41,45,48,50,52,54,55,58) [O]. Search field: **3/20** (#40,46 + #51 implied grid).
  Mascot/illustrated character: **5/20** (#40,43,44,50 + #49 runner) [O].
- Fixed-slot layout under changing values (ring centre, featured card, icon grid, task rows,
  podium): recurring [S] — values/content swap inside stable geometry rather than reflowing;
  explicit only in #53 (same grid, 6 skins) [O].

**Implied Flutter technique [S throughout]**
- `CustomPainter` candidates: orbit #41, trail/heatmap #42 (trail_painter filename [O]),
  onboarding illustrations #43 (filenames [O]), silhouette draw-on #45, face mesh #54,
  charts #50/#52/#55, trend #56, morphing face #59 → **≥8/20** need custom painting or
  equivalent; the rest are standard widget composition.
- `AnimatedSwitcher`/in-place state morph: #41,46,53,59. `PageView` onboarding: #43,44,56
  (+ step flow #40). Bottom sheet/dialog/snackbar: #41,46,48. Timer/stream state: #42,50,51,54.
  Gesture+physics: #59 only.
- Filenames shown on-screen in **4/20** (#42,43,44 + code snippets #53) — code visibility is
  part of the proof format, not incidental [S].

**Performance note [O numbers, S reading]**
- Plays range narrow (4,238–2,817); top of chunk is recipe/family-care/running, bottom is
  mood-kit/steps/level-up. Comments peak on SHEIN (48) and pizza (28) — commerce/brand
  familiarity out-converts health dashboards for comments in this chunk [S]. Likes peak #40
  recipe (96). No causal claim supportable from digest alone.
