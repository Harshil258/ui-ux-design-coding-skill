> Detail file for `flutter-animation-settling-reels-60-79.md` — full per-reel evidence, reels #60–#69 by plays descending (2,661→2,175 plays). [O] observed/stated, [S] synthesis/reconstruction, ND not described; no duration/easing/spring is observed unless marked [O]. Open when a specific reel's screens, components, layout settling, or not-evidenced fields are needed; the main file holds the chunk system, cross-reel counts, and bottom line.

# @zeepalm.labs — Reels #60–#69 (per-reel evidence)

## #60 — HealthQuest gamified fitness (2,661 plays)
- **App/domain:** Gamified health onboarding → dashboard [O].
- **Screens/flow:** Cosmic hero (“LEVEL UP YOUR HEALTH,” avatar on floating rock, 4 pillars Physical/Mental/Energy/Hydration) → tap START JOURNEY, LVL 01→02 → CREATE YOUR HERO form (name/email/password/terms) → CHOOSE YOUR MAIN QUEST (Move More/Hydrate/Calm Mind/Sleep Well; Hydrate + WARRIOR difficulty selected) → dashboard “GOOD MORNING, ARIA,” Level 12, score 87, 7-day streak, Today's Quests with progress [O].
- **Animation choreography:**
  - Trigger: CTA taps and quest/difficulty selection [O].
  - Entry order/stagger: pillars “appear” [O]; order/stagger not evidenced.
  - From→to: level state 01→02; form → quest choice → dashboard [O]. Spatial direction not evidenced.
  - Settle/overshoot/spring: not evidenced.
  - Exit: not evidenced.
  - Hero/shared element: avatar is a persistent motif across hero/dashboard conceptually [O as content]; shared-element transition not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: quest cards and progress bars present [O]; motion not evidenced.
- **Layout settling:** Full-bleed illustrated hero settles into form, then selectable quest cards, then dense dashboard cards [O]. [S] Keep CTA anchored while content swaps so the “journey” reads as one continuous surface.
- **Components:** Avatar scene, XP pillar chips, level/XP bar, text fields, quest option cards, difficulty segmented control, score/streak cards, quest progress rows [O].
- **Flutter technique implied [S]:** `PageView`/stepper state machine; `AnimatedSwitcher` for step content; selectable cards with `AnimatedContainer` border/fill; XP/progress via `TweenAnimationBuilder` or `AnimatedFractionallySizedBox`; avatar as layered image/illustration. No spring/duration claim.

## #61 — CareCircle family health (2,627)
- **App/domain:** Family caregiving / medication adherence [O].
- **Screens/flow:** Welcome → dashboard “Good morning, Sara” with 5-member family circle → Grandpa Joe profile (78, vitals, shared timeline, missed Metformin, Nudge) → Meds tab (11/12, 92%) → Metformin detail (3 schedule slots, assignees Mom/Dad) → mark taken → 100% → home updates to 5/5 well, 12/12 meds [O].
- **Animation choreography:**
  - Trigger: member tap, tab tap, medication tap, mark-taken tap [O].
  - Entry/stagger: not evidenced.
  - From→to: circle member → profile; med list → med detail; status missed/upcoming → taken; aggregate 92%→100% [O].
  - Settle/overshoot/spring: not evidenced, despite caption “SMOOTH” [O as claim only].
  - Exit: return to home evidenced as navigation [O]; exit motion not evidenced.
  - Hero/shared: member avatar → profile and med row → detail are natural shared-element candidates [S]; not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: timeline and medication list present [O]; insertion/reorder motion not evidenced.
- **Layout settling:** Bottom navigation (Home/Timeline/Meds/Profile) persists while hub content changes [O]. [S] The key settle is data settling: one local action visibly reconciles detail, tab aggregate, and home summary.
- **Components:** Family avatar cluster, status summary, quick actions, vitals grid, timeline rows, adherence ring/percent, medication rows, schedule slots, assignee chips [O].
- **Flutter technique implied [S]:** `NavigationBar` + nested routes; shared state (e.g. Riverpod/Bloc) so mark-taken propagates; `AnimatedSwitcher` for status icon/text; progress ring tween [S]. Do not infer Hero from tap navigation alone.

