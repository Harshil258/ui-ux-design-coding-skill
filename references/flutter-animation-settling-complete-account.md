# Flutter animation & element-settling system — complete-account study (80 reels)

Evidence base: all 80 reels of one Flutter UI-kit/demo account (4,366 followers; 1,242,144 total plays; median 4,284; top reel 183,439), each read via caption + media-understanding narrative/on-screen text. No thumbnail/video URL is exposed by the available media surfaces, so there are no frame strips; anatomy and choreography are reconstructed from narrative + on-screen labels. Honesty marks: **[O]** observed/stated, **[S]** synthesis/reconstruction recipe, **ND** not described in evidence. No duration/easing/spring parameter below is observed unless explicitly marked [O]; the account almost never states ms/curves — named qualities ("spring", "elastic", "peek-&-settle", "rubber-band") appear in only ~4/80 reels, all sellable-kit showcases. Do not back-port overshoot-settle as a universal fact.

## 1. The account's motion grammar (what repeats across 80 reels)

1. **Flow grammar [O, ~64/80]**: splash/onboarding or home/list → detail → commit action → payoff state change. Search is usually beat 2; sticky bottom CTA in roughly half; category chip row in roughly half; bottom-tab shell in roughly half.
2. **Payoff = morphing CTA / in-place confirmation, not navigation [O, ~28/80]**: Reserve→Reserved/booked, Invest→Invested ✓, Nudge→Nudge sent, Mark taken→Dose logged, Added to bag, +50 XP. The button/label morphs inside fixed geometry; the user never leaves context to learn it worked.
3. **The return trip [O]**: detail action → visibly reconciled hub. Dose taken → adherence 92%→100% → home 12/12; sell → holdings update; check-in → recovery score 89→72. State change is shown twice: at the action site and back on the hub.
4. **Selection = re-skin, not checkmark [O, frequent]**: mood/quest/plan/slider selection immediately changes face, color, score and copy of the hero object. Selected state propagates to the whole surface.
5. **Alive numbers [O, ~24/80]**: count-up / incrementing totals (cart steps, streak, score 56→73→78, scan 13→100%, countdowns) are the cheapest "smooth" signal. Tabular figures, fixed slots, zero layout jitter [S].
6. **Hero object first [O, ~40/80]**: one large animated object owns the screen (ring, orb, morphing face, candle, orbit cluster, pendulum, skyline, face mesh) — CustomPainter/shader-class in roughly a third of reels. Dense data screens get no ambient motion; hero/voice/success moments do.
7. **Celebration is rationed [O]**: confetti/heart-burst/sparkles only at commit moments (~6/80), never ambient, never on spend.
8. **Sheets are rare and purposeful [O]**: explicit bottom sheets in a small minority (plan choice, profile, medicine, ride tiers); primary flow stays full-screen push/tab/page. Confirmed transition grammar: push, tab, page, interstitial, in-place state flip. Hero/shared-element explicitly confirmed in only 1 reel (labelled); treat Hero as candidate technique [S], not observed habit.
9. **Direct manipulation clusters on hero moments [O]**: scroll-scrub, slider, node graph, body avatar tap, bubbles — continuous/gestural input is rare (~6/80); discrete tap-driven state change dominates (~76/80).
10. **Enumeration reels are the choreography source [O]**: ~7/80 kit showcases label "01/10…10/10" effects (self-drawing logo, liquid underline, 3D cover-flow, heart-burst, glass search, animated tab bar, parallax; 3D page swing, cloud wipe, pendulum/falling cards, photo iris, counter prices; shader orb, orb bloom, card-to-chat, streaming reply; morphing face, spring picker, scrub scale, swipeable word, fluid colour). These named effects are the account's marketed motion vocabulary.

## 2. How elements settle (layout settling system)

- **Fixed geometry, swapping content [O/S]**: values/content swap inside fixed frames — ring centre, featured card, task rows, podium, same icon grid reskinned 6 ways with zero reflow. Layout never jumps when state changes; only fill, number, colour, label move.
- **Hero → stat trio/quad → list [O]**: greeting header, hero number/object, 3–4 stat tiles, then card-stack/list. Progress ring/bar/% is the recurring status atom.
- **One decision per screen, sticky commit [O]**: content scrolls, CTA pins bottom (52–56 [S]); secondary actions quiet.
- **Chips/segmented replace content in place [O, ~18/80]** rather than navigating.
- **Spacing/alignment exact values: ND** in evidence. Apply skill tokens [S]: 16 margin, 8 inside group / 24 between, equal card padding 24, nested radius outer=inner+padding, 48 targets.
- **Mascot/character as state carrier [O, ~10/80]**: face/body morphs with mood/progress — emotion is data, not decoration.

## 3. Animation choreography recipes [S — reconstruction values, tune per app]

| Pattern | Trigger | From → To | Duration / curve [S] | Settle | Exit / reduced-motion |
|---|---|---|---|---|---|
| Screen entry stagger | route push / tab | opacity 0→1, translateY 16→0, order: hero → stats → list → CTA, 40ms stagger | 250–300ms easeOutCubic | no overshoot on text/data | fade only |
| CTA morph payoff | commit tap | label crossfade + icon draw, width fixed | 200ms easeOut; check draw 200ms + 400ms hold | scale 0.96 press → 1.0 | instant label swap |
| Count-up number | value change | old→new, tabular, slot fixed | 300–500ms easeOut | lands exact, no bounce | set final |
| Selection re-skin | chip/card tap | hero colour/face/score interpolate | 250ms easeInOut | selected = border+fill+icon, never colour-only | instant |
| Sheet detent | drag/tap | extent peek→half→full, snap | 300ms easeOutCubic | velocity-aware snap, scrim 40% | fade/slide down |
| Celebration burst | commit success only | particles from CTA/hero, gravity fall | 600–900ms, once | fades out, never loops | check morph only |
| Ambient hero (orb/candle/bubbles) | idle on hero screen | slow loop scale/translate ≤4px | 2–4s easeInOut alternate | pauses off-screen | static |
| Spring picker / peek-&-settle [O named, params S] | scroll/drag release | overshoot ≤6% then settle | spring damping ~20, stiffness ~180 | one overshoot max, never on dense lists | snap |
| Draw-on (logo/route/silhouette) | splash/detail entry | stroke 0→100% | 600–900ms easeInOut | wordmark/content fades after | show complete |
| Scan/progress sweep | analysis running | % 0→100 + ring fill synced | tied to real progress, min 500ms display | score count-up at end | static % text |

Rules: ease-out entrances, never linear (except geo/loop interpolation); interruptible — retarget mid-flight, never queue; exit faster than entry (~70%); nothing moves that the user is reading; every animation has a reduced-motion equivalent.

## 4. Flutter implementation map [S]

- Implicit first: `AnimatedContainer` (selection re-skin, card expand), `AnimatedSwitcher` (CTA label morph, chip content swap — key by state), `AnimatedOpacity/Positioned`, `TweenAnimationBuilder` (count-up, ring, score).
- Explicit when choreographed: `AnimationController` + `Interval` curves for entry stagger (hero 0–0.5, stats 0.2–0.7, list 0.4–1.0 of one 300ms controller); `SpringSimulation`/`ScrollPhysics` for picker peek-&-settle; `PageView` onboarding with scroll-offset interpolation (parallax, 3D swing rotateY ≤10°).
- Hero objects: `CustomPainter` (rings, orbit, skyline, face, candle) isolated in `RepaintBoundary`; shaders only for orb/glass heroes with low-end fallback; particles via painter, capped count, once.
- Sheets: `DraggableScrollableSheet` snap detents; map/camera padding follows extent (see ride-hailing reference).
- State: flow state machine per feature (intent→detail→commit→payoff); return-trip reconciliation = single source of truth, hub reads same state — never animate a number the data doesn't support.
- Semantics: payoff morph announced (`liveRegion` throttled), selection `Semantics(selected, inMutuallyExclusiveGroup)`, ambient/celebration decorative-excluded, 200% text, reduced-motion via `MediaQuery.disableAnimations`.

