> Detail file for `flutter-animation-settling-reels-00-19.md` — per-reel evidence, reels #0–#9 by plays descending. [O] observed/stated, [S] synthesis/reconstruction, ND not described; no duration/easing/spring below is observed unless marked [O], and no [S] recipe is evidence of what a reel does. Heading date is the reel date; plays/likes/comments are the 2026-12-21 snapshot. Open when a specific reel's flow, content, components, file names, or source discrepancy is needed; the chunk file holds the cross-reel system.

# @zeepalm.labs — reels #0–#9: per-reel evidence

### #0 — Uber Eats redesign · 183,439 plays · 403 likes · 297 comments · 2026-12-04
- **App/domain [O]:** Food delivery (Uber Eats clone).
- **Screens/flow [O]:** Home ("Tonight, I'll eat something amazing", deliver-to 221B Baker
  St, search, category row Deals/Burgers/Sushi/Pizza/Healthy, "Just for you" restaurant
  cards Shake Shack/Joe's Pizza, 5-tab bar) → tap Katsu Sando → shop (rating 4.8,
  30–35 min, $0 fee; menu tabs Popular/Ramen/Donburi/Sides/Drinks; item rows Tonkotsu
  $16.49 / Spicy Miso $16.49 / Katsu Sando $13.99) → add items, cart bar total climbs
  ($29.48 → $46.97 → $62.96 on-screen; narrative says $62.46 — discrepancy in source)
  → checkout → tracking ("On the way! Arriving in 24 min", map, courier Alex 4.9★
  bicycle, status steps Confirmed/Preparing/On the way/Delivered, order details)
  → returns to shop/home.
- **Animation choreography:** Trigger = taps + add-to-cart [O]. Entry order, stagger,
  from→to, settle/overshoot, exit, Hero/shared-element, sheet/modal: **none described
  [O-absent]**. Only motion-adjacent fact: cart total increments across adds [O].
  [S] recipe to reproduce the *described* flow: cart bar slides/fades up on first add
  (translateY +24→0, opacity 0→1, ~300ms easeOutCubic), total cross-fades/counts on
  each add (AnimatedSwitcher/TweenAnimationBuilder), home→shop push with image Hero,
  tracking status steps fill sequentially. All values [S].
- **Layout settling:** Content order [O]: location header → oversized 3-line headline →
  search field → "What's good today?" + category chips → section header + "See all" →
  restaurant cards → tab bar. Hierarchy is headline-first, commerce second [O order;
  S interpretation]. [S] settling: 20px side padding, headline ~34–40sp tight leading,
  chips pill row, cards image-top / name / meta-line / promo badge, sticky bottom cart
  bar above tab bar on shop. Spacing values [S], not measured.
- **Components [O]:** Search field, category chips, restaurant card w/ promo badge
  ("20% OFF up to $10"), menu item row (name/desc/price), sticky cart bar, map,
  courier card, 4-step status tracker, bottom tab bar.
- **Flutter technique implied [S]:** ListView/CustomScrollView + horizontal chip
  ListView, Navigator push, Hero (restaurant image), AnimatedContainer/AnimatedSwitcher
  for cart bar, CustomPainter or map image + positioned pins for tracking, stepper as
  Row of dots/lines. No file names given [O-absent].

### #1 — Airbnb travel clone · 166,540 plays · 3,152 likes · 1,289 comments · 2026-11-16
- **App/domain [O]:** Travel/stays (Airbnb clone).
- **Screens/flow [O]:** Explore (logo, "Where to?" search pill w/ Anytime·Any week·Add
  guests, category row Homes/Experiences/Icons/Amazing views/OMG!/Top cities,
  horizontal carousel London $102 / Santorini $67 / Banff $112 / Paris $129 — prices
  vary between narrative and on-screen for Santorini/Banff) → tap Paris → detail
  (Eiffel Tower sunset photos, 4.89, hosted by Camille, amenities wifi/fireplace/
  garden/self check-in, description, sticky $129/night + Reserve) → Reserve "animates
  when pressed" [O] → "Where to?" search panel (suggested destinations w/ price
  anchors) → bottom tabs Explore/Wishlist/Trips/Inbox/Profile.
