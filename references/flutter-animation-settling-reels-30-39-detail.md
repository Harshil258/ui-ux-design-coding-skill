> Detail file for `flutter-animation-settling-reels-20-39.md` — per-reel evidence, reels #30–#39 by plays descending. [O] observed/stated, [S] synthesis, [O-absent] not described in the digest (not proof of absence in the reel); no duration/easing/spring is observed unless marked [O]. The chunk file holds the cross-reel system and counts.

# @zeepalm.labs — reels #30–#39: per-reel evidence

### #30 — "Streak RPG" fitness gamification (4,942 plays)
- **App/domain [O]:** Gamified fitness; illustrated fantasy landscape, castle, hooded character.
- **Screens/flow [O]:** Splash "STREAK RPG / Train. Level Up. Explore." + Get Started → onboarding "Your Fitness Adventure Awaits" (character push-ups, Lv.1 → Lv.5, Next/Skip) → home "Hey, Legend! Keep going!", Level 12, 720/1000 XP, 12-day streak, 18 workouts, 7h 24m, 2840 coins, Start Workout → workout "Today's Quest: Do 20 Push-ups" (timer 00:28–00:31, reps 8/20→9/20, sets 1/3, 48→50 kcal, Complete Set, +50 XP) → Quests tab (Drink 2L Water, Walk 8,000 Steps, Do 15 Min Workout with XP values). Tabs: Home, Quests, Friends, Profile.
- **Choreography:**
  - Trigger [O]: taps (Get Started/Next/Start Workout/Complete Set), live timer ticking, rep increment.
  - Entry/from→to [O]: splash → onboarding → home → active workout → quests. Character level illustration changes Lv.1→Lv.5 across onboarding [O]; transition style [O-absent].
  - Settle/spring [O-absent]. "+50 XP" reward feedback appears on set completion [O] — float/fade behaviour undescribed.
  - Hero/sheet [O-absent]. List motion [O]: quest rows with progress fractions (1/2, 2,440) and XP rewards.
- **Layout [O/S]:** Illustration-led splash/onboarding → profile header + XP progress bar → stat tile row (workouts/time/streak/coins) → big Start CTA → workout screen dominated by quest title + timer/reps/sets/calorie counters → quest list [O]. Game HUD grammar: level, XP bar, currency always visible [S].
- **Components [O]:** Character illustration, XP bar, stat tiles, streak/coin counters, timer, rep counter, quest rows, bottom tabs.
- **Flutter technique [S]:** Page-based onboarding, timer stream/`AnimationController` for workout clock, animated XP `LinearProgressIndicator`, counter tweens, tab shell.

### #31 — Screen-time paywall (4,856 plays)
- **App/domain [O]:** Habit/screen-time app ("Spout" named in copy: "Set up Spout with the apps that pull you in"); paywall. Files: `hero.dart`, `parts.dart`, `paywall_screen.dart`.
- **Screens/flow [O]:** Single paywall screen: "Stop scrolling on autopilot. / Take control. Build better habits." → timeline Today / Day 3 / Week 1 → plans Yearly $44.99 "just $0.86/wk" (Best Value) vs Weekly $7.99/wk → "Start My Transformation →" → "Secure payment. Cancel anytime. No drama."
- **Choreography:**
  - Trigger/entry [O-absent]: no interaction or entrance described; cursor moves through code only. `hero.dart`/`parts.dart` imply a hero visual composed of parts [S] — possibly staged assembly, but **not observed**; do not claim a stagger.
  - From→to, settle, exit, Hero, sheet, list motion [O-absent]. Plan selection state change not described.
- **Layout settling [O/S]:** Headline (two-line, benefit-first) → subline → vertical benefit timeline (Today/Day 3/Week 1 with connectors implied [S]) → two plan cards, yearly emphasised with Best Value badge and per-week reframing → full-width CTA → trust microcopy [O]. Classic paywall hierarchy: promise → proof timeline → anchored price choice → CTA → reassurance [S].
- **Components [O]:** Headline block, timeline steps, plan cards, badge, CTA, legal/trust line.
- **Flutter technique [S]:** Composed hero widget, timeline row widgets, selectable plan cards with border/fill state, sticky bottom CTA.

