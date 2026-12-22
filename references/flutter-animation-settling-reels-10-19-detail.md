> Detail file for `flutter-animation-settling-reels-00-19.md` — per-reel evidence, reels #10–#19 by plays descending. [O] observed/stated, [S] synthesis/reconstruction, ND not described; no duration/easing/spring below is observed unless marked [O], and no [S] recipe is evidence of what a reel does. Heading date is the reel date; plays/likes/comments are the 2026-12-21 snapshot. Open when a specific reel's flow, content, components, file names, or source discrepancy is needed; the chunk file holds the cross-reel system.

# @zeepalm.labs — reels #10–#19: per-reel evidence

### #10 — Uber rideshare · 38,453 plays · 827 likes · 301 comments · 2026-11-27
- **App/domain [O]:** Rideshare (Uber clone, Dubai/AED).
- **Screens/flow [O]:** Home ("Good morning. Where to next?", map, search, Central Park
  2km, Home/Work/Airport shortcuts, "Your usual ride" Comfort) → destination search →
  select Dubai Mall → Choose your ride (UberX AED 28 2min / Comfort 36 3min / Black 52
  4min / Green 30 4min, each name+descriptor+price+ETA; route My Location→Dubai Mall)
  → select Black → Confirm ride → live tracking (driver Ahmed Khan 4.9, Toyota Corolla
  LEA-7426, arriving 3 min, "Driver is on the way 2 min·0.8km", call/message/share/cancel).
- **Animation choreography:** None described [O-absent] beyond flow transitions.
  [S]: map camera/pin animation, ride cards stagger, selection border morph, tracking
  panel slide-up, ETA countdown crossfade.
- **Layout settling [O order]:** Greeting → search → shortcuts → usual-ride card over/
  under map. Ride list mirrors #4 anatomy (#0–#9 detail file: option cards, price right, ETA). Tracking =
  ETA headline → driver row (avatar/name/rating) → car/plate → action icon row.
- **Components [O]:** Map, search, shortcut tiles, ride option cards, route summary,
  driver card, action row.
- **Flutter technique [S]:** Stack + bottom panel, ListView options, AnimatedContainer
  selection. No files named [O-absent].

### #11 — Airbnb Travel App UI Kit showcase (labelled-animation showcase) · 35,375 plays · 189 likes · 120 comments · 2026-12-08
- **App/domain [O]:** Same Airbnb clone as #1/#16, repackaged as "Travel App UI Kit —
  Pure Flutter · every pixel animated" promo. Dark bokeh stage [O]; ends title + CTA cards.
- **Screens/flow [O]:** Explore (search pill, categories Rooms/Beachfront/Camping/
  Trending/OMG!, carousel London/Santorini/Banff/Paris, Discover nearby rail, tabs
  Explore/Wishlist/Inbox/Profile) → Paris detail (4.89, Camille, amenities, Reserve)
  → glass search overlay (suggested destinations) → title/CTA cards. Beats labeled
  on-screen 01/10–09/10 [O] (narrative says ten; labels shown: 01–09 + title card).
- **Animation choreography — the chunk's only explicit inventory [O labels]:**
  1. **01 Self-drawing logo** [O] — Airbnb mark strokes itself in. [S] CustomPainter
     PathMetric extract, ~900–1400ms easeInOut.
  2. **02 Liquid underline** [O] — category filter underline flows between items.
     [S] AnimatedPositioned/custom-painter blob stretch-squash between tab rects.
  3. **03 3D cover flow** [O] — listing carousel with perspective rotation.
     [S] PageController offset → Transform rotateY + scale, center card flat/full.
  4. **04 Heart burst** [O] — favoriting Paris bursts particles. [S] scale pop
     (1→1.3→1, overshoot) + particle CustomPainter burst.
  5. **05 Hero transition** [O] — card→detail shared element. [S] Hero image (+title)
     flight, ~350–500ms.
  6. **06 Reserve → booked** [O] — button morphs to booked state. [S] AnimatedSwitcher/
     AnimatedContainer label+color+check morph.
  7. **07 Glass search** [O] — glassmorphism search overlay. [S] BackdropFilter blur +
     translucent surface, fade/scale-in.
  8. **08 Animated tab bar** [O]. [S] icon scale/label reveal + indicator slide.
  9. **09 Parallax nearby** [O] — Discover-nearby cards parallax on scroll.
     [S] image translate by scroll offset fraction inside clipped card.
  Entry order = numbered sequence [O]. Durations/easing/overshoot values: **not given
  [O-absent]**; the values after [S] above are recipes only.