- **Animation choreography:** Observed only: horizontal carousel [O], Reserve button
  animates on press [O], search panel opens [O]. Entry/stagger/settle/exit/Hero not
  described here [O-absent] — but see #11, the same app with labeled beats (cover-flow,
  Hero, Reserve→booked, glass search); do not back-port #11 labels as #1 observations.
  [S]: PageView carousel w/ scale/rotation by page offset, Hero image card→detail,
  search panel as modal sheet expanding from pill, Reserve AnimatedContainer morph.
- **Layout settling [O order]:** Search pill is the hero element; category icon row;
  large listing card (image, city, price/night, rating) dominates viewport; "Discover
  nearby / See all" secondary rail; detail = photo → title/rating → host row →
  amenities grid → description → sticky price+Reserve footer. [S]: card radius ~16–20,
  image ~55–60% of card height, footer pinned with safe-area padding.
- **Components [O]:** Search pill, category rail, listing card, host row w/ Message,
  amenity list, sticky booking footer, suggestion rows, tab bar.
- **Flutter technique:** File names [O]: `explore_screen.dart`, `hero_carousel.dart`,
  `stay_detail.dart` — "hero_carousel" implies a custom carousel widget [O name;
  S inference]. [S]: PageController + AnimatedBuilder transform, Hero, showModalBottomSheet
  or custom overlay for search.

### #2 — FoodBear delivery · 75,403 plays · 1,067 likes · 269 comments · 2026-12-02
- **App/domain [O]:** Food delivery (original brand "FoodBear"). Caption empty [O].
- **Screens/flow [O]:** Home (deliver-to Manhattan, search, "Good food / Delivered
  fast." + "Up to 40% off" promo + Order Now, Popular Categories chips, Top Restaurants
  Near You — Shake Shack/Joe's Pizza/Sweetgreen w/ rating·time·fee meta, tabs
  Home/Search/Orders/Offers/Account) → Sampuru Ramen shop (4.9, offer banner, menu tabs
  Recommended/Ramen/Sides/Drinks/Desserts, item rows) → adds: cart bar "2 items $26.48"
  → "3 items $43.47" → "4 items $60.96" [O] → View Cart → tracking Order #FB2456783
  ("On the way!", est. 25 min on-screen / 24 in narrative, map w/ route, driver James
  Carter, timestamped steps Confirmed 9:35 / Preparing 9:37 / On the Way 9:41 / Delivered).
- **Animation choreography:** No motion described beyond transitions implied by flow
  [O-absent]. Cart count+total step-up is the only repeated state change [O].
  [S]: same cart-bar recipe as #0; timestamped stepper fills; map route draws
  (CustomPainter path animation). Values [S].
- **Layout settling [O order]:** Location → search → two-line headline + promo card →
  chips → restaurant list rows (thumb, name, cuisine, rating/time/fee) → tabs. Shop:
  header meta → offer strip → menu tabs → item rows → sticky cart bar. Denser, more
  list-like than #0's card-led home [S comparison]. [S]: 16px padding, 12px row gaps.
- **Components [O]:** Promo banner, chips, restaurant rows, offer strip, menu rows,
  cart bar w/ count, map+route, driver card, timestamped stepper.
- **Flutter technique:** Files [O]: `home.dart`, `shop.dart`, `track.dart` (one file
  per screen). Rest [S] as #0.

### #3 — Spotify Premium paywall · 61,050 plays · 1,251 likes · 329 comments · 2026-11-16
- **App/domain [O]:** Music subscription paywall (dark theme, headphones imagery).
- **Screens/flow [O]:** Paywall ("Go Premium. Enjoy more.", 5 benefit rows: No Ads /
  Download Music / Play on All Devices / Premium Sound / And Much More, each title +
  one-line sub; Go Premium CTA + View Plans) → tap Go Premium → **"Choose your plan"
  sheet** [O word "sheet"] (Individual $11.99 / Duo $16.99 / Family $19.99 / Student
  $5.99; selects Student; Continue) → bright green "Welcome to Premium" confirmation
  ("Start listening").
