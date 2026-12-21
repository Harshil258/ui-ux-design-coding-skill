# Hour 4 — New accounts: e-commerce, social/feed, AI chat, maps/delivery

Method (2026-12-21 ~07:52 IST): `account-search` ("ecommerce ux design",
"ui ux mobile app design", "ux design", "ui design inspiration app") +
topic discovery for commerce/social/AI-chat/delivery, then per-account
screening. Deep-studied 8 NEW accounts below (none in hour1–3 list) +
uiux.subash user-flow screened. `media-understanding` on 18 posts,
18 thumbnails saved `../screenshots/hour4-*.jpg` (64KB–1.8MB, via
zeitgeist thumbnail_url), 8 visually read. No 429 encountered.
Follower counts vary by surface (e.g. uxui_faran 9.4k post vs 23.6k MU);
treat as approximate.

Evidence: **[P]** primary (caption / MU / visible screenshot).
**[S]** synthesis — numeric values are standard-practice specs anchored
to the visual, NOT claimed by the source, unless stated. Most sources
are portfolio concepts, not teaching posts: patterns are [P], exact
numbers are [S]. Do not cite numbers as sourced.

## Accounts studied

| Handle | Followers~ | Focus | Posts deep / MU |
|---|---|---|---|
| appbrainy | 169k | Before/after breakdowns: delivery tracking, PlantShop | 2 / 2 |
| teamui_in | 89k | Profile/settings redesign comparisons | 1 / 1 |
| siren.uix | 59k | AI chat (DeepSeek/ChatGPT), delivery, shopping, spacing sheets | 4 / 4 |
| ronasit_ui | 52k | Commerce cart/checkout, AI assistant | 2 / 2 |
| uiux.amina | 31k | A/B card, profile, payment-confidence comparisons | 3 / 3 |
| uiux_kmk | 18k | Checkout variants, bad/good discover feed | 2 / 2 |
| shahinurstk02 | 9k | Full e-commerce + food-delivery flows | 2 / 2 |
| uxui_faran | 9–24k | SocialSky feed + profile concept | 1 / 1 |
| uiux.subash (screened) | 24k | E-commerce user-flow diagram | 1 / 1 |

Rejected/screened out: agency/shopify accounts from search (invints_infotech,
boco.agency etc. — services, not teaching), ui_guru/uiux.plance (stale
contest/repost), mosseri/googlegemini (product announcements, not UI teaching).

---

## A. E-commerce: product, cart, checkout

### A1. Product card = image, name, price, one add action [P pattern / S values]
- **Definition:** Grid card carries only image, short name, price (+strikethrough
  old price), and a single circular "+" add button; ratings/badges/full-width
  "Add to Cart" removed from grid.
- **Why:** AppBrainy PlantShop after: full-width buttons + stars + badges on
  every card made scanning slow; "+" keeps grid scannable, detail page sells.
- **Values:** 2-col grid, gutter 12–16, card radius 16–20, image aspect 1:1–4:3,
  name 15/20 semibold 1 line, price 15 semibold + old 13 muted strikethrough,
  "+" button 36–40 visual / 44 hit area, bottom-right of text block.
- **Example:** "Pilea $24.99 $31.00 [+]" vs before: badge+heart+stars+button.
- **Proof:** `hour4-appbrainy-plantshop-commerce.jpg` before/after [P].

### A2. Category pills beat dropdown filters on home [P/S]
- **Definition:** Replace Category/Price/Size dropdown row with one horizontal
  pill-tab row of user-language categories; selected pill filled.
- **Why:** Dropdowns hide options behind taps and read as admin UI; pills show
  the taxonomy and filter in 1 tap. Advanced filters move to a filter sheet.
- **Values:** Pill height 36–40, padding-x 16, radius full, gap 8, text 14/18
  medium, selected filled accent + white text, unselected surface + 1pt border;
  row bleeds to screen edge, next pill peeks ≥24 to signal scroll.
- **Example:** Indoor (selected) / Outdoor / Succulents / Pet friendly.
- **Proof:** `hour4-appbrainy-plantshop-commerce.jpg` [P]; also
  `hour4-siren-shopping-app.jpg` categories [P].