- **Layout settling:** Same anatomy as #1 (#0–#9 detail file) [O]; showcase framing adds label chips
  ("Self-drawing logo 01/10") over phone [O]. [S]: labels bottom-left, phone centered.
- **Components [O]:** As #1 (#0–#9 detail file) + heart favorite, glass overlay, animated tab bar.
- **Flutter technique:** "Pure Flutter" claim [O on-screen]. [S] per-beat above:
  CustomPainter (logo/underline/burst), Transform+PageController (cover flow/parallax),
  Hero, BackdropFilter (glass).

### #12 — Uber Eats v2 · 33,780 plays · 258 likes · 213 comments · 2026-12-18
- **App/domain [O]:** Food delivery (Uber Eats clone, second variant).
- **Screens/flow [O]:** Logo launch → home ("Good Food. Faster.", search, chips
  Burgers/Pizza/Sushi/Healthy/More, Popular Near You — The Burger House 4.8) → Shake
  Shack page (burger image, 4.8, free delivery, tabs Menu/Reviews/Info, category row,
  ShackBurger $6.99 / Crinkle Cut Fries $3.99 / Vanilla Shake $4.99; "Added … to
  favourites" toasts [O]) → cart/checkout ($15.97 on-screen; narrative $13.97 —
  source discrepancy) → tracking ("Your order is on the way, Arriving in 12 min,
  2.3 km", map+scooter, Ahmed Khan 4.9, steps Preparing/On the way/Delivered,
  "Enjoy your meal!").
- **Animation choreography:** Toasts appear [O]; launch logo [O element]. Motion style
  undescribed [O-absent]. [S]: logo fade/scale splash, toast slide/fade, cart bar rise,
  scooter marker moves along route.
- **Layout settling [O order]:** Headline+sub → search → chips → popular card. Shop:
  hero image → name/rating/fee → tab row → category row → item rows → checkout bar.
  Tracking mirrors #0/#2 (#0–#9 detail file: ETA, map, driver, stepper).
- **Components [O]:** Chips, restaurant card, menu rows, favourite toasts, checkout
  bar, map tracking, stepper.
- **Flutter technique [S]:** As #0/#2 (#0–#9 detail file); SnackBar/overlay toasts. No files named.

### #13 — EMBER candle focus timer · 28,491 plays · 369 likes · 32 comments · 2026-11-04
- **App/domain [O]:** Focus/Pomodoro timer, single-screen metaphor app.
- **Screens/flow [O]:** One screen: EMBER, "Deep work — Draft the launch notes —
  session 3 of 4", large candle graphic, 25:00 timer, Start/Reset → Start: countdown
  runs (accelerated in clip) to 00:00, candle extinguished, "Session complete — take
  a short break", Complete/Reset → Reset to 25:00 → Start again (24:59, "Focus — ends
  at 10:25", Pause/Reset).
- **Animation choreography:** Candle burns while timer runs and is extinguished at
  completion [O — caption "This Candle Burns While You Focus"]; countdown ticks [O].
  Flame flicker style, wax melt progression, smoke on extinguish: not described
  [O-absent]. [S]: CustomPainter candle, flame = layered bezier w/ noise flicker
  (AnimationController repeat), wax height = f(remaining fraction), extinguish =
  flame scaleY→0 + smoke curl fade. All [S].
- **Layout settling [O order]:** Brand → session title/sub → candle centerpiece →
  giant timer → status line → dual buttons. Radical single-focus hierarchy [S]:
  one metaphor, one number, two actions.
- **Components [O]:** Candle illustration, timer text, Start/Pause/Reset/Complete
  stateful buttons.
- **Flutter technique:** Files [O]: `focus_screen.dart`, `candle.dart`, `main.dart`
  — candle as own widget/file [O name]. [S]: CustomPainter + Ticker/Timer,
  AnimatedSwitcher button states.