### #32 — ClickUp redesign (4,736 plays)
- **App/domain [O]:** Project management. Files: `main.dart`, `board.dart`, `task_detail.dart`.
- **Screens/flow [O]:** Home ("Work smarter, not harder", + Create Task, Home 12 / My Tasks 8 / Inbox 1 / Dashboards / Goals / Time Tracking / More, Spaces: Product Design 24, Development 18, Marketing 12) → Product Design Space → List/Board/Calendar/Gantt toggle (To Do 12, In Progress 8; tasks with priority + due date) → task detail "Redesign onboarding flow" (High, Dec 18, Details/Comments 24/Activity, subtask checklist, Attachments) → checking subtasks moves Progress 60% → 100% → comment "Looks great, ship it!" posted under Maya Patel / Arjun Rao / Omar Khan → back to board → "+" creates "New task in To Do" (Task name, High/Medium/Low, Add task).
- **Choreography:**
  - Trigger [O]: taps, view toggle, subtask check, comment submit, + tap.
  - Entry/from→to [O]: home → space → detail → board → create form. List↔Board is a same-data layout morph candidate [S]; digest says only "toggles".
  - Micro-motion [O]: progress value animates/changes 60→100% as subtasks check (tween vs snap [O-absent]); new comment appears in thread; new-task form opens from +.
  - Settle/spring, Hero [O-absent].
  - Sheet/modal [O-absent as labelled]: create-task UI could be sheet or screen [S]; digest does not say.
  - List/card motion [O]: board columns (To Do / In Progress) of task cards; drag-and-drop **not** described — do not claim kanban dragging.
- **Layout [O/S]:** Count-badged nav list → segmented view switcher → columned board / grouped list → detail with meta row, progress bar, tab strip, checklist, attachments, comment thread [O]. Task card anatomy: title, priority chip, due date [O]. Density is highest in chunk; hierarchy carried by grouping + chips rather than size [S].
- **Components [O]:** Sidebar/nav rows with counts, space rows, segmented control, board columns, task cards, progress bar, checklist, comment thread + composer, create form, priority selector.
- **Flutter technique [S]:** Tab/segmented view switching, horizontal board columns (`ListView` of columns), checkbox state driving animated progress, comment list append, form screen/sheet.

### #33 — "Focus" pendulum timer (4,632 plays)
- **App/domain [O]:** Focus/pomodoro timer; orange analog pendulum clock over digital countdown (~24:33). Files: `focus_screen.dart`, `focus_pill.dart`, `pendulum.dart`, `clock_engine.dart`, `painter.dart`.
- **Screens/flow [O]:** Single screen: drag pendulum bob to set time → play/pause → countdown ticks second by second (24:33 → 24:29; 25:00 → 24:59 → 24:56).
- **Choreography:**
  - Trigger [O]: direct drag on the bob (gesture is the input), play/pause tap.
  - From→to [O]: bob position ↔ set duration; running state = swinging pendulum + decrementing digits. This is continuous physics motion, not entrance choreography [S].
  - Settle/spring [O-absent] as parameters; pendulum swing implies sinusoidal/pendulum simulation in `clock_engine.dart` [S]. Drag release behaviour (fling, snap to minute) [O-absent].
  - Hero/sheet/list [O-absent]. `focus_pill.dart` implies a pill-shaped control/status element [S].
- **Layout [O/S]:** Analog instrument hero (upper) → digital readout → transport controls [O]. One object, one number, minimal chrome — instrument-panel minimalism [S].
- **Components [O]:** Pendulum clock (painted), digital timer, play/pause, (focus pill [S]).
- **Flutter technique [O/S]:** `CustomPainter` clock/pendulum (`painter.dart`, `pendulum.dart`) [O filenames]; gesture drag with angle maths, ticker-driven swing + countdown engine [S].