## 5. Anti-patterns seen / to avoid

- Caption/content mismatch and duplicate captions on different apps (evidence-quality flag; never copy demo copy).
- Same-app reposts decay sharply (166k → 35k → 23.5k plays) — motion novelty is the product; repeating a flow without a new motion idea underperforms.
- Overshoot/spring marketed on kit reels but absent elsewhere — do not spring everything; dense/data surfaces settle flat.
- Ambient motion on data screens, celebration on spend, confirmation screens that navigate away instead of morphing in place — all absent from the successful grammar; keep absent.

## 6. Per-reel evidence appendix

Full per-reel extraction (80 reels: domain, flow, choreography, settling, components, technique, [O]/[S]/ND marks) follows in four parts, ordered by plays descending.

# @zeepalm.labs — Chunk 0 Analysis (Top 20 by Plays, #0–#19)

Source: `/tmp/zeepalm/digest/chunk0.md` read fully (20 reels, plays 183,439 → 9,988).
Plays/likes/comments/dates below are copied from that file.

## Evidence discipline — read this first

- **[O] Observed** = stated in NARRATIVE/DETAIL or present in ON-SCREEN text / caption.
- **[S] Synthesis** = inferred reconstruction: the choreography, spacing, or Flutter
  technique that *would* produce the described flow. **No [S] duration, easing, stagger,
  offset, radius, or padding was observed.** The digest almost never describes timing.