### #14 — Travel-memory photo spiral · 24,933 plays · 155 likes · 31 comments · 2026-12-06
- **App/domain [O]:** Travel memories / photo resurfacing onboarding.
- **Screens/flow [O]:** Black-and-white photo spirals cycling years 2019–2026 [O] →
  "3 years. 14 places explored" / "8 years. 64 places explored" counters → full-color
  circular photo carousel, "Every journey, right on time. Your best places from every
  trip, resurfaced daily.", Relive my travels CTA, Sign in link, "Drag to spin through
  your trips" hint [O].
- **Animation choreography:** Spiral photo arrangement cycling by year [O]; B/W→color
  transition [O]; circular carousel + drag-to-spin interaction [O hint text]. Rotation
  physics, inertia, photo entry stagger: not described [O-absent]. [S]: photos placed
  on spiral/circle via polar coordinates in CustomPainter/Stack Transforms, rotation
  driven by gesture + AnimationController inertia decay, colorize via ColorFilter tween.
- **Layout settling [O order]:** Full-screen visual field; year/counter text as focal
  overlay; headline+sub+CTA lower portion. Minimal chrome [S].
- **Components [O]:** Photo spiral/carousel, year label, stats counter, CTA.
- **Flutter technique:** Files [O]: `scene_painter.dart`, `script.dart`, `onboard.dart`
  — "scene_painter" strongly implies CustomPainter scene rendering [O name; S inference],
  "script" implies sequenced/timeline animation script [S].

### #15 — Telegram glass redesign · 24,043 plays · 120 likes · 59 comments · 2026-12-19
- **App/domain [O]:** Messaging (Telegram redesign, "PURE GLASS MAGIC" caption [O]).
- **Screens/flow [O]:** Welcome ("Connect without limits", Start Messaging) → chat list
  (story row Your Story/Sara/Alex/Mia/John; tabs All 24/Unread 8/Groups/Channels; rows
  Telegram/Design Inspire/Family Group/Travel Diaries/Alex w/ preview+time; tabs
  Chats/Calls/Contacts/Settings) → Sara conversation (bubbles, video thumbnail, sticker,
  attachment menu Photo/Video/File/Location/More, type+send "Can't wait to go there
  too!") → Sara profile (Sara Khan, phone, Premium banner, Saved/Calls/Files/Privacy,
  settings list) → back to chat.
- **Animation choreography:** "Glass" is caption claim [O caption]; no motion described
  in narrative [O-absent]. [S]: BackdropFilter blur surfaces on bars/cards, bubble
  send rise, attachment menu expand, shared-element avatar list→chat→profile.
- **Layout settling [O order]:** Stories rail → filter tabs → chat rows (avatar, name,
  preview, time, unread implied) → tab bar. Chat: header (avatar/name/online) →
  bubbles → composer. Profile: identity → Premium upsell card → grouped settings rows.
- **Components [O]:** Story avatars, filter tabs, chat rows, bubbles, media/sticker
  messages, attachment menu, composer, settings groups.
- **Flutter technique [S]:** BackdropFilter glass, ListView.builder, Hero avatar.
  No files named [O-absent]. A phone number appears on-screen in the source; it is
  not reproduced here.

### #16 — Airbnb clone + framework promo · 23,529 plays · 27 likes · 22 comments · 2026-12-16
- **App/domain [O]:** Same Airbnb clone as #1/#11 + Zee Palm Labs product promo
  (SwiftUI / Jetpack Compose / React Native versions, labs.zeepalm.com [O]).
- **Screens/flow [O]:** Dark branded intro ("3 new frameworks now available", framework
  cards, "FULL SOURCE CODE · PIXEL-PERFECT") → Explore carousel (London/Santorini/
  Banff/Paris, categories Icons/Amazing views/Camping/Trending/OMG!) → Paris detail
  (Camille, amenities, $129, Reserve animated [O]) → search panel → tab bar nav.
- **Animation choreography:** Reserve animates [O]; intro motion undescribed [O-absent].
  Identical app to #1 — any richer motion claim must cite #11, not this reel.
- **Layout settling:** Intro = brand → headline → 3 framework cards → URL CTA [O order].
  App layout = #1 anatomy (#0–#9 detail file) [O].
- **Components [O]:** Framework cards + #1 component set (#0–#9 detail file).
- **Flutter technique:** Multi-framework source claim [O on-screen]; app [S] as #1.