### A3. Header budget: logo + 2 icon actions max [P/S]
- **Definition:** Commerce home header = wordmark left, search + cart (with
  count badge) right. No hamburger, no wishlist icon in header.
- **Why:** PlantShop before had menu+logo+search+heart+cart = 5 competing
  targets; after keeps the 2 money actions. Wishlist lives in tab bar.
- **Values:** Header height 52–56 + safe area, icon buttons 40–44, badge 16–18
  diameter, count text 10–11 semibold, badge offset top-right −2/−2.
- **Example:** PlantShop after: logo, search circle, cart circle badge "3".
- **Proof:** `hour4-appbrainy-plantshop-commerce.jpg` [P].

### A4. Attribute summary as icon+label+value triplets [P/S]
- **Definition:** Product attributes (care, specs) shown as 3 icon columns:
  icon, muted label, semibold value — not a paragraph.
- **Why:** Paragraph care-tips were skipped; triplets are scannable in <1s and
  comparable across products.
- **Values:** 3 columns max per row, icon 20 in 36 tinted circle, label 12/16
  muted, value 14/18 semibold, card padding 16, radius 16–20.
- **Example:** Water/Weekly · Light/Indirect · Pets/Safe.
- **Proof:** `hour4-appbrainy-plantshop-commerce.jpg` [P].

### A5. Cart row anatomy + sticky total/CTA bar [P/S]
- **Definition:** Cart row: thumbnail, brand eyebrow, name, price (old price
  struck), quantity stepper with delete at qty 1. Sticky bottom bar: total
  (+savings) left, Checkout button right.
- **Why:** Total must never scroll away; stepper-in-row avoids edit screens.
  Ronasit bar pairs $4123.98 + struck $5135.00 with Checkout pill.
- **Values:** Thumb 72–88 square radius 12–16, row padding-y 12–16, stepper
  height 36–40 radius full, −/+ hit 44, qty 15 semibold min-width 24 centered;
  sticky bar padding 16 + safe-area, CTA height 52–56 radius full, total 20/24
  semibold. Discount badge on thumb corner, 11 semibold, radius 6.
- **Example:** SMEG kettle $141.99 (was $150) stepper trash|1|+.
- **Proof:** `hour4-ronasit-commerce-cart-checkout.jpg` left screen [P].

### A6. Checkout order: address → items → payment → total → pay [P/S]
- **Definition:** Single-scroll checkout in that exact order; address card
  tappable with chevron; items as horizontal thumb strip with per-item price;
  payment methods as selectable cards; total row expandable; discount-code
  entry as quiet text row above CTA, never a competing field.
- **Why:** Matches decision order (where → what → how pay → how much);
  thumb strip confirms items without re-listing rows.
- **Values:** Section title 17–18 semibold, gap 24 between sections; address
  icon 44–48 circle, name+phone 15, address 14/20 muted, chevron 20; item
  thumbs 64–72 radius 12 gap 8, price 13 under; payment cards height 72–88,
  radius 16, selected border 2 accent, masked number 13 muted; CTA 56 pill,
  label "Confirm payment" (verb+object, not "Pay" alone when total >$0 shown
  separately — see A7).
- **Example:** Jason Whitmore address → 5 items strip → Mastercard ••••5678
  selected vs PayPal → Total $4123.98 → discount row → Confirm payment.
- **Proof:** `hour4-ronasit-commerce-cart-checkout.jpg` middle [P];
  flow order also `hour4-subash-ecommerce-user-flow.jpg` [P].

### A7. Price breakdown always itemised before Pay [P/S]
- **Definition:** Show Total (n items), Shipping Fee, Discount, Sub Total as
  label/value rows even when $0.00; free shipping stated as $0.00 or "Free".
- **Why:** Hidden fees are the top checkout-abandonment cause; explicit $0.00
  rows prove nothing is hidden. KMK both variants keep identical breakdown.
- **Values:** Row height 28–32, label 14/20, value 14/20 right-aligned tabular
  numbers, divider 1pt before Sub Total, Sub Total 16 semibold; CTA height
  56–64 pill full-width below breakdown, gap 24.
- **Example:** Total (9 items) $1,014.95 / Shipping $0.00 / Discount $0.00 /
  Sub Total $1,014.95 / [Pay].