- **Critical limit:** DETAIL duplicates NARRATIVE verbatim in this chunk; there is no
  frame-by-frame description. Only **#11** enumerates its animations by name (10 labeled
  beats). A handful of others name one animated element (confetti #5, animated blobs #7,
  growing chain #8, voice animation #9/#19, candle #13, spiral #14). For the remaining
  reels, entry order / stagger / settle / exit are **not in evidence** and are marked
  "not described [O-absent]" with an [S] recipe beside them — do not cite the recipe
  as what the reel does.
- Presentation format [O]: 18/20 are sustained split-screen — iPhone simulator left,
  Dart/Flutter code right, code pane scrolling to the matching file. Exceptions:
  #11 (dark bokeh stage, code only in first frames, labeled animation showcase) and
  #16 (branded framework intro, then split-screen). 20/20 are code-adjacent showcases
  with a "Comment CODE" CTA in caption or on-screen (except #2, caption empty [O]).

---

## Per-reel analysis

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
- **App/domain [O]:** Travel/stays (Airbnb clone). Highest likes+comments in chunk.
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
  per screen — a repeated convention, see patterns). Rest [S] as #0.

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
- **Animation choreography:** Confetti + green confirmation on reserve tap [O] — one of
  only two explicit celebratory motions in chunk (cf. heart-burst #11). Tab switching,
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
  visual center → Continue bottom. Template consistency is the design [S]. Mission rows:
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
  under map. Ride list mirrors #4 anatomy (option cards, price right, ETA). Tracking =
  ETA headline → driver row (avatar/name/rating) → car/plate → action icon row.
- **Components [O]:** Map, search, shortcut tiles, ride option cards, route summary,
  driver card, action row.
- **Flutter technique [S]:** Stack + bottom panel, ListView options, AnimatedContainer
  selection. No files named [O-absent].


### #11 — Airbnb Travel App UI Kit showcase (10 labeled animations) · 35,375 plays · 189 likes · 120 comments · 2026-12-08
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
     [S] AnimatedPositioned/ custom painter blob stretch-squash between tab rects.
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
  [O-absent]**; bracketed values above are [S] recipes only.
- **Layout settling:** Same anatomy as #1 [O]; showcase framing adds label chips
  ("Self-drawing logo 01/10") over phone [O]. [S]: labels bottom-left, phone centered.
- **Components [O]:** As #1 + heart favorite, glass overlay, animated tab bar.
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
  Tracking mirrors #0/#2 (ETA, map, driver, stepper). Template reuse across food
  reels is itself a finding (see patterns).
- **Components [O]:** Chips, restaurant card, menu rows, favourite toasts, checkout
  bar, map tracking, stepper.
- **Flutter technique [S]:** As #0/#2; SnackBar/overlay toasts. No files named.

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
  No files named [O-absent]. Note: phone number appears on-screen in source; not
  reproduced beyond name here beyond source fidelity — see chunk file.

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
  App layout = #1 anatomy [O].
- **Components [O]:** Framework cards + #1 component set.
- **Flutter technique:** Multi-framework source claim [O on-screen]; app [S] as #1.
- **Signal [O numbers]:** Same app, promo framing → 23.5k plays / 27 likes vs #1's
  166.5k / 3,152. Framing/format, not app content, drives the gap [S interpretation].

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
- **Components [O]:** Swipe cards, price chips, invested marker, morphing CTA.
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

---

## Cross-reel patterns (chunk 0, n=20)

### Format & positioning
| Pattern | Count | Reels |
|---|---|---|
| Split-screen simulator + code pane | 18/20 sustained; 20/20 code-adjacent | all; #11/#16 promo variants |
| "Comment CODE" CTA (caption/on-screen) | 19/20 | all except #2 (empty caption) |
| Clone/redesign of known brand | 11/20 | #0 #1 #3 #4 #5 #10 #11 #12 #15 #16 + #2 clone-like |
| Original-brand concept app | 9/20 | #2 #6 #7 #8 #9 #13 #14 #17 #18 (#19 unnamed) |
| Same app reposted in chunk | Airbnb ×3 (#1 #11 #16), Uber Eats ×2 (#0 #12) | 5/20 reels are repeats |
| File-per-screen naming shown | 8/20 | #1 #2 #3 #4 #5 #13 #14 #19 |

### Domains
Travel/stays **7** (#1 #5 #6 #11 #14 #16 #17) · Food delivery **3** (#0 #2 #12) ·
AI assistant/agent **3 core** (#7 #9 #19) + AI feature in #18 · Rideshare **2** (#4 #10) ·
Paywall **1** (#3) · Gamified onboarding **1** (#8) · Focus timer **1** (#13) ·
Messaging **1** (#15) · Health **1** (#18).

### Flow grammar — the dominant script [O sequences]
1. **Home/list → detail → commit action → payoff state** in ~16/20: tracking (#0 #2
   #10 #12), Reserved/booked (#5 #6 #11), Invested ✓ (#17), Welcome to Premium (#3),
   reservation confirmed (#9), session complete (#13), marked taken (#18), agent
   deployed (#19), chat starting (#7), missions live (#8). The reel always lands on a
   *state change*, rarely ends browsing. Exceptions ending on browse/CTA: #4 (ride
   list), #14 (Relive CTA), #15 (return to chat), #1/#16 (reserve anim + search/tabs).
2. **Onboarding/welcome first** in 8/20 (#4 #6 #7 #8 #14 #15 #17 #18); 4-page (#6) and
   6-page (#8) pagers use identical page template: eyebrow/headline/sub/visual/CTA.
3. **Search as second beat** in 10/20 (#0 #1 #2 #4 #5 #6 #10 #11 #12 #16) — pill/field
   on home, expanding to panel/page with suggested destinations/places + price anchors.
4. **Return-to-home coda** explicitly in #0 #6 #15 #17 (loopable reel structure [S]).

### Component/layout grammar [O content; S spacing]
- **Category chip/tab row** under search/header: 9–10/20 (#0 #1 #2 #5 #6 #11 #12 #15 #16).
- **Price-anchored cards**: listing/destination/ride/plan cards almost always carry
  price + rating/ETA in the card itself (#1 #4 #5 #6 #10 #11 #16 #17; plans #3).
- **Card anatomy** repeats: image top → title → meta line (rating · time · fee) →
  price/badge. Restaurant, stay, destination, ride cards are one template reskinned [S].
- **Sticky bottom action bar** on detail/shop: cart total (#0 #2 #12), price+Reserve
  (#1 #5 #6 #11 #16), Invest (#17), Confirm ride (#10). 10/20.
- **Bottom tab bar** named/shown: 6/20 explicit (#0 #1 #2 #6 #11 #15); animated in #11.
- **Map + tracking panel + driver/courier card + status stepper**: 4/20 (#0 #2 #10 #12);
  map also on ride home #4. Stepper always 3–4 steps, current step highlighted [O labels].
- **Headline-first home**: oversized 2–3 line emotional headline before commerce
  ("Tonight, I'll eat something amazing", "Good food Delivered fast.", "Find your
  perfect stay", "Pick your future.") in 8/20 (#0 #2 #5 #6 #10 #12 #17 #19).
- [S] settling system consistent with all above: 16–20px page padding, 12–20px card
  radius, 8–16px intra-card gaps, section header + "See all →" pattern (#0 #1 #2 #5
  #6 #11 [O text]). Values are reconstruction defaults, **not measurements**.

### Animation grammar — what is actually evidenced
- **Explicitly labeled/named motion is rare**: #11's 10 beats are the only inventory.
  Elsewhere single named motions: confetti confirmation (#5), Reserve animates (#1 #16),
  Book→Reserved (#6), animated blobs (#7), growing chain (#8), voice animation
  (#9 #19), candle burn/extinguish (#13), photo spiral + drag-spin (#14), swipeable
  cards (#17), typing indicator (#18), toasts (#7 #12), sheet opens (#3 #9).
- **Button state morph as payoff** [O]: Reserve→Reserved/booked (#5 #6 #11),
  Invest→Invested ✓ (#17), plus label/state flips Book→confirmed (#9), dose→taken
  (#18), Start→Pause→Complete (#13). 7/20 end or pivot on a morphing CTA.
- **Incrementing totals** as motion substitute [O]: cart count/total steps (#0 #2 #12),
  streak 0→6 (#8), years/places counters (#14), countdown (#13). Number change carries
  the "alive" feeling where element motion is undescribed.
- **Sheet/modal/overlay** [O]: plan sheet #3, My-day sheet #9, search panel/overlay
  #1 #11 #16, model selector #19, attachment menu #15. 7/20.
- **Hero/shared-element**: only #11 labels it [O]. Implied [S] in every card→detail
  push (#0 #1 #2 #5 #6 #12 #16 #17) but **not observed** there.
- **Entry stagger / overshoot / spring / exit**: **0/20 described** in digest. Any
  stagger/spring numbers in a skill built from this chunk are [S] house style, and
  must be labeled as such. [S] defensible defaults: entry fade+rise 12–24dp, 280–420ms
  easeOutCubic, stagger 40–70ms, press scale 0.97, success pop overshoot ~1.05–1.15,
  sheet slide-up 320–450ms. None of these were observed.
- **Celebration particles**: confetti #5, heart-burst #11 — 2/20, both at commit/favorite
  moment, never ambient.

### Flutter technique implied (aggregate)
- [O] File architecture: one file per screen (`home/shop/track`, `welcome/home/search/
  ride/shell`), feature widgets extracted (`hero_carousel`, `plans_sheet`, `candle`,
  `scene_painter`, `voice_view`, `director`, `glyphs`).
- [S] Core toolkit implied by flows: `PageView` (onboarding #6 #8, carousel #1 #11,
  cards #17), `Hero` (#11 [O]; elsewhere [S]), `showModalBottomSheet` (#3 #9),
  `AnimatedContainer/AnimatedSwitcher` (CTA morphs, selection states), `CustomPainter`
  (logo draw, liquid underline, blobs, chain, candle, spiral, confetti, waveform),
  `BackdropFilter` (glass #11 [O label] #15 [S]), `Transform`+`PageController`
  (cover-flow/parallax #11 [O labels]), `ListWheelScrollView` (vault dial #8 [S]),
  `AnimationController` loops (blobs, flame, voice pulse [S]).

### Performance notes (numbers [O]; interpretation [S])
- Top 2 by plays are also top by comments: #0 Uber Eats (183k plays, only 403 likes —
  reach without endorsement [S]) vs #1 Airbnb (166k, 3,152 likes, 1,289 comments —
  strongest engagement). CODE-comment bait works best on travel clone [S].
- Same Airbnb app: #1 166k → #11 labeled-animation showcase 35k → #16 framework promo
  23.5k. Reposting same app decays; promo framing decays most [S].
- Food template ×3 all in top 13 (#0 #2 #12); ride template ×2 mid-pack (#4 #10);
  pure-concept single-screen (#13 candle) and AI chat (#19) sit lowest in chunk
  despite craft — clone-of-known-brand + full commerce flow outdraws concept UI [S].

## What this chunk cannot support (do not claim)
Exact durations, easings, spring parameters, stagger intervals, pixel spacing, font
sizes, or that Hero/stagger exists in any reel except #11's labeled beats. The digest
proves *flow, content, component inventory, and named motion types* — choreography
timing must be authored as [S] house style and labeled accordingly.
# @zeepalm.labs — Chunk 1 Analysis (Reels #20–#39 by plays)

Source: `/tmp/zeepalm/digest/chunk1.md` read in full (20 reels, plays 9,569 → 4,330).
This analysis is built **only** from the digest's CAPTION / NARRATIVE / DETAIL / ON-SCREEN text — not from frame-by-frame video inspection.

**Marking convention**
- **[O]** = observed / explicitly stated in the digest (including on-screen animation labels such as "Spring-in copy 01/10").
- **[S]** = synthesis / inference by this analyst (e.g. the Flutter widget that *would* produce the described effect).
- **[O-absent]** = the digest gives no evidence for that element; absence in the digest is **not** proof of absence in the reel.
- **No duration, curve, or spring parameter is ever presented as observed** unless the digest names it. The digest names *qualities* ("spring", "elastic", "rubber-band", "bounce", "morph", "peek & settle") in the UI-kit reels, but never gives ms values, `Curves.*`, damping, or stiffness. Any such value a downstream skill adopts is a design choice, not a recovered fact.

**Presentation format [O]:** 20/20 reels are a Mac screen recording with an iPhone 17 Pro / 17 Pro Max simulator on the left and Flutter/Dart code in an editor on the right, scrolled in sync with the interaction. 4/20 (#28, #29, #36, #39) additionally cut to floating phone mockups / title cards and enumerate ten named animations ("01 / 10" … "10 / 10") — these four are the only reels where choreography is labelled rather than merely implied. Caption formula is near-constant: "Comment CODE for Code" + superlative ("INSANE / UNREAL / TOO SMOOTH / SO CLEAN / PREMIUM / PURE MAGIC") + hashtags.

**Data-quality flags**
- #34: caption says "Duolingo Redesign" but the described app is "Google Maps – Explore the World" [O]. Treat caption as erroneous/mismatched; analyse the Maps content.
- #36 and #37 both show plays=4402 [O] — possible coincidence or scrape duplication; contents differ, so both are analysed.
- Several file names in ON-SCREEN are OCR-grade (`src_header.dart` vs narrative `arc_header.dart` in #23; "Boja Trip" vs "Baja Trip" in #25; "Cheesy Comander" in #29). File-name-based technique inference is therefore [S], weighted lower.

---

## Per-reel extraction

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
- **Layout settling [O/S]:** Greeting header → full-bleed hero card (eyebrow "SERIES", big title, one-line logline, Play + My List button pair) → section header "Trending Now / See all >" → poster row [O]. Detail inverts to title block → metadata line → action row → tab strip → episode rows [O]. Hierarchy is image-first, text-over-image; spacing values not recoverable [O-absent]. Card anatomy [S]: poster art carries identity; title/meta/actions are overlaid or directly beneath, never in a bordered container.
- **Components [O]:** Hero banner, poster carousel, Play/My List buttons, icon action row (Rate/Like/Not for me/Share), tab strip, episode list rows, profile menu list, bottom tab bar.
- **Flutter technique [S]:** `CustomScrollView`/`ListView` home, horizontal `ListView.builder` or `PageView` for trending, `Navigator.push` detail, `Hero` on poster (candidate only), image `Stack` + gradient scrim for hero text legibility, `TabBar`/`TabBarView` or segmented control for Episodes/Trailers/More.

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
- **Layout [O/S]:** Centred logo splash → left/top-aligned headline + subline → full-width stacked provider buttons → legal microcopy at foot [O]. Welcome screen reduces to headline + single replay action [O]. Very low density; whitespace is the layout device [S].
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
- **Flutter technique [S]:** `PageView` or horizontal `ListView` carousel, `CustomPainter` arc header, reusable `fitness_card` widget, `LinearProgressIndicator`-style custom bars, custom bottom nav (`nav_bar.dart`).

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
- **Flutter technique [S]:** Horizontal/vertical product `ListView`, `AnimatedSwitcher` or colour-tween on garment, chip selection state via `setState`/state management, button state machine (idle → added), possible `Hero` on product image (unconfirmed).

### #25 — Travel/social map (5,963 plays)
- **App/domain [O]:** Travel + social mapping; map centred Ikeja/Lagos with photo pins ("Baja/Boja Trip", "Kriss Pa", "Waterfall"), stats "9 places / 8 cities", Feed of traveller posts. Files: `map_screen.dart`, `map_layer.dart`, `feed_screen.dart`, `post_card.dart`.
- **Screens/flow [O]:** Map (search field, Pins, "Shared with friends") → scroll/pan map → tab switch → Feed (posts by Sarah Ana @sarahana, Kriss Ade @krissade). Bottom tabs: Map, Explore, Gallery, Profile.
- **Choreography:**
  - Trigger [O]: map pan/scroll, tab taps.
  - Entry/stagger, settle/spring, exit, Hero, sheet [O-absent]. Pin tap → detail is not described; pins are presentational in the digest.
  - List/card motion [O]: feed is a post-card list (`post_card.dart`); entrance/scroll motion undescribed. Map layer separation (`map_layer.dart`) implies pins/labels composite over base map [S].
- **Layout [O/S]:** Full-bleed map with floating search + pin cards; stats strip (places/cities); feed switches to conventional social card stack (avatar, name, handle, photo, caption) [O]. Two layout modes: spatial canvas vs. chronological cards, unified by bottom tab bar [S].
- **Components [O]:** Map canvas, photo pins, search field, stat counters, post cards, bottom tab bar.
- **Flutter technique [S]:** Custom-painted or image-based map layer with positioned pin widgets (`Stack` + `Positioned`), `GestureDetector`/pan handling, tab shell with `IndexedStack`, reusable post-card widget. No evidence of a real maps SDK [O-absent].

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
- **Flutter technique [O/S]:** `scene.dart`/`temperature.dart` separation implies custom-painted dotted skyline + tweened gradient (`AnimatedContainer`/colour tween) [S]; picker-driven state change rebuilds scene parameters. Dots = painted points with per-dot variation [S].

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
- **Flutter technique [S]:** `CustomPainter` path-draw (dash/trim), arc sweep painter, staggered `AnimationController` intervals, `Tween<int>` count-up, animated list/filter transition, podium height tween, `BouncingScrollPhysics`/custom overscroll for rubber-band, spring/bounce curve on number change. All parameters are implementer's choice.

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
- **Flutter technique [S]:** Spring simulation/`Curves.elasticOut`-family for copy and press (choice, not observed), `CustomPainter` brush stroke, `PageView` with custom physics/transform for elastic paging, animated dot indicator, cross-fade via `AnimatedOpacity`/`FadeTransition`, parallax floating elements on repeating controllers.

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

---

## Cross-reel patterns (counts over 20 reels)

### Presentation & format
- Simulator-left + code-right split screen: **20/20 [O]**.
- "Comment CODE" CTA in caption: **20/20 [O]** (wording varies slightly).
- Labelled "01/10…10/10" animation enumeration + mockup/title-card ending ("Pure Flutter · every pixel animated"): **4/20** (#28, #29, #36, #39) [O]. These are also the only reels where settle quality is named (spring/elastic/rubber-band/bounce/peek-&-settle) — in the other 16, choreography must be inferred from flow alone.
- Caption/content mismatch: **1/20** (#34).

### Domain mix
- Fitness/health/wellness/nutrition/medication/skincare/habit: **11/20** (#21, #23, #26, #28, #29, #30, #33 focus, #35, #36, #37, #39) [O/S categorisation].
- Media/commerce/travel/maps: **4/20** (#20, #24, #25, #34).
- Productivity/messaging/AI-identity/paywall/weather: **5/20** (#22, #27, #31, #32, #38).
- Redesigns of known products: **4/20** named (Netflix #20, ClickUp #32, Slack #38, Maps-in-fact #34; Pillora #35 also "Redesign") → **5/20** counting #35 [O].

### Flow structure
- Splash or onboarding as the opening beat: **9/20** (#21, #22, #26, #28 splash handover, #29, #30, #31 paywall-as-onboarding, #35, #39) [O].
- Personalised greeting header ("Good Morning Zeepalm/maya/Robert Fox", "Hello Wilson", "Good evening Maya", "Hey Legend"): **6/20** (#20, #23, #30, #35, #36, #37) [O].
- Bottom tab bar / tab shell: **8/20** (#20, #23, #25, #30, #34, #35, #36, #38) [O]; segmented view switchers additionally in #32 (List/Board/Calendar/Gantt) and filters in #28/#36.
- List/card → detail drill-in: **8/20** (#20, #24, #26, #32, #34, #36, #38, + #35 plan) [O].
- Single-screen instrument/scene demos (no navigation): **3/20** (#22, #27, #33) — each bets everything on one animated object (orbit cluster, weather scene, pendulum) [O/S].
- Confirmation micro-state in place of navigation (Added to bag / Saved to your places / Dose taken / +50 XP / comment posted / message+reply / set logged): **7/20** (#24, #26, #30, #32, #34, #35, #38) [O]. The demo always *closes the loop* visibly.
- Search field or filter chips near the top: **8/20** (#25, #27, #28, #29 tags, #32 priority, #34, #35, #36) [O].

### Animation choreography
- Explicitly named spring/elastic/rubber-band/bounce/peek-&-settle: **2/20 reels** (#28: rubber-band pull, numbers bounce; #29: spring-in copy, elastic paging, spring press, peek & settle) [O]. Overshoot-settle is therefore a *marketed* quality of the kit reels, not an observed universal — do not back-port it as fact to the other 18.
- Staged/staggered entrance named: **1/20** (#28 staged entrance), with centre-out reveal also described in #22 (logo → orbiting icons) and spring-in copy in #29 [O]. Stagger is plausibly widespread [S] but only evidenced thrice.
- Count-up / live-changing numerals: **6/20** (#27 temperature cycle, #28 count-up + numbers bounce, #30 timer/reps, #32 progress 60→100%, #33 countdown, #36 live %/score ring) [O]. Numbers are treated as animated objects, not static text.
- Progress ring/bar/chain as hero or supporting element: **8/20** (#23 macro bars, #28 week rings, #30 XP bar, #32 progress, #35 adherence, #36 score ring, #37 kcal totals, #39 chain) [O].
- CustomPainter-class visuals (named files or described painted scenes): **9/20** (#21 morph/moon, #22 cluster, #23 arc header, #27 scene/chart, #28 self-drawing mark/rings, #29 brush underline/backdrops, #33 pendulum/painter, #36 face mesh/laser, #39 dust/chain/dial) [O filenames/labels; painter implementation S]. This is the account's signature technique bet.
- Morph/dissolve transitions named: **3/20** (#21 morph.dart, #29 morphing dots, #39 gold-dust morph) [O].
- Reveal/clip transitions named: **2/20** (#36 circular reveal, #39 dial bloom) [O].
- Draw-on (stroke/path) entrances named: **2/20** (#28 self-drawing mark, #29 brush underline) [O].
- Carousel / horizontal paging: **4/20** explicit (#20 trending, #23 workouts, #24 shirts, #29 elastic paging), gallery paging in #34 [O]. Snap physics never described.
- Hero/shared-element transition: **0/20 confirmed [O-absent]**; candidates in #20, #24, #34, #36 [S]. #28 "splash handover" is the closest named relative. A skill must present Hero use here as a recommendation, not a recovered pattern.
- Bottom sheet/modal: **0/20 confirmed [O-absent]**; possible in #32 create-task, #34 place detail, #37 capture options [S]. Full-screen pushes and tab switches carry every confirmed transition. This is a notable negative: the chunk's grammar is *push, tab, page, interstitial* — not sheets.
- Exit animations: **0/20 described [O-absent]** beyond "returns to home/board". Entrances and in-place state changes get all the choreography budget; exits are cuts/pops in the digest record.
- Ambient/looping motion: **4/20** (#22 orbit loop, #27 scene, #29 living backdrops/floating ingredients, #33 pendulum swing; mascot in #37 possibly) [O].

### Layout settling
- **Hero-number-or-object first:** dominant numeral/object above the fold in **10/20** (#22 cluster, #23 carousel card, #26 giant 6/kcal, #27 temperature, #28 steps, #30 XP/level, #33 pendulum+time, #35 next dose, #36 score, #37 kcal result) [O/S].
- **Card-stack dashboard** (eyebrow label → big value → meta → bar/chips, repeated): **7/20** (#23, #28, #30, #32, #35, #36, #37 diary) [O/S]. No bordered-everything grids; cards separate by fill/spacing (exact radii/spacing unrecoverable [O-absent]).
- **One-message-one-action onboarding page** (eyebrow → headline → one sentence → visual → Continue/Skip): **5/20** (#21, #22, #29, #35, #39; #31 paywall variant) [O].
- **Sticky bottom action** (Continue / Let's go / Add to bag / Start My Transformation / Log set / Get Started): **9/20** (#21, #22, #24, #26, #29, #30, #31, #35, #39) [O/S]. Primary CTA is full-width and bottom-anchored; secondary is Skip/outline/text.
- **Sentence-case, human microcopy** as hierarchy support ("One to go", "A little over. Worth it.", "No drama", "Tap to skip"): **8/20** prominent (#21, #23, #26, #28, #31, #35, #37, #39) [O].
- Dark presentation/theme explicitly: **7/20** (#20, #26 splash, #27, #28, #29, #36, #39) [O]; light/clean dashboards in #23, #32, #35, #37, #38 [O]. Dark = spectacle/kit; light = productivity/utility [S].
- Exact spacing, radius, type sizes: **0/20 recoverable** from the digest [O-absent]. Any token values in a downstream skill are [S] design decisions.

### Components that recur
- Segmented control / filter chips: **6/20** (#28, #29 tags, #32, #34, #35, #36).
- Avatar/name/handle rows (social proof): **5/20** (#25, #28 leaderboard, #32 comments, #35 greeting, #38 messages).
- Streak/chain/XP gamification: **4/20** (#30, #35 12-day streak, #39 chain/coins, #28 rank).
- AI-assistant surface: **3/20** (#22 AI identity, #35 Pillora AI, #37 photo recognition implied).
- Toast/confirmation + timestamp: **3/20** explicit (#24, #34, #35).

### Flutter technique summary [S unless noted]
1. One `AnimationController` per hero object, painted with `CustomPainter` (orbit, pendulum, skyline, mesh, rings, dust) — the chunk's defining move, evidenced by filenames/labels in 9/20.
2. Staggered interval entrances and spring-settle copy/press in kit reels (#28/#29 labels [O]); parameters are implementer's choice.
3. `PageView`/horizontal lists for carousels and onboarding, with morphing dot indicators (#29 [O label]).
4. Tweened numerals and progress (count-up, rings, bars) synchronised with the hero object.
5. Tab shell + pushed detail routes; in-place button/card state machines for confirmation; no evidenced sheet/Hero grammar.
6. Scene-state morphing: one state change tweens gradient + scene + numeral together (#27; #22 cluster; #36 scan states).
7. Gesture-as-input instruments: drag the bob (#33), turn the dial (#39), flick pages (#29), pull with rubber-band (#28).

### Gaps a downstream skill must not paper over
- No durations, curves, spring constants, stagger intervals, spacing, radii, or type sizes are observed anywhere in this chunk.
- Hero/shared-element and bottom-sheet usage are unconfirmed (0/20); exits are undescribed (0/20).
- #36 labels 08–10 and #39 labels 03/07/09 are missing from the digest; #34 caption is wrong; OCR file names are unreliable in places.
- 16/20 reels have no labelled choreography at all — their motion quality ("TOO SMOOTH") is a caption claim, not evidence.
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
# @zeepalm.labs — Chunk 3 Analysis (Reels #60–#79 by plays)

## Evidence discipline

- **[O] Observed** = explicitly stated in `chunk3.md` narrative / on-screen text.
- **[S] Synthesis** = Flutter implementation or motion interpretation implied by the described UI. It is **not** evidence that the reel used that technique.
- The digest contains no frame timings, curves, velocities, or transition recordings. Therefore **no duration or easing below is claimed as observed**. Words such as “smooth,” “falling,” “pendulum,” “swirling,” and “bloom” are used only where the digest itself uses them [O].
- Most reels show an iPhone simulator beside source code [O]. That presentation proves a flow was demonstrated; it does not by itself prove entry stagger, overshoot, Hero use, or exit choreography.
- Several items are not Flutter-source evidence: #63 and #67 show React/JSX (and GSAP in #63) [O]; #62/#73 advertise multiple frameworks [O]; #72/#79 are icon-pack promos [O]. For those, “Flutter technique” means a Flutter equivalent [S].

## Chunk-level shape

- **20 reels**, plays descending from 2,661 (#60) to 234 (#79) [O].
- **Health / care / wellness / fitness / nutrition / mood / journal:** 13/20 — #60, #61, #64, #65, #66, #68, #69, #70, #71, #74, #75, #76, #78 [O].
- **Onboarding / setup / paywall-first flow:** 9/20 — #60, #61 welcome, #64, #68, #70, #71, #73, #75, #78 [O].
- **Dashboard or hub reached/shown:** 8/20 — #60, #61, #64, #66, #67, #69, #71, #76 [O].
- **Simulator + code side-by-side:** 17/20 — all except the more produced kit/promo pieces #70, #72, #79 [O].
- **Explicit on-screen animation labels:** 2/20 — #70 and #77, each enumerating 10 named effects [O]. These are the strongest choreography evidence in the chunk.
- **Repeated product families, not independent designs:** Compass/Care setup #68/#70/#75 (3), Aira #64/#77 (2), Icon Packs #72/#79 (2) [O]. Cross-reel counts must be read with that duplication in mind.

---

## Per-reel extraction

### #60 — HealthQuest gamified fitness (2,661 plays)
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

### #61 — CareCircle family health (2,627)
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

### #62 — Uber Eats redesign, multi-framework (2,557)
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

### #63 — Ember steakhouse, scroll story (2,519)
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

### #64 — Aira Health AI assistant (2,488)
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

### #65 — Journal random-question app (2,429)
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

### #66 — Meal planner / fitness progress (2,375)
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

### #67 — Aurum AI wealth network (2,368)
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

### #68 — Compass Care onboarding, long form (2,354)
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

### #69 — Reforma movement & recovery (2,175)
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

### #70 — Compass Care onboarding UI kit, labeled effects (1,810)
- **App/domain:** Care onboarding kit showcase; same product as #68/#75 but produced as an animation catalogue [O].
- **Screens/flow:** Welcome → medication scan → name entry → family sharing → mental-load question → who-you-care-for → falling appointment cards → parent photo → subscription ($3.19/wk monthly, $1.67/wk yearly in narrative) → “You're officially set up” confetti finish → Zee Palm Labs CTA [O].
- **Animation choreography [O labels]:** “Medication scan” 01/10, “Living compass” 02/10, “3D page swing” 03/10, “Cloud wipe” 05/10 (04 not captured in on-screen excerpt), plus narrative-listed “Pendulum cards,” “Falling cards,” “Photo iris,” “Counter prices,” “Confetti finish” [O].
  - Trigger: step advancement through onboarding [O].
  - Entry order/stagger: effects are sequenced by step number [O]; within-screen stagger not described.
  - From→to: page-to-page via 3D swing and cloud wipe [O as named transitions]; exact axes/paths not described.
  - Settle/overshoot/spring: pendulum/falling imply gravity-like card motion [O label]; overshoot/spring parameters not evidenced.
  - Exit: wipe/swing imply outgoing page treatment [O label]; details not evidenced.
  - Hero/shared: photo iris suggests a circular reveal of the parent photo [O label; S interpretation]; Hero not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: pendulum + falling appointment cards are the chunk's clearest card-motion evidence [O].
- **Layout settling:** Each step settles into the same onboarding scaffold after a distinct transition [S from repeated template + labels]. Counter prices settle on plan amounts [O label]; counting direction/range not described.
- **Components:** Scan frame, compass motif, family rows, question options, appointment cards, photo picker, plan cards, confetti finale [O].
- **Flutter technique implied [S]:** Custom `PageRouteBuilder`/`AnimatedSwitcher` transitions: perspective `Transform` for page swing, `ClipPath` cloud/iris reveals, rotation about a top pivot for pendulum cards, staggered falling cards with per-card delay, price `TweenAnimationBuilder`, confetti particle painter/package. All implementation choices [S]; no duration/easing observed.

### #71 — Nouriva nutrition onboarding loop (1,706)
- **App/domain:** Food/nutrition onboarding, 3 screens looping [O].
- **Screens/flow:** “Good Food, Good You,” floating vegetables around salad bowl → “Healthy choices, made simple,” High Protein/Low Sugar/Rich in Fiber icons swirling above phone mockup → “Nourish Every Day” dashboard (1,800 kcal, 2.5L water, Weekly Goal Achieved) → arrow advances/loops [O].
- **Animation choreography:**
  - Trigger: green arrow click [O]; ambient motion is continuous [O: floating/swirling].
  - Entry/stagger: not evidenced.
  - From→to: hero food scene → benefit icons → dashboard proof [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit/page transition: not described.
  - Hero/shared: bowl/phone/dashboard are successive focal objects [O]; shared element not evidenced.
  - Sheet/modal: none.
  - List/card motion: benefit chips and dashboard cards [O]; entrance motion not evidenced.
- **Layout settling:** Centered illustration, headline, body, next arrow/Skip chrome repeated across pages [O].
- **Components:** Floating food imagery, benefit icon chips, phone mockup, calorie/water/goal cards, page arrow [O].
- **Flutter technique implied [S]:** `PageView` onboarding; ambient float via repeating `AnimationController` + sine offset per item with phase offsets [S]; dashboard cards as static proof panel. Phase/stagger values are synthesis only.

### #72 — Icon Packs promo, style catalogue (1,498)
- **App/domain:** Design-asset marketing, not an app flow [O].
- **Screens/flow:** Animated app icons, “Every style. One standard.” → style systems (Liquid Glass, Sculpted 3D, Machined Metal, Cyber Neon, 16-bit Pixel, Isometric 3D, Neo-Brutalist, Swiss Minimalist) → use-case packs (AI Copilot, Fintech, Crypto, iOS/Android, CarPlay, Travel, Gaming, Wellness) → stats 61 packs/2,928 icons/SVG → icon grid → brand/URL [O].
- **Animation choreography:**
  - Trigger: timed promo sequence [O as fast-paced cycling]; user trigger none.
  - Entry/stagger: styles cycle [O]; per-icon stagger not described.
  - From→to: one visual system → next; catalogue → grid → brand lockup [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: cut/transition style not described.
  - Hero/shared/sheet: none evidenced.
  - List/card motion: icon grids [O]; motion not evidenced beyond “animated app icons” [O].
- **Layout settling:** Big style name + representative icons, then dense grid proof, then centered brand/CTA [O].
- **Components:** Icon tiles, style labels, pack categories, stat blocks, CTA [O].
- **Flutter relevance [S]:** Asset-catalogue pattern only: `GridView` of `SvgPicture`s, theme/style token swap, `AnimatedSwitcher` keyed by style. Do not treat promo editing as app motion evidence.

### #73 — Spotify Premium paywall (1,313 plays)
- **App/domain:** Music subscription paywall clone; multi-framework promo intro [O].
- **Screens/flow:** Framework intro → dark paywall “Go Premium. Enjoy more,” benefit list → tap Go Premium → bottom sheet Choose your plan (Individual $11.99/Duo $16.99/Family $19.99/Student $5.99) → select/confirm → full-screen bright-green Welcome to Premium, animated musical notes, Start listening [O].
- **Animation choreography:**
  - Trigger: Go Premium tap, plan selection, confirm [O].
  - Entry/stagger: benefit rows present [O]; stagger not evidenced.
  - From→to: dark benefit page → plan sheet → green success page [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: sheet dismissal route not described; success replaces flow [O].
  - Hero/shared: none evidenced.
  - Sheet/modal: plan bottom sheet explicitly [O]; drag/dismiss behavior not described.
  - List/card motion: plan option rows [O]; selection motion not described. Musical notes animated on success [O]; path not described.
- **Layout settling:** Paywall settles headline → benefits → dual CTA (Go Premium/View Plans); sheet settles title → 4 plans → Continue with price; success simplifies to message + one CTA [O].
- **Components:** Headphones imagery, benefit rows, plan radio cards, price CTA, success notes [O].
- **Flutter technique implied [S]:** `showModalBottomSheet` with selectable plan state; CTA label price binding; route replacement to success; notes as particle/custom-painter overlay [S].

### #74 — ADHD mood check-in (1,114)
- **App/domain:** Mood tracking, yellow/orange interface [O].
- **Screens/flow:** “How are you feeling right now?” → cycle OKAY → ENERGIZED → OVERWHELMED → FOCUSED → DRAINED, face graphic + color change each time → Add note → type “Three deadlines, skipped lunch” → save/submit → “Logged - drained.” confirmation at bottom [O].
- **Animation choreography:**
  - Trigger: mood taps, Add note, save [O].
  - Entry/stagger: not evidenced.
  - From→to: mood state A→B with face + color + descriptor swap [O]; interpolation vs cut not described.
  - Settle/overshoot/spring: not evidenced.
  - Exit: confirmation appears at bottom [O]; form exit not described.
  - Hero/shared: face is the persistent focal element across states [O]; shared-element transition N/A/not evidenced.
  - Sheet/modal: note entry presented [O]; sheet vs page not specified. Bottom confirmation resembles toast/snackbar [S].
  - List/card motion: mood options [O]; motion not evidenced.
- **Layout settling:** Single-question layout holds still while face/color/copy carry state [O]. [S] This is layout settling by restraint: chrome fixed, expressive element morphs.
- **Components:** Large face graphic, mood label/descriptor, mood selector, note field, save CTA, confirmation bar [O].
- **Flutter technique implied [S]:** `AnimatedSwitcher`/`AnimatedContainer` for color + face swap; face as layered `CustomPainter` paths if morphing [S]; `SnackBar` for logged confirmation [S].

### #75 — Care setup onboarding finale (1,091)
- **App/domain:** Compass/Care setup questionnaire → plan → completion [O].
- **Screens/flow:** Three questions (mental load, finding things, emergency readiness) with Continue/Back → name Alex Rivers → add parents → add Patricia Rivers, Mother, photo/avatar → reminder channels (Push/SMS/Email) → plan choice ($3.24 monthly / $1.91 yearly in narrative; on-screen excerpt truncates) with 30-day trial → “You're officially set up for better care,” benefit list, dashboard CTA [O].
- **Animation choreography:**
  - Trigger: answer selection, Continue/Back, save, plan select [O].
  - Entry/stagger: not evidenced in this reel.
  - From→to: question → question → identity → family → reminders → paywall → success [O].
  - Settle/overshoot/spring: not evidenced. Do not import #70's confetti/counter labels here.
  - Exit: Back affordance evidenced [O]; reverse transition not described.
  - Hero/shared: none evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: answer/plan option cards [O]; motion not evidenced.
- **Layout settling:** Consistent question template: Back, headline, options/fields, Continue [O]. Finale settles into checklist + single CTA [O].
- **Components:** Option cards, text fields, relationship selector, photo placeholder, reminder toggles/rows, plan cards, success checklist [O].
- **Flutter technique implied [S]:** Wizard state machine; selected-option `AnimatedContainer`; validation-gated CTA; success route replacement [S].

### #76 — LULL mood states + slider (1,072)
- **App/domain:** Wellness/mood dashboard with cute animated characters [O].
- **Screens/flow:** Four states cycle: Energy 88, Endurance 46, Balance 76, Sleep Ready 74, each with character + advice copy → cursor drags slider (values later shown 52 Endurance, 87/88 Energy) and taps Today/Home/Insights tabs [O].
- **Animation choreography:**
  - Trigger: slider drag and tab taps [O]; state changes follow slider position [O as sequence].
  - Entry/stagger: not evidenced.
  - From→to: numeric score + label + character + copy change together as slider moves [O].
  - Settle/overshoot/spring: not evidenced; direct manipulation implies value follows finger [O drag], release behavior not described.
  - Exit: none evidenced.
  - Hero/shared: character persists as state carrier [O]; shared element not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: focus-task/metric cards [O]; motion not evidenced.
- **Layout settling:** Score/label/copy/character occupy fixed slots while values swap; bottom tabs Today/Home/Insights [O].
- **Components:** Big score numeral, state label, character illustration, advice copy, slider, task/metric cards, bottom nav [O].
- **Flutter technique implied [S]:** `Slider`/`GestureDetector` bound to state; threshold mapping score→mood; `AnimatedSwitcher` for character/copy; numeral tween only if not directly scrubbed [S]. Key lesson [S]: continuous input → discrete emotional states with hysteresis would avoid flicker at boundaries (not observed).

### #77 — Aira AI Agent Kit, labeled effects (1,036)
- **App/domain:** AI agent chat/voice UI kit, dark/orange gradient [O].
- **Screens/flow:** “What are we building today?” prompt cards → voice listening with shader orb → live transcript of deploy command → orb bloom → model picker (Opus 4.8/Sonnet 4.8/Haiku 4.5) → card-to-chat → smart alerts → voice-to-chat → streaming reply → auto follow-up chip → prompt cards → title/CTA [O].
- **Animation choreography [O labels]:** Shader orb 01/10, Live transcript 02/10, Orb bloom 03/10, Model picker 04/10, Card to chat 05/10, Smart alerts 06/10, Voice to chat 07/10, Streaming reply 08/10, Auto follow-up 09/10, Prompt cards 10/10 [O].
  - Trigger: prompt-card tap, voice input, model selection, alert arrival, reply streaming [O as sequence].
  - Entry order/stagger: catalogue order numbered [O]; within-screen stagger not described. Alerts listed as a stack of 3 [O]; arrival stagger not evidenced.
  - From→to: prompt card → chat thread (“Card to chat”) [O label]; voice orb/transcript → chat message (“Voice to chat”) [O label]; partial → full streamed reply [O].
  - Settle/overshoot/spring: “bloom” implies orb expansion/glow [O label; S interpretation]; spring/overshoot not evidenced.
  - Exit: Close chat affordance [O]; exit motion not described.
  - Hero/shared: Card-to-chat is the chunk's strongest shared-element-like transition [O label; S classification as Hero]. Exact geometry continuity not described.
  - Sheet/modal: model picker presented [O]; sheet/menu/popover form not specified.
  - List/card motion: prompt cards and alert cards [O]; motion beyond labels not described.
- **Layout settling:** Home settles prompt headline + suggestion cards + composer; chat settles transcript/reply + follow-up chip + composer [O]. [S] Composer persistence anchors mode changes.
- **Components:** Shader orb, prompt cards, composer, transcript bubble, model rows, alert cards, streaming text, follow-up chip [O].
- **Flutter technique implied [S]:** Fragment shader (`FragmentProgram`) or `CustomPainter` orb; speech transcript state updates; Hero/`OpenContainer`-style card→chat; token-by-token text reveal; alert insertion via `AnimatedList` [S]. “Pure Flutter, every pixel animated” is the reel's claim [O], not independently verified.

### #78 — Vita health onboarding, bubbles (921)
- **App/domain:** AI health companion onboarding [O]; code files `wabi.dart`, `bubbles.dart` [O].
- **Screens/flow:** “A new era of health is here,” swipe up to enter → liquid-like bubble animation at bottom → “Meet Vita. Your health, understood,” sleep/heart/meds/habits, Continue with Apple/Google → drag central bubble → dozens of colorful translucent bubbles float upward, can be popped/moved [O].
- **Animation choreography:**
  - Trigger: swipe up, central-bubble drag, bubble pop/move interactions [O].
  - Entry/stagger: bubbles release as a group and float up [O]; per-bubble stagger not quantified.
  - From→to: splash text → liquid bubble rise → auth/value screen; central bubble → dispersed floating bubbles [O].
  - Settle/overshoot/spring: liquid-like quality stated [O]; spring parameters/overshoot not evidenced.
  - Exit: splash exits via upward gesture [O]; exact exit transform not described.
  - Hero/shared: central bubble dispersing into many bubbles is a continuity motif [O]; Hero not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: none; particle/bubble field instead [O].
- **Layout settling:** Minimal text + auth CTAs settle over/under the bubble field [O]. [S] Play layer must not block auth taps — hit-testing separation is the implementation risk.
- **Components:** Headline, swipe hint, bubble canvas, value copy, Apple/Google buttons, login link [O].
- **Flutter technique implied [S]:** `CustomPainter` particle system with per-bubble position/velocity/radius/opacity, `Ticker` update, gesture hit-testing for drag/pop; swipe-up via `GestureDetector` velocity/offset threshold [S]. Physics model is synthesis.

### #79 — Icon Packs, one icon six styles (234)
- **App/domain:** Icon asset promo [O].
- **Screens/flow:** One heart icon → six styles (caption: Swiss hairline, 3D clay, neo-brutalist, liquid glass, cyberpunk neon, champagne gold) → folder-path swap `assets/icons/neon/` → gold/swiss/glass/clay/brutalist → 16-icon grid per style → “48 icons in every style, 6 styles, 24×24, SVG + Flutter” → brand/URL [O].
- **Animation choreography:**
  - Trigger: timed promo sequence / path change as narrative device [O].
  - Entry/stagger: grids shown per style [O]; stagger not described.
  - From→to: same icon set re-skinned style→style [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit/transition: not described.
  - Hero/shared: same glyph identity across styles is conceptual continuity [O]; shared-element motion not evidenced.
  - Sheet/modal/list: icon grid only [O].
- **Layout settling:** Fixed grid positions while style tokens change [O grid repeated; S that positions are identical]. This is the promo's argument: layout constant, skin variable.
- **Components:** Heart hero icon, path label, 16-icon grids, spec block, CTA [O].
- **Flutter relevance [S]:** Theme/asset-folder swap, `SvgPicture.asset` with style-prefixed paths, keyed `AnimatedSwitcher` per tile if animated. Lowest plays in chunk (234) [O] — asset-catalogue content underperforms app-flow demos here, though one reel is not a causal test [S].

---

## Cross-reel patterns (counts)

### Flow architecture
- **Onboarding → proof/dashboard:** #60, #64, #70, #71, #75, #78 end or culminate in dashboard/success/auth proof [O] (6). #68 ends mid-setup question [O]; #61 welcome → dashboard [O]. Pattern: promise → personalization → populated result, never ending on an empty form [S].
- **Hub-and-detail with state reconciliation:** #61 (mark dose → home 12/12), #67 (sell → holdings update), #69 (check-in → recovery 89→72) [O] (3 clearest). #62 cart→tracking and #65 add→journal are looser versions [O] (5 total). The satisfying beat is the **return trip showing changed state**, not the detail screen itself [S].
- **Single-screen state toy:** #74 mood face, #76 mood slider, #78 bubbles, #63 scroll story [O] (4). One expressive element carries the whole reel.
- **Catalogue of effects:** #70, #77 numbered 10-effect tours [O] (2); #72/#79 style catalogues [O] (2). Labels make motion legible to developers even without narration [S].

### Triggers
- **Tap CTA / Continue:** near-universal in app demos — #60, #61, #62, #64, #65, #66, #67, #68, #69, #70, #71, #73, #74, #75, #77 [O] (15).
- **Selection that instantly re-skins/re-scores:** #60 quest, #62 category, #64 avatar, #65 depth/mood, #66 date/tab, #67 node, #69 body part, #73 plan, #74 mood, #75 answers, #76 slider, #77 model [O] (12). Selection feedback is content-level (color/face/score/copy), not just a checkmark [S].
- **Direct manipulation beyond tap:** #63 scroll-scrub, #67 node tap-to-focus, #69 avatar tap targets, #76 slider drag, #78 swipe/drag/pop [O] (5). These are the most “alive” demos because input is continuous or spatial [S].
- **Ambient/idle motion explicitly described:** #62 map, #64 listening orb, #71 floating/swirling, #73 musical notes, #77 shader orb, #78 bubbles [O] (6). Ambient motion clusters on hero/voice/success moments, not on dense data screens [S].

### Entry, stagger, settle, exit — evidence limits
- **Explicit stagger:** 0/20 described with order or delay [O absence]. Falling/pendulum cards (#70) and bubble release (#78) imply sequenced items [S], but no stagger is evidenced.
- **Explicit overshoot/spring:** 0/20 [O absence]. “Pendulum,” “falling,” “liquid,” “bloom,” “swirling” name motion qualities [O]; none proves a spring curve.
- **Named page transitions:** #70 3D page swing + cloud wipe [O] (1 reel, 2 transitions). All other page changes are navigation facts without transition description [O].
- **Exit choreography:** almost never described; exceptions are implied by wipe/swing (#70), swipe-up entry (#78), and bottom confirmation (#74) [O]. A skill built from this chunk must not claim exit patterns as observed.
- **Hero/shared element:** 0/20 explicitly evidenced. Strongest candidate: #77 card-to-chat [O label]. Candidates by structure: #61 avatar/med detail, #62 restaurant header, #64 avatar, #67 node→panel [S].

### Sheets, modals, overlays
- **Explicit bottom sheet:** #65 profile sheet, #73 plan sheet [O] (2).
- **Panels/pickers/confirmations of unspecified form:** #67 panels/overlays, #69 saved confirmation, #74 bottom confirmation, #77 model picker [O] (4).
- Pattern [S]: sheets are used for **secondary commitment** (choose plan) or **summary** (profile stats), while primary flow stays full-screen.

### List/card motion
- **Cards as the universal unit:** quest, family, restaurant, menu, dashboard metric, medication, workout, appointment, plan, prompt, alert cards across #60–#77 [O] (at least 15/20).
- **Card motion explicitly named:** only #70 pendulum/falling cards and #77 prompt cards/card-to-chat [O] (2). Elsewhere cards are layout, not evidenced motion.
- **Sticky action bars:** #62 view-cart, #73 sheet Continue, onboarding Continue CTAs #68/#70/#75 [O]. [S] The CTA stays put while cards/content move — layout settling is mostly CTA anchoring.

### Layout settling
- **Fixed chrome, swapping content:** bottom nav #61/#62/#69/#76 [O] (4); onboarding scaffold #68/#70/#71/#75 [O] (4); fixed expressive slot #74/#76 [O] (2); fixed grid, swapping skin #79 [O] (1).
- **Dense dashboard settle:** score + streak/status + list is the recurring final composition — #60, #61, #64, #66, #69, #71 [O] (6).
- **Success simplification:** #70 confetti finale, #73 green welcome, #75 checklist [O] (3) — density drops, one CTA remains. [S] Celebration = subtraction + one ambient effect.

### Components recurring
- Score/percent hero numeral: #60 87, #61 92→100%, #64 87, #66 65%, #69 89→72, #76 88/46/76/74 [O] (6).
- Avatar/character as identity anchor: #60, #61, #64, #68/#70/#75 family, #69 body avatar, #76 characters [O] (8 counting Compass family rows).
- Segmented/tab selector: #60 difficulty, #61 nav, #65 depth, #66 tabs/filters, #67 buy/sell, #76 nav [O] (6).
- Progress bar/ring: #60 quests/XP, #61 adherence, #66 step goal [O] (3 explicit).
- Price/plan cards: #70, #73, #75 [O] (3) — paywall appears inside care onboarding twice, standalone once.

### Flutter technique synthesis [S]
- Default stack implied across chunk: step/wizard state machine + `AnimatedSwitcher` for content swaps; `IndexedStack`/`NavigationBar` for hubs; selectable `AnimatedContainer` cards; `TweenAnimationBuilder` for scores/prices/progress; `showModalBottomSheet` for plan/profile; `CustomPainter`/shader for orb, bubbles, graph, confetti; scroll-offset interpolation for #63-style stories; Hero/`OpenContainer` only where card→detail continuity is designed (#77 pattern).
- **Not evidenced anywhere:** specific durations, easing curves, spring constants, stagger intervals, Hero flights, drag-to-dismiss sheets, list insertion animations. Any skill rule giving numbers for these is synthesis and must be labeled as such.

## Bottom line for the skill

1. **Sell the return trip:** action in detail → visibly reconciled hub (#61/#67/#69) [O pattern].
2. **One expressive carrier per screen:** face, orb, bubbles, avatar, graph, steak [O]; chrome stays fixed [S].
3. **Selection = re-skin:** mood/quest/plan/date changes alter color, copy, score, or imagery immediately [O] (12/20).
4. **Onboarding ends populated:** dashboard/success with real-looking data, never a blank home [O] (6+).
5. **Label the effects** when showcasing a kit (#70/#77) [O] — numbered named transitions are the chunk's most transferable presentation device [S].
6. **Do not over-claim motion physics:** this chunk evidences *what changes* and *what triggers it* far better than *how it eases*. Stagger/spring/exit rules need frame-level evidence from elsewhere [S].