### #34 — Google Maps redesign (caption says Duolingo — mismatch) (4,577 plays)
- **App/domain [O]:** Travel/maps, "Explore the World / Find. Discover. Go."
- **Screens/flow [O]:** Home (search destinations, Restaurants/Hotels/Gas/More chips, Explore Nearby, Top Rated Places / Nature Spots / Hidden Gems, Discover New Places) → Eiffel Tower detail (4.7★, Paris, Directions/Call/Saved/Share, description, Open · Closes 11:45 PM, Buy Tickets, photo 1/12) → Save → "Saved to your places" → navigation (500 m Keep straight, 12 min, 5.8 km, speed limit 60, Continue → Pause) → back to detail → photo gallery (3/12).
- **Choreography:**
  - Trigger [O]: taps (place, Save, Directions/Continue/Pause, photo).
  - From→to [O]: browse → detail → nav mode → detail → gallery. Save produces toast-like confirmation "Saved to your places" [O]; Continue/Pause label-state flip [O].
  - Entry/stagger, settle/spring [O-absent].
  - Hero/shared [O-absent]; place photo home→detail→gallery is the candidate chain [S].
  - Sheet/modal [O-absent as labelled]: detail-over-map bottom sheet is the Maps convention [S], but digest describes screens/pages, so sheet behaviour is unconfirmed.
  - List/card motion [O]: category chips, place collections (horizontal rows implied by "See all →" [S]), gallery paging with counter 1/12 → 3/12 [O].
- **Layout [O/S]:** Search-first home with chip row → curated collection sections → detail: photo header, title + rating + category/location line, action row, info rows → nav: instruction banner top, trip stats + control bottom, speed badge [O]. Standard maps hierarchy: canvas behind, cards/sheets in front [S].
- **Components [O]:** Search field, category chips, place cards, rating stars, action row, toast, nav instruction card, speed badge, photo pager.
- **Flutter technique [S]:** Map canvas + overlay cards (`Stack`), `PageView` gallery with counter, toast/snackbar, state-flipping control button, tab bar (Explore/Saved/Contribute/Updates).

### #35 — "Pillora" medication app (4,474 plays)
- **App/domain [O]:** Medication adherence; purple pill graphics.
- **Screens/flow [O]:** Onboarding "Never miss your pills again" + Get started → home "Good morning Robert Fox", timeline calendar, today's dose card Amlodipine 5mg Before Meals → tap Taken → "Dose taken at 9:41" + notification → Dose Schedule (Amoxicillin, Vitamin D…) → Medication plan "Every dose, right on time", 86% adherence, today's doses (Omeprazole, Metformin, Amlodipine, Lisinopril, Atorvastatin) → AI helper "Pillora AI" chat (category chips Painkillers/Antibiotics/Cardio, "Thinking…", Generate summary → summary reply, 12-day streak).
- **Choreography:**
  - Trigger [O]: taps (Get started, Taken, bottom nav, Generate summary).
  - From→to [O]: onboarding → dashboard → plan → chat; Taken flips dose-card state with timestamp + notification; AI shows thinking state then generated summary bubble.
  - Entry/stagger, settle/spring, Hero [O-absent].
  - Sheet/modal [O-absent]; notification presentation undescribed.
  - List motion [O]: dose schedule/plan lists, chat thread append.
- **Layout [O/S]:** Greeting + timeline strip → single highlighted next-dose card with Taken action → schedule list → plan screen with adherence % hero → dose rows → chat with prompt chips + composer ("Ask me anything") [O]. One-action-at-a-time hierarchy: the next dose owns the home screen [S].
- **Components [O]:** Onboarding hero, timeline, dose cards, Taken button/state, adherence stat, AI chat bubbles, prompt chips.
- **Flutter technique [S]:** Tab shell, stateful dose card, chat list with typing indicator, adherence ring/bar (form undescribed).