- **Proof:** `hour4-kmk-checkout-payment-options.jpg` [P]. Flaw to fix: label
  it "Total to pay", and CTA should repeat amount: "Pay $1,014.95" [S].

### A8. Payment-method selector: saved card vs logo row [P/S]
- **Definition:** If a saved card exists, show it as one selectable row
  (brand mark + masked number + chevron/radio). Logo rows (Visa/PayPal/
  Mastercard/Stripe/G Pay) only as "we accept" trust strip, never as the
  selector itself. Section heading must say "Payment", not "Shipping
  Information" (KMK mislabels both variants — anti-pattern).
- **Why:** Logos don't tell the user which instrument will be charged;
  masked saved card does.
- **Values:** Row height 56–64, radius 12–16, brand mark height 20–24,
  masked number 15 tabular, radio 20–22, selected border 2 accent;
  trust strip logos height 20, gap 16, opacity 100% (not grayed).
- **Example:** Left KMK: VISA ••••2143 dropdown (correct pattern, wrong
  heading); Right: logo row under "Shipping Information" (wrong).
- **Proof:** `hour4-kmk-checkout-payment-options.jpg` [P incl. flaw].

### A9. Confirmation = amount + recipient + time + receipt [P]
- **Definition:** Success screen states amount large, who was paid, date/time,
  reference/method, and receipt access; then one Done/Continue CTA.
- **Why:** Amina caption: both confirm, right gives context — amount,
  recipient, date & time, receipt — "small details build confidence".
  Generic "Payment successful" forces users to check bank app.
- **Values:** Check icon 64–72 filled circle, headline 22–24 semibold,
  amount 32–40 bold, detail card radius 16 padding 16, rows label 13 muted /
  value 15 medium, CTA 52–56 pill, receipt link 15 medium below CTA,
  hit area 44.
- **Example:** "Payment complete! $249 sent successfully. Paid to Acme
  Services, Today 12 Aug 2024 · 10:24 AM [Done] View Receipt"; Ronasit:
  Ref Number, Date, Method Mastercard ••••5678, Total Paid, PDF Receipt,
  Continue shopping.
- **Proof:** `hour4-amina-payment-confidence.jpg` [P caption+visual];
  `hour4-ronasit-commerce-cart-checkout.jpg` right [P].

### A10. Full commerce flow completeness checklist [P/S]
- **Definition:** Ship the whole loop, not hero screens: home/categories →
  listing+filter/sort → product detail (variants) → cart → coupon → address
  → payment → success/failure → track → rate/review; account: addresses,
  payment methods, orders, wishlist.
- **Why:** Subash flow diagram + Shahinur walkthrough show gaps (coupon,
  failure branch, tracking) are where real apps lose users.
- **Values:** Each step ≤1 primary CTA; payment failure branch mandatory
  (retry same method / change method / cancel, order preserved);
  guest checkout offered before forced signup [S].
- **Example:** Flow: OTP → delivery address → home → … → Payment Successful?
  → Order Confirmed → Track → Rate.
- **Proof:** `hour4-subash-ecommerce-user-flow.jpg` [P];
  `hour4-shahinur-ecommerce-flow.jpg` [P].

## B. Social / feed / profile

### B1. Feed header: tabs + stories, one scroll axis each [P/S]
- **Definition:** Feed = app bar (logo, notifications w/ dot, avatar),
  horizontal text tabs (All/Trending/Communities/Explore/News), horizontal
  story/highlight cards, then vertical post list.
- **Why:** Tabs segment without leaving feed; stories give return-visit hook
  above the fold.
- **Values:** Tab text 15 medium, selected accent + 2pt underline, tab height
  44, gap 24; story card 96–112 wide, aspect 3:4, radius 16, avatar 36–40
  overlapping bottom-center with 2–3pt surface ring, label 13 below;
  notification dot 8–10 accent on bell.
- **Example:** SocialSky All selected, Add highlight / Jenny Wilson / Devon
  Lane cards peek-cut at right edge.
- **Proof:** `hour4-faran-socialsky-feed.jpg` left [P].

### B2. Post card anatomy [P/S]
- **Definition:** Avatar+name+time row with overflow (•••), text clamped
  2–3 lines + "See more", media (1 large + peek of next / "+More" tile),
  counts row (Likes/Comments/Shares), action row (like/comment/share).