### #17 — "Welcome to the West" travel-invest cards · 20,829 plays · 95 likes · 20 comments · 2026-11-30
- **App/domain [O]:** Travel + micro-investing hybrid.
- **Screens/flow [O]:** Black screen → welcome (mountain bg, "Welcome to the West",
  Get Started, Terms line) → home "Pick your future." swipeable destination cards
  (ALGARVE COAST / UTAH CANYONS / MILOS ISLAND / BANFF PEAKS, "$5 Luxury" price tags,
  "I Invested in Future" marker) → Milos detail (photo, poetic description, Invest Now)
  → button changes to **"Invested" with checkmark** [O] → back home.
- **Animation choreography:** Swipeable cards [O]; button state change w/ check [O].
  Card stack physics (tilt/scale/throw), detail transition: not described [O-absent].
  [S]: PageView/Draggable card stack w/ rotation by drag offset, Hero image to detail,
  AnimatedSwitcher Invest→Invested ✓.
- **Layout settling [O order]:** Welcome = full-bleed image, headline/sub, CTA, legal
  microcopy. Home = headline + one large card dominant, destination name in caps on
  image, price tag chip. Detail = photo, name, description, sticky Invest CTA.
- **Components [O]:** Swipe cards, price chips, invested marker, state-changing CTA.
- **Flutter technique [S]:** GestureDetector+Transform card stack or PageView,
  AnimatedSwitcher. No files named.

### #18 — Medication reminder + AI helper · 17,500 plays · 568 likes · 24 comments · 2026-11-09
- **App/domain [O]:** Health / medication adherence with AI assistant ("Pillora AI").
- **Screens/flow [O]:** Onboarding ("Never miss your pills again", large pill
  illustrations, Get started) → dashboard (greeting Robert Fox, weekly timeline S–S,
  today's Amlodipine 5mg before meals, Dose Schedule Amoxicillin card) → mark taken →
  "Amlodipine marked as taken / Dose taken at 9:41" + history (Vitamin D done) →
  AI helper ("Your smart assistant for medicine dose", category chips Painkillers/
  Antibiotics/Cardio, chat, "Pillora AI is typing…" [O] → generated day summary +
  streak).
- **Animation choreography:** Typing indicator [O text]; taken state update [O].
  Everything else [O-absent]. [S]: dose card check morph + strike/fade, typing dots
  loop, summary text reveal (typewriter/fade), timeline day highlight slide.
- **Layout settling [O order]:** Greeting → sub → week strip → today dose card
  (drug, dose, timing, Taken action) → schedule cards (drug, type, frequency chips).
  AI screen: title/sub → chips → chat → input + Generate summary.
- **Components [O]:** Pill illustration, week timeline, dose cards, taken confirmation,
  AI chat w/ typing state, streak mention.
- **Flutter technique [S]:** ListView dashboard, AnimatedContainer dose states,
  chat list + typing indicator widget. No files named.

### #19 — AI agent chat (orange gradient) · 9,988 plays · 225 likes · 20 comments · 2026-11-02
- **App/domain [O]:** AI agent builder/chat, orange gradient UI [O].
- **Screens/flow [O]:** Home ("Welcome back", "What are we building today?", suggestion
  chips Deploy autonomous agent / Optimize gas for ZK proofs / Audit proto…, ask field)
  → model selector (Opus 4.8 / Sonnet 4.8 / Haiku 4.5) [O] → tap mic → **voice input
  animation**, transcript appears ("Deploy an autonomous AI agent to monitor liquidity
  pools…") [O] → AI reply (deployed AlphaRaptor.sh, asks re risk parameters) → user
  types follow-up ("Show me the active core parameters").
- **Animation choreography:** Voice animation + live transcript [O]; model selector
  opens [O]. Waveform/orb style, selector presentation, bubble entry: not described
  [O-absent]. [S]: waveform bars/orb pulse synced to "listening", selector as
  sheet/popover scale-fade, transcript typewriter, reply fade-rise.
- **Layout settling [O order]:** Greeting → big question headline → suggestion chips →
  composer (ask field + mic + model picker). Chat state: transcript bubble → AI reply
  → composer. [S]: gradient bg, glass/white cards on orange.
- **Components [O]:** Suggestion chips, model selector, voice UI, chat bubbles, composer.
- **Flutter technique:** Files [O]: `home_view.dart`, `voice_view.dart`, `director.dart`
  — "director" implies an orchestrating controller for scripted demo sequence [S].
  [S]: CustomPainter waveform, overlay selector.