## #62 — Uber Eats redesign, multi-framework (2,557)
- **App/domain:** Food delivery clone; framework-availability promo intro [O].
- **Screens/flow:** Zee Palm Labs intro (SwiftUI/Jetpack Compose/React Native) → home (“Tonight, I'll eat something amazing,” search, categories, restaurant cards) → Pizza category → Katsu Sando restaurant/menu → add items, cart totals $29.48/$46.96 shown → checkout → tracking “On the way! Arrives in 24/25 min,” courier Alex, map animation [O].
- **Animation choreography:**
  - Trigger: category tap, restaurant tap, add-to-cart, checkout progression [O].
  - Entry/stagger: not evidenced.
  - From→to: browse → restaurant → cart/checkout → live tracking; order status Confirmed→Preparing→On the way→Delivered [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: not evidenced.
  - Hero/shared: restaurant card → restaurant header is a candidate [S]; not evidenced.
  - Sheet/modal: “View cart” bar present [O]; sheet presentation not evidenced.
  - List/card motion: category row and menu list [O]; scroll/reorder motion not evidenced. Map/courier animation explicitly stated [O], path mechanics not described.
- **Layout settling:** Bottom nav on home; sticky view-cart bar above content on menu; tracking settles into status timeline + courier card [O].
- **Components:** Location header, search field, category chips, offer/restaurant cards, menu rows, sticky cart bar, checkout summary, map, status stepper, courier card [O].
- **Flutter technique implied [S]:** `CustomScrollView`/slivers for collapsing restaurant header; sticky bottom bar via `Scaffold.bottomNavigationBar` or positioned overlay; cart count/total `AnimatedSwitcher`; map polyline/marker interpolation [S]. Source shown is Flutter/Dart beside simulator, while caption sells other frameworks too [O] — do not treat motion as framework-specific proof.

## #63 — Ember steakhouse, scroll story (2,519)
- **App/domain:** Copenhagen wood-fire restaurant; cinematic scroll-led brand/booking story [O]. Code shown: React/GSAP (`App.jsx`, `FireStory.jsx`, `Flame.jsx`) [O], not Flutter.
- **Screens/flow:** Single scrolling narrative: hero → “Scroll to book” → Table 7 order card → steak-over-flame footage with grill temp rising to ~463° and internal temp 18.0→43.0°C in sampled text → copy beats (“Fat meets flame,” “One flip. Only one,” “Rested, sliced, salted”) → stats (14 hours, 45 days, 1 flip) [O].
- **Animation choreography:**
  - Trigger: scroll [O].
  - Entry order/stagger: copy/data beats succeed one another during scroll [O]; stagger not evidenced.
  - From→to: raw/low internal temp → cooked progression; grill temp climbs; narrative phases advance [O].
  - Settle/overshoot/spring: not evidenced; scroll-scrubbed progression is the evidenced model [O].
  - Exit: beats are replaced as scrolling continues [O]; exit style not evidenced.
  - Hero/shared: steak/fire imagery is the continuous visual anchor [O]; shared-element route transition not applicable/evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: order card and stat blocks [O]; card motion not evidenced.
- **Layout settling:** [S] Fixed/pinned visual field with changing telemetry and copy would explain the described continuity; pinning itself is not explicitly evidenced. Final settle is a stats grid [O].
- **Components:** Full-bleed video/image, temperature readouts, order ticket, editorial headlines, stat blocks [O].
- **Flutter equivalent [S]:** `CustomScrollView` + scroll-offset `ValueListenableBuilder`; pinned sliver header; interpolate opacity/transform/temp readouts from scroll fraction; video controller scrubbing is possible but frame-accurate scrubbing needs care. This is the chunk's clearest **scroll-as-timeline** example [O].

## #64 — Aira Health AI assistant (2,488)
- **App/domain:** AI health assistant onboarding → wellness dashboard → voice symptom intake [O].
- **Screens/flow:** Choose assistant avatar carousel → Get Started → Jenny Wilson dashboard (Wellness Score 87, heart/steps/sleep, weekly activity, medication reminder, symptoms/reports/consults) → scroll → tap Voice → Symptom Voice Assistant with animated listening orb and guidance copy [O].
- **Animation choreography:**
  - Trigger: avatar selection, Get Started, dashboard scroll, Voice tap [O].
  - Entry/stagger: not evidenced.
  - From→to: avatar choice → personalized dashboard → voice screen [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: not evidenced.
  - Hero/shared: selected avatar → dashboard identity is a candidate [S]; not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: dashboard cards/chart [O]; entrance motion not evidenced. Listening orb is animated [O]; waveform/pulse mechanics not described.
- **Layout settling:** Long dashboard scroll settles into metric cards + chart + reminders; voice screen reduces to orb + instructions [O].
- **Components:** Avatar carousel, score card, metric tiles, activity chart, reminder row, feature entries, voice orb [O].
- **Flutter technique implied [S]:** `PageView` carousel with scale/opacity based on page offset; sliver dashboard; orb via `CustomPainter`/shader or layered `AnimatedContainer` rings driven by an `AnimationController`. Orb technique is inference only [S].

## #65 — Journal random-question app (2,429)
- **App/domain:** Reflective journaling / mood prompt, dark amber theme [O].
- **Screens/flow:** Random question home with depth tabs Surface/Personal/Honest/Raw, “Shake your phone” prompt → Get a question → reflection (“Are you where you wanted to be?” then “What makes you feel alive?”), sample answer, feeling emoji, Add to Journal → Journal calendar + entries → profile sheet for Ava Moreau (5-day streak, 3 entries, 1,284 words) → return to question screen [O].
- **Animation choreography:**
  - Trigger: depth-tab taps, Get a question/shuffle, emoji select, Add to Journal, profile tap [O]. Shake is instructed [O]; actual shake triggering is not evidenced — taps are described.
  - Entry/stagger: not evidenced.
  - From→to: prompt A → prompt B; compose → saved calendar entry; home → profile sheet [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: return to initial screen [O]; motion not evidenced.
  - Hero/shared: question card → journal entry is a candidate [S]; not evidenced.
  - Sheet/modal: profile sheet explicitly [O]; presentation motion not described.
  - List/card motion: calendar + entry cards [O]; insertion motion not evidenced.
- **Layout settling:** Prompt card remains the focal object while answer/mood/CTA stack beneath; journal settles into week strip + dated entries [O].
- **Components:** Segmented depth tabs, prompt card, answer preview, emoji mood selector, calendar strip, entry cards, profile stats sheet [O].
- **Flutter technique implied [S]:** `AnimatedSwitcher` keyed by prompt id for shuffle; `showModalBottomSheet` for profile; calendar as custom row/grid; shake via accelerometer plugin if implemented [S].

## #66 — Meal planner / fitness progress (2,375)
- **App/domain:** Nutrition + workout planning and statistics, dark theme/yellow accents [O].
- **Screens/flow:** Meal schedule May 2025 (date row, calorie chart, Breakfast/Lunch meals) → Progress Daily (65% step goal, 1,024 Cal, 65.0/75 kg, workout filters/cards) → Calendar Nov 2026 (7 Nov sessions: Cardio burn, Tabata) → Statistic (steps/heart-rate/regularity tabs, 4,336 avg steps) [O].
- **Animation choreography:**
  - Trigger: tab and date clicks [O].
  - Entry/stagger: not evidenced, despite “TOO SMOOTH” caption claim [O as claim only].
  - From→to: schedule → progress → calendar → statistics; selected date/session changes [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: not evidenced.
  - Hero/shared: none evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: meal rows, workout cards, session rows [O]; motion not evidenced.
- **Layout settling:** Repeated pattern of header + date/tab selector + summary visual + list [O]. [S] Keeping selector position stable across tabs makes data swaps feel like one instrument panel.
- **Components:** Week date strip, calorie chart, meal rows, progress ring/percent, weight readout, filter chips, workout cards, month calendar, stat tabs/charts [O].
- **Flutter technique implied [S]:** `TabBar`/`IndexedStack` to preserve tab state; `AnimatedSwitcher` for date-bound lists; custom painter charts; calendar grid with selected-day `AnimatedContainer` [S].

## #67 — Aurum AI wealth network (2,368)
- **App/domain:** AI portfolio dashboard as interactive asset network; React/JSX code shown [O], not Flutter source.
- **Screens/flow:** Dark network graph centered on Bitcoin → tap nodes → portfolio/rebalance panels → Bitcoin detail (price, market value, shares, return, AI sentiment 38%) → New Trade sell flow (quantity 0.09, 25%/50%/Max, proceeds $8,983) → confirm → “Sold 0.09 BTC” → detail updates (sentiment 53%, holdings/value/return change) [O].
- **Animation choreography:**
  - Trigger: node taps, panel opening, trade initiation/confirmation [O].
  - Entry order/stagger: panels open [O]; order/stagger not evidenced.
  - From→to: graph overview → asset focus → trade form → confirmation → updated asset state [O].
  - Settle/overshoot/spring: not evidenced. Graph physics/force layout is **not** evidenced merely by a network visual.
  - Exit: panel dismissal not described.
  - Hero/shared: node → detail panel is a strong shared-element candidate [S]; not evidenced.
  - Sheet/modal: “panels”/overlays evidenced as UI regions [O] (`Overlays.jsx` filename [O]); sheet vs side-panel presentation not specified.
  - List/card motion: holdings/alert/analysis cards [O]; motion not evidenced.
- **Layout settling:** Graph remains the spatial home; detail/trade layers settle over or beside it, then post-trade values reconcile in place [O for state change; S for layering].
- **Components:** Node-link canvas, ask-agent field, cash/holdings chips, risk/rebalance cards, asset detail, sentiment gauge, buy/sell toggle, quantity presets, proceeds summary [O].
- **Flutter equivalent [S]:** `CustomPainter` + `GestureDetector` hit-testing for nodes/edges; camera transform via `InteractiveViewer` or manual matrix; overlay panels with `AnimatedPositioned`/`SlideTransition`; numeric value tweens [S]. Any springy node physics would be added synthesis, not observed.

## #68 — Compass Care onboarding, long form (2,354)
- **App/domain:** Family-care organizer onboarding [O].
- **Screens/flow:** Welcome Alex / value prop with Family-Medications-Documents → scan medication (Lisinopril auto-fill fields) → family invite (Sarah/Dad/Mom) → Crisis Mode emergency profile → calendar appointments/tasks → “Who are you organizing care for?” Partner/My child/Aging parents [O].
- **Animation choreography:**
  - Trigger: Continue taps through feature/setup steps [O].
  - Entry/stagger: not evidenced in this reel. (Named effects for the same product appear in #70; do not back-port them as observed here.)
  - From→to: feature explanation → next feature → personalization question [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: not evidenced.
  - Hero/shared: none evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: family rows, emergency categories, appointment cards [O]; motion not evidenced.
- **Layout settling:** Repeated onboarding template: illustrative card cluster above, headline/body, Continue CTA below [O]. [S] Template stability lets content, not chrome, carry progression.
- **Components:** Feature cards, scan frame + extracted fields, avatar rows, invite row, emergency checklist, calendar/task cards, choice cards [O].
- **Flutter technique implied [S]:** Step state machine with `PageView` or `AnimatedSwitcher`; progress indicator; reusable onboarding scaffold [S].

## #69 — Reforma movement & recovery (2,175)
- **App/domain:** Physiotherapy/mobility fitness [O].
- **Screens/flow:** Home Alex, Movement & recovery, Pain Low/Mobility Good/Stiffness Mid, Recovery 89, today's plan → Body Check-in 3D female avatar, tap shoulder/knee (neck/shoulder/knee selected in text), pain level High, save → home Recovery updates 89→72 → Shoulder mobility session, avatar preview performs Wall Slides/Shoulder Rolls/Band Pull Aparts [O].
- **Animation choreography:**
  - Trigger: body-region taps on avatar, pain-level select, save, session open/preview [O].
  - Entry/stagger: not evidenced.
  - From→to: unselected → selected body areas; score 89→72 after check-in; static session → playing avatar preview [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: return home evidenced [O]; motion not evidenced.
  - Hero/shared: avatar home/check-in/session continuity is thematic [O]; shared-element transition not evidenced.
  - Sheet/modal: “Check-in saved” confirmation [O]; presentation form not specified.
  - List/card motion: plan/exercise rows [O]; motion not evidenced.
- **Layout settling:** Bottom nav Home/Exercises/Progress/Profile [O]; check-in settles avatar center-stage with pain selector below [O].
- **Components:** Recovery score, status chips, plan rows, tappable 3D avatar, pain emoji/level selector, exercise list, preview player [O].
- **Flutter technique implied [S]:** Avatar likely image/3D/video asset with positioned tap targets or model-viewer equivalent [S]; selected-region highlight via overlay markers; score tween with `TweenAnimationBuilder` [S]. Do not claim real-time 3D rendering from the digest.