- **Why:** Counts before actions set social proof; clamped text keeps feed
  rhythm; peek tile signals carousel.
- **Values:** Avatar 40–44, name 15 semibold, time 13 muted, body 15/22,
  media radius 16, gap 8, peek width 64–80; counts 13–14 medium gap 16;
  action icons 24, hit 44, gap 20; card padding-x 16, divider 8pt muted band
  or 1pt line between posts.
- **Example:** Jerome Bell 2 min ago, 38 Likes 10 Comments 8 Shares.
- **Proof:** `hour4-faran-socialsky-feed.jpg` [P].

### B3. Profile header: cover, avatar overlap, stats strip, dual CTA [P/S]
- **Definition:** Cover image, avatar overlapping cover bottom-left, name,
  bio ≤2 lines, stats strip (Followers/Following/Posts) in tinted pill,
  Follow (filled) + Message (outlined) equal-width buttons, icon tab row,
  media grid.
- **Why:** Stats strip answers "who is this" in one glance; filled/outlined
  pair makes primary action unambiguous (Amina after: solid Follow vs
  outlined Message; before: both outlined = no hierarchy).
- **Values:** Cover aspect 2:1–2.4:1, avatar 80–96 with 3–4pt surface ring,
  overlap 40–50%; name 20–22 semibold, bio 14/20; stats numbers 16–17
  semibold, labels 12–13 muted, dividers 1pt; buttons height 44–48 radius
  12–full gap 12; grid 2–3 col gutter 8–12 radius 12–16 (masonry only if
  aspect variance is content-driven).
- **Example:** Jacob Jones 637k/928/200, Follow blue + Message outline;
  Sofia Costa after-state same pattern.
- **Proof:** `hour4-faran-socialsky-feed.jpg` right [P];
  `hour4-amina-profile-before-after.jpg` [P].

### B4. Tab bar: labels always, create action centered [P/S]
- **Definition:** 5 tabs with icon+label; center create (+) as filled circle
  raised/flush; active tab accent icon+label.
- **Why:** Amina after adds labels (Home/Search/Bookmarks/Profile) — unlabeled
  icons fail first-time users; center + is the creation affordance.
- **Values:** Bar height 56–64 + safe area, icon 24, label 11–12 medium,
  center button 48–56 circle accent, glyph 24; badge/dot 8 on tab icon.
- **Example:** Home/Search/[+]/Friends/Setting (fix label to "Settings" [S]).
- **Proof:** `hour4-faran-socialsky-feed.jpg` [P];
  `hour4-amina-profile-before-after.jpg` [P].

### B5. Settings grouped by intent, values shown inline [P]
- **Definition:** Group settings Account / Preferences / Support with section
  headers; current value shown right-aligned on row (Theme: Light).
- **Why:** TeamUI after: single 9-item list → 3 groups; users scan group
  first, row second. Inline values prevent open-to-check taps.
- **Values:** Section header 13–14 semibold muted uppercase or title-case,
  padding-top 24 bottom 8; row height 52–56, icon 22–24 in 36 tinted square
  radius 10 (optional), label 16, value 15 muted, chevron 18–20;
  destructive (Log out/Delete) last group, red text.
- **Example:** Account: Manage Profile, Password & Security, Notifications,
  Language; Preferences: Theme (Light)…; Support: Help Center, Contact Us.
- **Proof:** `hour4-teamui-profile-settings.jpg` [P].

### B6. Discover grid: labeled thumbnails, not banner stacks [P/S]
- **Definition:** Discover = section title + "View all", grid of circular/
  rounded thumbnails with label under each; no repeated full-width banners
  with duplicate headings and tiny buttons.
- **Why:** KMK bad UI: red banners, repeated headings, oversized photos,
  small "Explore Now"; good UI: grid + clear labels = scannable.
- **Values:** Thumb 64–80 circle or 1:1 radius 16, label 13–14 medium
  1 line centered/left, grid gap 16, section gap 24, "View all" 14 medium
  accent hit 44.
- **Example:** Beef Burger / BBQ Pizza / Shawarma / Chicken wrap grid.
- **Proof:** `hour4-kmk-bad-good-discover-feed.jpg` [P].