- **Animation choreography:** Sheet presentation [O that it opens; style not described],
  plan selection state [O], screen transition to confirmation [O]. Entry stagger of
  benefit rows, sheet from→to, settle, exit: not described [O-absent]. [S]: benefits
  stagger fade+rise (40–70ms apart), sheet slides up w/ drag handle + scrim fade,
  selected plan border/check AnimatedContainer, confirmation scale/fade-in on green.
  All [S].
- **Layout settling [O order]:** Imagery/headline → benefit list (icon+title+sub rows,
  generous vertical rhythm implied by 5 rows filling screen [S]) → dual CTA (filled
  primary + text secondary). Sheet: title → cancel-anytime sub → 4 plan cards
  (name, descriptor, price right) → Continue w/ price. [S]: plan cards 16px radius,
  selected state accent border.
- **Components [O]:** Benefit rows, plan option cards (radio-like), bottom sheet,
  primary CTA, confirmation screen.
- **Flutter technique:** Files [O]: `paywall_screen.dart`, `plans_sheet.dart`,
  `glyphs.dart` (custom icons/glyphs implied by name [S]). [S]: showModalBottomSheet,
  AnimatedContainer selection, PageRoute fade/slide to confirmation.

### #4 — Lyft rideshare · 53,545 plays · 105 likes · 30 comments · 2026-12-03
- **App/domain [O]:** Rideshare (Lyft clone).
- **Screens/flow [O]:** Welcome (logo, "Move the city forward", car/bridge image,
  Get started / Log in) → home (map, "Where are you going?" search, quick destinations
  Home/Work/Airport/Gym w/ minutes, Recommended rides Airport Express $35 / Ride to
  Work) → tap search → Search destination page (Home/Work saved, Recent: SFO, Chase
  Center, Ferry Building; Suggestions: Golden Gate Park, Mission Dolores Park) →
  Choose your ride (Lyft Lux $28.50 2min / Lyft $18.40 3min / XL $24.75 4min / Green
  $16.20 5min; cursor highlights each in turn [O]) → back to search.
- **Animation choreography:** Highlight cycling through ride options [O]; all else
  [O-absent]. [S]: welcome image parallax/scale-in, search field expands to full page
  (Hero on field), ride cards stagger in, selected card elevation/border morph.
- **Layout settling [O order]:** Welcome = full-bleed image + stacked 3-line headline
  + dual CTA bottom. Home = map top, search card, 4 quick-destination tiles, recommended
  cards. Ride list = title/sub → option cards (car image, name+★, ETA, price right).
  [S]: map ~40% height, content sheet-like below.
- **Components [O]:** Map, search field, destination tiles, place rows (saved/recent/
  suggested sections), ride option cards.
- **Flutter technique:** Files [O]: `welcome.dart`, `home.dart`, `search.dart`,
  `ride.dart`, `shell.dart` (shell = app scaffold/tab shell [S]). [S]: Stack map +
  DraggableScrollableSheet or fixed panel, ListView.separated.

### #5 — Booking.com clone · 52,448 plays · 1,195 likes · 435 comments · 2026-11-28
- **App/domain [O]:** Travel booking (hotels/flights/cars/attractions).
- **Screens/flow [O]:** Home ("Find your perfect stay", search, tabs Hotels/Flights/
  Car Rentals/Attractions, trip summary card Dubai Nov 28–30 2 Adults, Search Hotels,
  Popular Destinations Dubai $124 / Paris $88 / Tokyo $115) → Atlantis The Royal detail
  ($412/night, 4.8, 24,845 reviews, amenities wifi/pool/gym/parking, Deluxe Room card)
  → Reserve Now → **green confirmation animation with confetti** [O] → "Reserved" [O].