### #36 — "GlowLens" skincare UI Kit (4,402 plays) ★ labelled animations
- **App/domain [O]:** Skincare analysis; dark purple presentation. Dashboard "Good evening, Hello Wilson / Your Glow Today", Skin Health Score 78 Good, Detected Areas (Forehead Lines Moderate 62, Frown Lines Mild 81, Crows…), Today's Routine 1/3 (Cleanse/Treat), tabs Home/Analytic/Products/Profile.
- **Screens/flow [O]:** Dashboard → Face Scan (wrinkle detection) → Analytic (upload photo, detected areas, score) → area deep-dive (Forehead Lines 62/100, advice, recommended product) → Products "Essentials" (All/Morning/Evening filters, SKINCEUTICALS Advanced Retinol Cream $88, add to bag).
- **Choreography — named animations [O labels]:**
  1. **Face mesh 01/10** — mesh overlay maps 65 facial points ("Hold still, mapping 65 facial points…").
  2. **Laser scan 02/10** — scan line/progress ("Scanning 48%").
  3. **Circular reveal 03/10** — circular clip reveal transition.
  4. **Wrinkle zones 04/10** — zones highlight on face.
  5. **Live analysis 05/10** — scores update live (67% → 77% [O]).
  6. **Score ring 06/10** — ring animates to score (53% shown mid-state [O]).
  7. **Area deep-dive 07/10** — drill into one detected area.
  8–10. **Liquid-filter animations** on Products [O narrative] + add-to-bag; exact 08/09/10 labels are cut off in the digest [O-absent] — do not invent them.
  - Triggers [O/S]: scan start, analysis progression, filter tap, add-to-bag tap.
  - Hero/sheet [O-absent]; circular reveal is the named transition instead of Hero.
  - Parameters [O-absent].
- **Layout [O/S]:** Greeting → score hero card (78 + Good + last-scan meta + Start Face Scan CTA) → detected-area rows (name, severity, score) → routine steps → bottom tabs; products as filterable cards with brand, name, target concern, price [O]. Score-first hierarchy mirrors #28 [S].
- **Components [O]:** Score card/ring, area rows, routine list, face-mesh overlay, scan progress, filter chips, product cards.
- **Flutter technique [S]:** `CustomPainter` mesh points/lines + laser sweep, `ClipPath` circular reveal, animated ring arc, tweened percentages, liquid filter via animated clip/paint, tab shell.

### #37 — "Momo" food diary (4,402 plays)
- **App/domain [O]:** AI nutrition diary; smiling animated peach character, "Good evening, Maya."
- **Screens/flow [O]:** Home (Log a meal, Ask about your day, Today) → Log a meal → options Take a photo / Photo library / Try a sample meal → capture spaghetti bolognese → confirm (Retake / Use photo) → categorise (For dinner? Breakfast/Lunch/Dinner/Snack) → result (Spaghetti bolognese, 940 kcal, "A little over. Worth it.", My day) → diary calendar November 2026 (daily totals e.g. 2,860 kcal, food icons) → October 2026 ("0 kcal / A blank page").
- **Choreography:**
  - Trigger [O]: taps through a linear logging funnel; month navigation in diary.
  - Entry/from→to [O]: home → capture options → photo confirm → category → result → calendar. Character is "animated" [O]; its motion (idle bounce, reaction to result) undescribed — do not specify.
  - Settle/spring, Hero [O-absent].
  - Sheet/modal [O-absent as labelled]: capture options could be a sheet [S]; digest lists them as a step.
  - List/card motion [O]: calendar grid with per-day totals/icons; month change Nov → Oct.
- **Layout [O/S]:** Character + greeting hero → two primary actions → single-question-per-screen funnel (photo? which meal?) → result card with dish, kcal hero number, personality line → calendar diary [O]. Warm, low-density, one decision per screen [S].
- **Components [O]:** Mascot, greeting, action buttons, camera/photo preview, category selector, result card, calendar grid.
- **Flutter technique [S]:** Wizard/`PageView` funnel or pushed routes, image capture placeholder, calendar grid builder, animated mascot (painter/Rive/Lottie — no evidence which [O-absent]).