### B7. Scannable card: hero metric first [P]
- **Definition:** Activity/feed card leads with the one number users seek,
  then 2–3 supporting stats in a row; location/context as pill on media.
- **Why:** Amina caption: "Users don't need more information, they need the
  right information first" — faster scanning, less noise, hierarchy.
- **Values:** Hero metric 24–28 bold, supporting label 12 muted / value
  15 semibold, max 3 stats, card radius 16–20 padding 16, media radius 12.
- **Example:** Training Run: "35m 37s" hero, Distance 7km, Pace 5:05/km,
  Achievements 3, location pill on map.
- **Proof:** `hour4-amina-card-scan-faster.jpg` [P caption+visual].

## C. AI chat UI

### C1. AI home: greeting + 3 mode cards + recents + start CTA [P/S]
- **Definition:** Empty/home state = "How can I help you today?" headline,
  mode cards (Talk / Chat / Generate image), Recent queries list, sticky
  "Start new chat" pill with arrow.
- **Why:** Blank chat box gives no capability model; mode cards teach
  modalities, recents resume work in 1 tap.
- **Values:** Headline 24–28 semibold; mode cards radius 24–28, icon 24
  top-left, label 15 medium bottom-left, tall card spans 2 rows (bento),
  gap 12; recent rows icon 36–40 tinted circle + text 15/21 max 2 lines,
  row padding-y 12; CTA height 56–64 pill, arrow in 40 circle right.
- **Example:** Ronasit Talk with bot (tall) / Chat with bot / Generate image
  + 3 recent queries.
- **Proof:** `hour4-ronasit-ai-chatbot.jpg` right [P].

### C2. Chat list: pinned/custom AIs as contact rows [P/S]
- **Definition:** AI home list rows like messaging contacts: avatar/icon,
  name, 1-line capability description, creator "By x", time, unread badge;
  search field + filter chips above; "My Pinned Chats" section.
- **Why:** Siren DeepSeek concept borrows WhatsApp simplicity (caption):
  familiar list pattern lowers AI-app learning cost.
- **Values:** Search height 48–52 radius 16, chips height 36–40 radius full
  gap 8; row avatar 48–56 circle tinted, name 16 semibold, desc 14/19
  1 line ellipsis, creator 12–13 muted, time 12–13 muted top-right,
  badge 18–20 filled count 11 semibold; row padding-y 12, divider inset 72.
- **Example:** DesignSight AI / FlorAI / GoalForge / CrownLogic rows.
- **Proof:** `hour4-siren-deepseek-ai-chat.jpg` left [P].

### C3. New-chat action sheet: 3 described options [P/S]
- **Definition:** "+" opens sheet with icon+title+subtitle options
  (New Chat / New Custom AI / Explore AI) + separate Cancel pill;
  background blurred/dimmed.
- **Why:** Subtitles ("Send a message…", "Create your own custom AI")
  disambiguate creation paths a bare menu can't.
- **Values:** Sheet radius 24–28, margin-x 16, row height 64–72, icon 24,
  title 16 semibold, subtitle 14 muted, dividers inset 56; Cancel height
  52 pill surface, gap 12 below sheet; scrim 40–60% or blur.
- **Example:** Siren DeepSeek sheet over blurred list.
- **Proof:** `hour4-siren-deepseek-ai-chat.jpg` right [P].

### C4. Center primary action in bottom bar [P/S]
- **Definition:** Bottom bar: home icon, wide filled "+ New Chat" pill
  center, chats icon — creation is the dominant target.
- **Why:** New chat is the #1 action; wide pill beats a small FAB for
  discoverability and thumb reach.
- **Values:** Bar height 64–72 + safe area, pill height 48–52, min-width
  160, radius full, icon+label 16 semibold, side icons 24 hit 48.
- **Example:** DeepSeek concept bottom bar.
- **Proof:** `hour4-siren-deepseek-ai-chat.jpg` [P].

### C5. Message actions + structured replies [P/S]
- **Definition:** AI reply supports reactions, Copy, Select Text,
  Regenerate, Like/Dislike; replies structured (headings/lists/links),
  model name shown (e.g. R1).
- **Why:** Users need to reuse/redo output without re-prompting; feedback
  actions train quality. MU lists these explicitly in Siren thread.