- **Animation choreography:** Confetti + green confirmation on reserve tap [O]. Tab switching,
  card entry, detail transition: not described [O-absent]. [S]: confetti particle burst
  from button/center ~800–1200ms, button morphs to check/"Reserved", tab indicator
  slides. Values [S].
- **Layout settling [O order]:** Headline/sub → search → service tabs → itinerary card
  → CTA → destination rail (image cards w/ "from $X"). Detail: photo, name/location,
  rating block, price + cancellation, amenity icon row, room card, sticky Reserve.
  [S]: price anchored twice (detail header + room card) — repetition as persuasion [S].
- **Components [O]:** Service tabs, itinerary summary card, destination cards, rating
  badge, amenity row, room card, confetti confirmation.
- **Flutter technique:** Files [O]: `home.dart`, `detail.dart`, `shell.dart`.
  [S]: TabBar/custom segmented control, confetti via CustomPainter particle system or
  confetti package, AnimatedSwitcher button states.

### #6 — Stayora rentals · 47,557 plays · 196 likes · 51 comments · 2026-12-07
- **App/domain [O]:** Vacation rentals (original brand), onboarding-led.
- **Screens/flow [O]:** 4 onboarding pages (Find Your Dream Stay / Book Your Next Escape
  / Live Like a Local / Travel Smarter Today; full imagery villa/tropical/white villa/
  cabin; Skip; Get Started ×3 → Start Exploring) → home ("Discover Your Perfect Stay",
  search, chips All/Villas/Apartments/Cabins, featured Luxury Beach Villa Baa Atoll
  Maldives $299 "Hot Deal", Popular Destinations Bali/Paris/Dubai, tabs Home/Saved/
  Search/Bookings/Profile) → villa detail (photos, 4.9, $299, 4 beds/3 baths/wifi/pool,
  About) → Book Now **animates to "Reserved"** [O] → back home.
- **Animation choreography:** Button label/state animation [O]; onboarding paging implied
  [O sequence, motion undescribed]. [S]: PageView onboarding w/ image crossfade/parallax
  + text rise per page, progress dots, button width/label morph to Reserved w/ check.
- **Layout settling [O order]:** Onboarding = full-bleed photo, headline+sub lower third,
  CTA bottom, Skip top. Home = brand+headline → search → chips → one large featured
  card → destination rail → tabs. Detail mirrors #1/#5 anatomy. [S]: featured card
  ~50% viewport height.
- **Components [O]:** Onboarding pager, chips, featured card w/ badge, destination
  cards, amenity grid, morphing CTA.
- **Flutter technique [S]:** PageView + PageController, AnimatedContainer/AnimatedSwitcher
  CTA, Hero featured image. No files named [O-absent].