### #38 — Slack redesign "Zeepalm Labs" (4,400 plays)
- **App/domain [O]:** Team messaging clone.
- **Screens/flow [O]:** Home (Active now; Home/Mentions/Threads/Drafts/Saved items/More; Channels #general #product #design #development #random; Direct Messages) → #product channel (24 members; Sarah Kim, Alex Chen, Slackbot, Maya Patel messages) → add emoji reactions → send "Shipping it today!" → reply from Sarah Kim → back → Activity tab (Threads list, Activity feed: project update, meeting, design review; "Stay in sync… Turn On" notifications prompt).
- **Choreography:**
  - Trigger [O]: taps, reaction add, message send.
  - From→to [O]: workspace home → channel thread → activity feeds; sent message appends, reply appends after it (simulated realtime [S]).
  - Entry/stagger, settle/spring, Hero, sheet [O-absent]. Reaction animation (pop/burst) not described — do not claim.
  - List motion [O]: channel list, message thread, threads/activity lists.
- **Layout [O/S]:** Sectioned nav list (actions → channels → DMs) → channel header + message rows (avatar, name, time, body) + composer → tabbed activity lists with time-ago meta [O]. Familiar messaging grammar, hierarchy by section headers and unread/activity emphasis [S].
- **Components [O]:** Workspace header, nav rows, channel rows, message rows, reactions, composer, activity cards, notification prompt.
- **Flutter technique [S]:** List builders throughout, tab shell, message append with scroll-to-bottom, reaction chip state.

### #39 — "Keyward UI Kit" habit/vault (4,330 plays) ★ labelled animations
- **App/domain [O]:** Gamified habit onboarding; dark theme, orange gradients, 3D gold key. "Earn your key / Show up for the small stuff each day. On Monday, your key opens the vault."
- **Screens/flow [O]:** Welcome (Get started/Skip) → missions ("Missions pay coins": Up before 7 AM +50, 10-minute walk +50, Read 5 pages +50) → streaks ("Build your chain… Seven in a row doubles your coins") → Weekly Vault ("Crack the vault… code is the date. Turn the dial") → badges (Vault Cracker Rare 6%, Early Bird Uncommon 18%) → reminders ("Never miss a vault", Allow notifications, sample notification "Morning missions are live").
- **Choreography — named animations [O labels]:**
  1. **3D gold key 01/10** — key rendered/rotating in 3D (technique — model, video, or painter — not stated [O-absent]).
  2. **Gold dust morph 02/10** — key morphs/dissolves into gold dust particles.
  3. (03/10 label not in digest [O-absent] — missions screen is shown in this slot [S].)
  4. **Coin drop 04/10** — check-off drops coins into balance.
  5. **Forge a streak 05/10** — streak chain is forged link by link.
  6. **7-day chain 06/10** — seven-link chain visualisation.
  7. (07/10 label not in digest [O-absent] — vault screen shown [S].)
  8. **Dial bloom 08/10** — combination dial blooms/opens.
  9. (09/10 label not in digest [O-absent] — badges shown [S].)
  10. **Gentle nudges 10/10** — reminder notification presentation.
  - Triggers [O/S]: onboarding advance, mission check-off (coin drop), dial turn, notification prompt.
  - Hero/sheet [O-absent]; morph/dust is the signature transition.
  - Parameters [O-absent].
- **Layout [O/S]:** Eyebrow (WELCOME / EARN / STREAKS / WEEKLY VAULT / REMINDERS) → big promise headline → one-sentence mechanic → visual centrepiece (key/chain/dial/badge) → Continue/Skip [O]. Each onboarding page sells exactly one mechanic with one object [S]. Mission rows: task + coin reward; badge cards: name + rarity + % earned [O].
- **Components [O]:** 3D key, particle dust, mission rows, coin balance, chain links, vault dial, badge cards, notification card.
- **Flutter technique [S]:** Particle `CustomPainter` for dust/coins, painted chain links with sequential reveal, dial gesture + bloom clip/scale, badge cards; "3D" likely pre-rendered asset/video or shader — no evidence for runtime 3D [O-absent].