- **Values:** Action row icons 20, hit 40–44, gap 4–8, appears under reply
  (not hover-only); body 16/24, heading 17–18 semibold, list indent 20;
  user bubble radius 20, padding 12–16, max-width 80%; AI text full-width
  no bubble [S — common pattern, verify per product].
- **Example:** "Design Research" thread, structured strategy + link.
- **Proof:** `hour4-siren-deepseek-ai-chat.jpg` MU [P];
  `hour4-ronasit-ai-chatbot.jpg` [P].

### C6. Capability/usage transparency: credits, model, upgrade [P/S]
- **Definition:** Show model selector, usage (20/100 Credits), pinned docs,
  and Upgrade prompt in history/sidebar — not interrupting thread.
- **Why:** Siren ChatGPT concept surfaces limits before users hit a wall
  mid-task; pinned docs make context visible.
- **Values:** Usage bar height 6–8 radius full + "20/100" 13 medium;
  model row height 48–52 with chevron; upgrade card radius 16 padding 16,
  CTA 44–48; history rows 52–56, title 15 1-line ellipsis.
- **Example:** New Chat / Think Longer / Deep Research / Create Image /
  pinned Project Brief.docx / Upgrade to PRO.
- **Proof:** `hour4-siren-chatgpt-ai-chat.jpg` MU [P].

### C7. Voice mode: transcript-forward, one big mic [P/S]
- **Definition:** Voice screen: live transcript large, spoken words solid,
  upcoming/uncertain words faded; center mic button 72–80, keyboard +
  close as small side buttons.
- **Why:** Ronasit left screen: text is the interface; fading tail shows
  streaming state without spinner.
- **Values:** Transcript 26–32/36 medium, faded tail opacity 35–45%;
  mic 72–80 filled circle glyph 28, side buttons 44–48 translucent
  circles; title 16 semibold top-center.
- **Example:** "The game is set in a whimsical, colorful world where
  players must solve coding [challenges to progress… faded]".
- **Proof:** `hour4-ronasit-ai-chatbot.jpg` left [P]. Streaming/fade
  timing [S]: fade-in per word 120–200ms, no layout shift.

## D. Maps, location, delivery tracking

### D1. Tracking sheet hierarchy: ETA hero → status → rider → order [P]
- **Definition:** Bottom sheet over map ordered: "Arriving at" label + huge
  time + "Latest arrival by" bound, segmented progress + status sentence,
  rider row with chat/call icon buttons, compact order row + Receipt,
  Cancel as quiet red text.
- **Why:** AppBrainy caption: "Everyone opens it for one answer: when is my
  food here?" Before buried ETA as small text under receipt; after makes
  it the hero. Cancel demoted so it isn't tapped by accident.
- **Values:** Sheet radius top 24–28, padding 20–24; label 14 muted,
  ETA 36–44 bold, bound 14–15 muted; progress segments 4–5, height 4–6,
  gap 6, filled accent; status 15–16 medium; rider avatar 48, name 16
  semibold, meta 13–14 muted (rating · vehicle · plate), icon buttons
  44–48 circles; order thumb 48 radius 12, "2 items · $31.40 · #4821"
  14 muted, Receipt 15 medium accent; Cancel 15 medium red, hit 44.
- **Example:** Arriving at 9:52 PM, latest 10:02 PM, "Marco picked up your
  order and is on the way".
- **Proof:** `hour4-appbrainy-delivery-tracking.jpg` after [P visual+caption].

### D2. Map fills screen; chrome floats [P/S]
- **Definition:** Map is full-bleed background; back/help as floating
  circular buttons; route line + home pin + rider marker on map;
  sheet overlays bottom ~45–55%.
- **Why:** Before: small map strip + long list; after: map context (where
  is rider) visible while sheet answers when/who.
- **Values:** Floating buttons 44–48 surface circles, shadow/elevation
  subtle, margin 16; route stroke 4–6 dark/accent, completed portion
  muted; pins 32–40 with white ring 3; sheet peek states: collapsed
  ETA-only ~180, expanded ~55% height, drag handle 36×4 radius full [S].