### #7 — NEXORA AI agents · 45,513 plays · 114 likes · 24 comments · 2026-12-05
- **App/domain [O]:** AI agent team app.
- **Screens/flow [O]:** Welcome (colorful blob characters, "Your team of always-on
  agents that finish the work.", Sign in) → "Setting up your nexora ai" loading with
  **animated blobs** [O] → agent profiles cycled (Chief of Staff/calendar, Inbox
  Ranger/email, Research Scout/sources, Focus Coach/deep work; distinct colored
  circular avatar each, Start Chat / Create My Own) → tap Start Chat (Focus Coach) →
  "Starting a chat with Focus Coach" notification [O].
- **Animation choreography:** Animated blobs on loading [O]; profile cycling [O sequence];
  toast/notification [O]. Blob motion type (morph/float/pulse), card transition, stagger:
  not described [O-absent]. [S]: blobs = CustomPainter/AnimatedContainer morphing
  border-radius + float loop; agent cards PageView/carousel w/ avatar color crossfade;
  toast slide-down/fade.
- **Layout settling [O order]:** Welcome = character cluster → headline → CTA. Agent
  screen = NEXORA header, "Meet Your First Bot", large avatar, role name, one-line
  capability, dual CTA. One agent per screen — focus layout [S]. [S]: avatar ~120–160dp.
- **Components [O]:** Blob characters, loading state, agent profile card, toast.
- **Flutter technique [S]:** CustomPainter blobs or Rive/Lottie-like custom animation,
  AnimationController repeat loops, PageView, SnackBar/overlay toast.

### #8 — Rewards/vault gamified onboarding · 42,847 plays · 902 likes · 99 comments · 2026-11-19
- **App/domain [O]:** Gamified habit/rewards (keys, coins, streaks, vault). Dark starry
  bg + orange gradient [O].
- **Screens/flow [O]:** 6-step onboarding: Earn your key (welcome) → Missions pay coins
  (Up before 7 AM +50 / 10-min walk +50 / Read 5 pages +50) → Build your chain (streak
  0→6 days, M–S row, **chain link grows** [O]) → Crack the vault (dial set to date,
  DAY/MONTH/YEAR wheels) → Collect them all (badges Vault Cracker 4% / Early Bird 9% /
  Iron Streak 7% w/ rarity) → Never miss a vault (Allow notifications / Maybe later)
  → "Morning missions are live" payoff. Skip + Continue throughout [O].
- **Animation choreography:** Growing chain visualization across streak counts [O];
  dial interaction implied [O element, motion undescribed]; badge showcase [O].
  [S]: chain links scale/pop in per day w/ stagger, dial = scroll-wheel pickers
  (ListWheelScrollView) w/ snap, badges stagger scale-in w/ rarity shimmer, page
  transitions slide+fade. Values [S].
- **Layout settling [O order]:** Consistent template: eyebrow label (WELCOME/EARN/
  STREAKS/WEEKLY VAULT/BADGES/REMINDERS) → headline → explanatory sub → interactive
  visual center → Continue bottom, Skip throughout. Template consistency is the design [S]. Mission rows:
  task left, "+50" coin value right. Badge rows: name + rarity/percent sub.
- **Components [O]:** Mission rows, streak chain + weekday row, date dial wheels,
  badge cards, notification prompt.
- **Flutter technique [S]:** PageView onboarding, CustomPainter chain/starfield,
  ListWheelScrollView dial, AnimatedScale/stagger via Interval curves.

### #9 — Puddle AI assistant · 41,668 plays · 773 likes · 147 comments · 2026-11-14
- **App/domain [O]:** Conversational AI assistant / planner.
- **Screens/flow [O]:** Home greeting ("Good evening. Three things moving. One needs
  you.", My day / Plan dinner actions, "Ask Puddle anything", Today) → tap Plan dinner
  → chat: "Find somewhere for dinner Friday" → assistant asks quiet/loud → tap Quiet
  chip → Cafe Lune card (8:00 PM, Friday·2 guests, Book table / Other times) → confirmed
  card (9:15 PM, "I'll remind you at 7 PM", View booking) → **"My day" sheet** [O word]
  (Sat Nov 7, 2 in progress·3 done, timed task rows, dinner listed) → type "Book a
  sitter too" → reply "Got it. I will keep that in mind." → voice mode "I am listening."
- **Animation choreography:** Sheet opens [O]; voice mode appears [O]; chat/card sequence
  [O order]. Typing indicator, bubble entry, card morph (suggestion→confirmed), sheet
  from→to: not described [O-absent]. [S]: bubbles fade+rise stagger, choice chips pop,
  booking card AnimatedSwitcher morph, sheet slide-up, voice orb pulse (scale loop).
- **Layout settling [O order]:** Greeting headline → status sub → two action pills →
  ask field. Chat: user/assistant turns, embedded rich card (venue, time, guests, dual
  CTA). Sheet: date header, progress summary, IN PROGRESS / COMPLETED sections, time-
  left task rows. [S]: card-in-chat radius ~16–20, time column fixed width.
- **Components [O]:** Greeting header, action pills, chat bubbles, choice chips,
  booking card, day-plan sheet w/ sectioned task list, voice UI.
- **Flutter technique [S]:** ListView chat + AnimatedList, showModalBottomSheet,
  AnimatedSwitcher card states, AnimationController pulse for voice.