- **Example:** AppBrainy after map + sheet; Siren live-tracking map screen.
- **Proof:** `hour4-appbrainy-delivery-tracking.jpg` [P];
  `hour4-siren-delivery-app.jpg` MU [P].

### D3. Status as sentence + progress, not timestamp list [P/S]
- **Definition:** Replace 5-row timestamp checklist with segmented progress
  + one present-tense sentence naming actor and action.
- **Why:** Checklist forces inference ("Out for Delivery 9:36" = ?);
  sentence answers directly. Timestamps move to receipt/detail.
- **Values:** Segments = real states (Placed/Preparing/Picked up/Arriving),
  current segment partial fill animated [S]; sentence 15–16, actor name
  semibold optional.
- **Example:** "Marco picked up your order and is on the way" vs 5 rows.
- **Proof:** `hour4-appbrainy-delivery-tracking.jpg` [P].

### D4. Parcel tracking: ID input + % card + timeline modal [P/S]
- **Definition:** Delivery home: location header, tracking-ID input,
  IN-TRANSIT card with % + delivery date, shipments list, history;
  detail: map + package facts (weight, type, courier) + vertical timeline
  Courier Requested → Delivered.
- **Why:** Siren parcel app: % + date on card answers status without
  opening detail; timeline modal keeps context.
- **Values:** Input height 52–56 radius 16 with scan icon; card radius
  20–24 padding 16–20, % 20–24 bold, progress height 6–8; timeline dot
  10–12, connector 2, label 15 medium + time 13 muted, current dot filled
  accent ring; facts grid 2-col label 12 muted/value 15 semibold.
- **Example:** IN-TRANSIT #FTOP-OTKA24C 55%, delivery 09 Sep 2025;
  timeline Dhaka → Chittagong, 2.50KG.
- **Proof:** `hour4-siren-delivery-app.jpg` MU [P].

### D5. Location header on commerce/delivery home [P/S]
- **Definition:** Home header shows deliver-to location ("New York, USA"
  / street address) tappable, above search/categories.
- **Why:** Availability, fees, ETA all depend on location; showing it
  prevents wrong-address orders.
- **Values:** Pin icon 18–20, label 12 muted "Deliver to", value 15
  semibold + chevron 16, row height 44–48; changing location re-prices
  and shows toast/banner if cart affected [S].
- **Example:** Shahinur food home location + categories + popular items;
  Siren dashboard "23/B Kumapara, Sylhet".
- **Proof:** `hour4-shahinur-food-delivery.jpg` MU [P];
  `hour4-siren-delivery-app.jpg` MU [P].

### D6. Search with history tags (delivery/commerce) [P/S]
- **Definition:** Search screen: field autofocused, recent searches as
  removable chips, popular/trending below; results show rating, time,
  fee, distance on card.
- **Why:** Shahinur flow includes search-history screen; repeat orders are
  the majority in delivery — history = 1-tap reorder path.
- **Values:** Field height 48–52 radius 16/full, chips height 36 radius
  full gap 8 with × 16; result card thumb 72–88 radius 16, name 16
  semibold, meta row 13 muted (★4.9 · 25 min · Free delivery) [S values].
- **Example:** Search history tags screen in Shahinur delivery flow.
- **Proof:** `hour4-shahinur-food-delivery.jpg` MU [P].

---

## Anti-patterns observed (do not copy)
- Heading/section mismatch: payment logos under "Shipping Information"
  (`hour4-kmk-checkout-payment-options.jpg`).
- CTA "Pay" without amount; "Sub Total" label for grand total (KMK).
- Both profile CTAs outlined = no primary (Amina before).
- Unlabeled tab icons (Amina before); "Setting" singular label (Faran).
- ETA as footnote under receipt; cancel as full-width outlined button
  competing with content (AppBrainy before).
- Lorem-ipsum feed text in portfolio concepts — always design with real
  length content (Faran).
- Pastel AI cards with low-contrast labels — check 4.5:1 (Ronasit/Siren).

## Gaps / next
- No primary teaching account for maps gestures (pinch, recenter, cluster),
  AI streaming/citation UI, or checkout address-form validation this hour —
  those remain [S] and need authoritative-source verification.
- Motion: still no video frames from CLI surfaces; sheet drag, progress
  fill, word-fade timings above are [S].
