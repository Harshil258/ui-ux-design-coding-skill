# Before/after redesign — case evidence, recent posts (part 1)

Exact per-post extractions behind `before-after-redesign-system-complete-account.md`. Open when you need a concrete before/after, exact copy/values, an A/B option pair, or the denominator behind a count. [Observed] = caption/visual summary; [Synthesis] = coding across posts. No social links. Values marked "not in source text" were not exposed and must not be reconstructed.

## Newest 25 posts (2026-12-11 to 2026-12-21)

Captions + visual summaries (+ OST/transcript for the one video). Counts derived by coding are [Synthesis], even when the underlying facts are [Observed].

## Corpus counts [Observed format; Synthesis coding]

| Format | Count | Which |
|---|---:|---|
| Before/after redesign carousel (8 slides) | **15** | Ride, Coat size picker, Pizza, Headphones product page, Scooter, Banking, Course, Fashion cart, Transit, Flight extras, Booking confirmation, Returns, Health lab results, Event ticket, Hotel stay |
| Finished-concept showcase carousel (5–6 screens + design-system slide) | **2** | Larkin bakery, Byway travel |
| "A or B?" single-image poll | **7** | Tip preselect, Empty bag, Push-permission timing, Password eye vs confirm, Save vs auto-save, Paywall yearly vs monthly, Infinite scroll vs Load More |
| Video explainer | **1** | Sign-up / onboarding |
| **Total** | **25** | 2026-12-11 → 2026-12-21 in source order (newest first) |

Domain spread [Synthesis]: commerce/checkout 6 (coat, headphones, fashion cart, empty bag, returns, paywall) · mobility/travel/stay 7 (ride, scooter, transit, flight, hotel, ticket, Byway) · food 3 (Larkin, pizza, push-permission food delivery) · money/health/learning/booking 4 (banking, course, booking, health) · account/settings/list mechanics 5 (sign-up, password, tip, notifications settings, job list).

Engagement in source [Observed, no causal claim]: highest is Coat size picker (597 likes / 70 comments), then Fashion cart total (298 / 31), Pizza toppings (203 / 4), Headphones arrival date (152 / 6). All four are state/price-on-control redesigns — noted as correlation only [Synthesis].

---

## Per-post extraction

### Before/after redesigns (15)

#### 1. Ride-hailing — driver-on-the-way
- **Before flaw [Observed]:** meeting point at end of a **10 px grey** "Pickup" line in Trip Details, under map + status + driver card; map pin unnamed. Red "Cancel Ride" button; header "Your driver is on the way!"; driver Daniel.
- **After fixes [Observed, exact]:**
  1. Sheet opens with **"North door, Gate 3"** big, minutes-to-pickup beside it.
  2. Spot named on map over the pin; walking path drawn to it.
  3. Plate first, big, in a plate box — plate **"EK 49127"** — then car colour/model, driver, message + call.
  4. **"Share Trip"** and **"Cancel Ride"** as two calm, equal bottom buttons.
- **Moment framing:** "Outside a busy arena at night, the one thing you need is where to stand."

#### 2. Fashion e-commerce — coat size picker ($189 Belted Trench Coat)
- **Before flaw:** XS + XXL sold out, M has 2, XL has 1 — stated only in a **9 px grey line** under six identical-looking size boxes.
- **After fixes:**
  1. Stock **on each size**: sold-out greyed + "Sold out"; low stock **"Only 2 left"** in orange; picked size in a dark ring.
  2. Name + price as one clean line; fabric/care under it.
  3. Colour shown **by name**; picked swatch ringed.
  4. Page ends with one bar: heart + **"Add to Bag"**.

#### 3. Food delivery — build-your-pizza
- **Before flaw:** topping prices in a **9 px grey footnote** under topping chips; running total in grey under "ADD TO CART".
- **After fixes:**
  1. Every topping its own row: checkbox + price right-aligned, **"+$1.50"** or **"+$2.50"**.
  2. Running total **on the button**: **"Add 1 to Order, $20.99"** (quantity stepper in bottom bar per visual).
  3. Each size with price under it — **$12.99 / $14.99 / $16.99** (visual).
  4. Opens with pizza full-width, then name, price, size in plain text. "Size" required, "Extra Toppings" optional (visual).

#### 4. Electronics e-commerce — headphones product page
- **Before flaw:** arrival **Thursday, Dec 3** stated once inside a **9 px grey** "Shipping & Returns" paragraph under the buttons; "FREE SHIPPING" badge with no date; name in caps over two lines; two caps buttons halfway down.
- **After fixes:**
  1. **"Arrives Thursday, Dec 3"** right under price, in green, + order-by countdown + "Deliver to" line (precedent named: Amazon).
  2. Name in sentence case + one rating line.
  3. Colour named over real swatches, ring on picked; quantity as a pill.
  4. **"Add to Cart"** (outline) + **"Buy Now"** (solid blue) in one flat bottom bar.

#### 5. Micromobility — e-scooter unlock
- **Before flaw:** price in a **9 px grey line** under "Pricing info", bottom of scooter card, below promo banner + map; glowing "SCAN TO RIDE" under it.
- **After fixes:**
  1. Price first in sheet: **"$0.39 a minute"** big, plus **"$1.00 to unlock"**, plus what a 10/20/30-minute ride costs (those three totals **not in source text**).
  2. Scooter as one clean row: battery, range, distance; **"Ring"** as a real button.
  3. Quiet **"Reserve"** paired with one **"Scan to Unlock"** button, no glow.
  4. Ride-pass offer (20% off per visual) as a single row, not a pink gradient banner.

#### 6. Fintech — banking home ("Alder")
- **Before flaw:** opens with gradient credit-card offer + yellow referral strip; available balance after them at **13 px in grey**; eight pale quick-action tiles.
- **After fixes:**
  1. Balance first and biggest: **"$2,418.36"**, account above it, pending under it (precedents named: Monzo, Chase).
  2. Eight tiles → four round buttons: **Send, Pay Bills, Deposit, Transfer** (visual).
  3. Offers moved to their own tab + one quiet row at bottom (**"3 offers for you"** per visual); condensed savings card (visual).
  4. Recent activity as plain rows; **only money coming in in green**.

#### 7. E-learning — course page ("Fresh Pasta at Home with Chef Giulia Romano")
- **Before flaw:** **"31% · 1h 44m left"** in **9 px grey** next to a **3 px bar**; way back in is a tiny "CONTINUE" chip on lesson row five; title on photo.
- **After fixes:**
  1. Leads with **"1 hr 44 min left"**, lessons done, a real progress bar, one **"Resume Lesson 5"** button.
  2. Lesson list marked: green check = done; current lesson in colour with minutes left; download affordance for next lesson.
  3. Title taken off photo, placed under it.
  4. Tab bar one icon style, selected tab easy to spot; "My Courses" → **"Learning"** (visual).

#### 8. Fashion e-commerce — cart / bag total
- **Before flaw:** total behind a folded "Order Summary" in **9 px grey**; delivery date only at checkout; red banner shouting about free shipping the order already has ("YOU QUALIFY FOR FREE SHIPPING!!!" per visual); three blue links + Qty dropdown per item; exposed promo input + APPLY.
- **After fixes:**
  1. Total + delivery date pinned next to Checkout: **"$390.86, arrives Thu, Dec 10"** (precedents named: Shop, Amazon).
  2. Each item a clean row: name, colour, size, price, stepper, **"Save for Later"** (trash icon per visual).
  3. Banner → one green line: free shipping unlocked (**"Free shipping unlocked on orders over $150"** per visual).
  4. Promo folded into one row (**"Add promo code or gift card"** per visual) "so the fashion doesn't send people off hunting for a code" [caption wording].

#### 9. Public transit — nearby departures
- **Before flaw:** clock times in a **10 px grey line** inside each stop card — **"Next: Line 12 at 9:45 AM, 9:57 AM..."** — forcing mental maths; under an all-caps red alert + small map.
- **After fixes:**
  1. Each line with minutes big: **"12 to Hollywood, 4 min"**, then 16 and 28 (visual: list retitled "Stops Near You" → **"Leaving soon"**); stop + walk under the name.
  2. All-caps red alert → one calm tappable row.
  3. Search as a **"Where to?"** field; filters one chip row with clear selected state.
  4. Map fills top of screen; user as blue dot; every stop pin labelled with its number.

#### 10. Airline — trip-extras / flight checkout (JFK→LIS, $412 total per visual)
- **Before flaw:** sells everything at once (orange Comfort+ banner, seat card, protection, priority boarding, meals); bag cost last, in a grey paragraph ending **"Fees apply"** + "View baggage fees" link.
- **After fixes:**
  1. Opens with **"Bags"**: personal item marked **"Included"**, carry-on **$35**, checked bag **$45**, each with a stepper.
  2. Comfort+ banner ("UPGRADE TO COMFORT+ FOR JUST $89!!" per visual) → one row with price + **"Add"** button.
  3. Travel protection (visual: "Add Travel Protection for $29.80") → one line + a switch, not fine-print block.
  4. Total = biggest number in the bar, next to one **"Continue"** pill.

#### 11. Healthcare booking — appointment confirmation ("Medly", Dr. Elena Ruiz)
- **Before flaw:** date/time mid-grey-paragraph under big green check + **"Booking Successful!!"**; eight-row details table that never repeats the time; 20%-off lab-tests promo banner (visual).
- **After fixes:**
  1. Leads with **"You're booked"** + day + time in big type + one **"Add to Calendar"** button directly under.
  2. Eight-row table → three plain rows: doctor; place with **"Directions"**; visit with its price (price value **not in source text**).
  3. Lab-test offer kept as one quiet row with **"Add"**.
  4. Exits plain: **"Done"** at top; **"Reschedule"** + **"Cancel"** side by side; link to all visits.

#### 12. E-commerce returns — shoe-store returns label
- **Before flaw:** celebrates **"$89.00 REFUND PENDING"** in big type, then hides counter essentials: **44 px QR code**, returns code in **9 px grey**, "View QR code" link, deadline buried in a paragraph.
- **After fixes:**
  1. Opens on the code: big QR on white, returns code under it, deadline **"Mon, Dec 14"** in one bold line (precedent named: Amazon returns code).
  2. Progress → three-part bar + one line about the refund.
  3. Nearest **UPS Store** as one row with **"Directions"**; **"Print a Label Instead"** under it.
  4. Shoe as one quiet row instead of a card in caps.

#### 13. Health — lab results (Jordan Lee; collected Nov 28, 2026)
- **Before flaw:** starts with report ID + collection time; says out-of-range values are "marked H or L"; 12-row table; the answer is one small red **"H"** in the last column (LDL cholesterol **131 mg/dL** flagged H).
- **After fixes:**
  1. Leads with the answer: **"11 of 12 in range, one a little high, nothing urgent"** (visual exact: "11 of 12 in range, 1 is a little high. Nothing urgent").
  2. That one result gets its own card: value, range bar / colour scale, doctor's note — LDL labelled **"Borderline high"**, note from Dr. Shah: **"Nothing urgent. Recheck in 3 months"** (visual).
  3. Rest as plain rows with values + way to see all 11.
  4. **"Message"** + full report as two clear rows; **"Share"** at top (visual: "Download PDF").

#### 14. Events — concert ticket ("The Velvet Hours – Night Drive Tour 2026", Riverside Arena, Chicago, Dec 12, 2026)
- **Before flaw:** photo, date, big QR, three buttons — but **Section 112, Row F, Seat 9** inside a **9 px grey** "Ticket Information" paragraph at the very bottom; artist name in caps on top of photo.
- **After fixes:**
  1. Opens with **SECTION / ROW / SEAT** on a solid violet band, "big enough to read on the stairs" (precedent named: Ticketmaster mobile ticket).
  2. Artist name under photo, not caps on it.
  3. Code kept on white, gate + door time under it (values **not in source text**).
  4. **"Add to Apple Wallet"** = the one black button; **"Transfer"** + **"Sell"** side by side under it.

#### 15. Hotel — post-check-in stay screen ("Arden", guest Rafael)
- **Before flaw:** opens with welcome photo ("Welcome back, Rafael!") + gold upgrade banner ("UPGRADE YOUR STAY!!"); room number is row six of a seven-row reservation table at **11 px**; digital key is one of six equal service tiles.
- **After fixes:**
  1. Leads with the key: **"Room 1204" at 60 pt**, floor + room type, one **"Unlock"** button (visual: dark "Checked in" card).
  2. Words off photo; dates + check-out time under it.
  3. Six service tiles → swipeable chips.
  4. Upgrade banner → one quiet row instead of a gold ad.

### Finished-concept showcases (2) — no "before"; the system is the lesson

#### 16. Bakery order-ahead — "Larkin: warm bread, ready on time" (6 screens)
- **Screens [Observed]:** home (what just came out of the oven; greeting "Good morning, Maya"), menu with real pastry photos, item page (Butter Croissant **$4.25**; **"Warm it up"** switch), bag with pickup times (4 items, **$21.23**), order-ready, rewards (**341 points**).
- **Hero mechanic:** pickup card — pick **10:00** and the app states where the bag will be: "warm on shelf B, under your name" ("Maya R."). Ready screen: shelf letter big, three-step tracker, one **"I'm Here"** button.
- **Design system slide:** **Fraunces** titles/prices, **Inter** everything else; five colours named **espresso, crust, caramel, butter, cream** (hex codes on slide, **not in source text**).

#### 17. City-weekend travel — "Byway: your weekend, all planned" (Lisbon, 5 screens)
- **Screens:** explore home with trip dates (**June 12–14**; Tram 28, Belém Tower, Jerónimos Monastery), Belém Tower place page (hours, transit, best photo light), saved places on map, day plan, entry ticket with one big QR.
- **Hero mechanic:** day plan reads top-to-bottom — nata at **9**, monastery at **10** (ticket ready), tower at **12**, lunch at **2**, sunset in Alfama — with transport between every stop (**"6 min walk"** or **"Tram 15E"**) "so nobody opens a second app".
- **Design system slide:** **Bricolage Grotesque** titles, **Inter** everything else; five colours named **ink, Atlantic blue, azulejo blue, tram yellow, limestone** (hex **not in source text**).

### "A or B?" polls (7) — no verdict given in source; both options exact

| # | Domain | A | B | Decision being tested [Synthesis] |
|---|---|---|---|---|
| 18 | Delivery tip | **18% ($4.50)** pre-selected, highlighted black — "Tip picked for you" | 15% / 18% / 20% / Other, none selected — "You pick the tip" (both: "100% of your tip goes to Dani") | Default vs explicit choice; trust line held constant |
| 19 | Empty bag ("Marlow") | Big bag illustration + "Your bag is empty" + "Start Shopping" | Same message + **"Picks for you"**: Ember Slip-On $72, Harbor Boat Shoe $98, Cleo Slingback $110, Rio Wedge $85, each with add button | Dead-end empty state vs merchandised recovery |
| 20 | Push permission ("Munchly") | iOS notification dialog on first open, over home/listings | Same dialog after first order, over order tracking (Luigi's Pizzeria; 214 Elm Street) | Ask before value vs after value |
| 21 | Sign-up password ("fernly") | Email pre-filled, password in plain text with show/hide eye; Create Account / Apple / Google | Masked password + **"Confirm Password"** field, both masked | Visibility toggle vs re-entry confirmation |
| 22 | iOS settings | Toggles (Allow Notifications, Run Reminders, Weekly Summary, Personal Records, Friend Activity, Quiet Hours) + green **"Save Changes"** | Identical screen, no Save button (auto-save implied) | Explicit commit vs instant apply |
| 23 | Paywall ("Grainly PRO") | Yearly picked: "Free for 7 days, then **$59.99/year**" ($4.99/month billed after trial), "Save 37%" tag, **"Start Free Trial"** | Monthly picked: "**$7.99 a month, cancel anytime**", **"Subscribe"** (both list AI Retouch, Remove Objects, 300+ Filters, 4K Export) | Trial+annual framing vs plain monthly + cancel-anytime |
| 24 | Job list | Endless scroll, "Loading more jobs" spinner (6 roles, $118k–$195k) | **"You've seen 20 of 214 jobs"** + progress bar + **"Load More Jobs"** button | Infinite scroll vs counted, user-paced loading |

### Video explainer (1)

#### 25. Onboarding — sign-up
- **Before flaw [Observed]:** seven required fields before seeing the app — Full name, Username, Email, Phone number, Date of birth, Password, Confirm password (+ terms checkbox, marketing opt-in, "CREATE ACCOUNT").
- **Fix, in stated order:**
  1. Ask for **one thing first** (phone number or email, per Airbnb example); other six fields wait for the step that needs them.
  2. **"Continue with Google"** + **"Continue with Apple"** directly under it, full width.
  3. Leave a way out: **"Not now"** / **"Explore first"** ("Just looking? Explore first").
- **Best-example claim:** Duolingo gives a lesson (teaches the word for cat) before asking email/password. Closing line: "One thing to get in. Everything else waits until it's paying rent."


---

## Next 25 posts (2026-12-09 to 2026-12-11)

## Corpus audit — read the denominator first

Observed, 25 entries total:

| Type | Entries | Distinct topics | Notes |
|---|---:|---:|---|
| Before/after redesign carousel, 8 slides each | 6 | 6 | Paywall, cinema, meeting, train, delivery checkout, shoe reviews |
| "A OR B?" image | 5 | 2 | Restaurant reviews repeated 4× identically; sign-in/passkey 1× |
| Trust/social-proof image | 1 | 1 | Trustpilot 4.7 |
| Empty caption, no visual description | 13 | 0 | 12 images + 1 video; nothing extractable |
| **Total** | **25** | **9 distinct** | 12 entries carry any content |

Consequences for every count below:
- Redesign-pattern counts use **n=6 carousels**, not 25.
- A/B counts use **5 entries / 2 distinct questions**; the 4 restaurant duplicates must not be read as 4 independent endorsements of a pattern.
- Empty entries are listed per-post for completeness and excluded from pattern denominators. Why they are empty (slide-level extraction, duplicates, or genuinely blank) is **not stated** — do not infer a design pattern from them.
- Engagement observed: train carousel 1,589 likes / 57 comments is a large outlier; other carousels 37–138 likes. A/B entries 17–69 likes, passkey highest at 69. No causal claim is supported: topic, duplication, and timing are uncontrolled.

## Per-post extraction

### The six redesign carousels — exact before flaw and after fixes

#### P1 — 2026-12-11 carousel, 52 likes — Subscription paywall, photo editor ("Lumora Pro")
- **Before flaw:** Screen contains everything needed, but yearly plan is sold as "$1.15 a week"; button only says "START FREE TRIAL"; real price "$59.99 a year" plus charge date sit in 9 px grey fine print under the button. Six pale feature tiles; gradient button (visual).
- **After, 4 exact fixes:** (1) Headline carries post-trial price + charge date: "Free for 7 days, then $59.99/year. Charged on Dec 7." (2) Each plan = one radio row, full price right-aligned, weekly math demoted to second line. (3) Six feature tiles (AI Retouch, 300+ Filters, Remove Objects, Sky Replace, No Watermark, 4K Export) → two quiet columns of checks. (4) Button = one solid colour (purple, visual) in a flat bar, sentence-case "Start Free Trial"; Restore Purchases / Terms / Privacy as quiet links under it.

#### P13 — 2026-12-11 carousel, 119 likes — Cinema movie page ("Project Hail Mary")
- **Before flaw:** Top half given to trailer, then title, four genre chips, seven-line synopsis. Today's showtimes — the stated reason most people open the page — come last, as 10 px grey chips behind a date dropdown and a theatre dropdown.
- **After, 4 exact fixes:** (1) Today's times as big buttons, grouped by format, IMAX first. (2) Poster + title + rating + length in one row; trailer demoted to one tap on "Watch Trailer". (3) Two dropdowns → theatre as one row with "Change" + a date strip with today picked. (4) Synopsis cut 7 lines → 3 lines, two leads under it.

#### P17 — 2026-12-10 carousel, 37 likes — Calendar meeting invite ("Design Review")
- **Before flaw:** Every detail present, but opens with a green title card; time in 10 px grey with time zone; video link is a long raw URL mid-description, between agenda and dial-in number. Framing: "Three minutes before the call, you are reading a paragraph."
- **After, 4 exact fixes:** (1) Big "Join Video Call" button under "Starts in 3 min", short link + "Join by phone" under it. (2) Lead with title + "Today · 10:15 to 11:00 AM" in plain text. (3) Guests as rows with each answer on the face, not six faces in a pile. (4) Yes / No / Maybe moved into one "Going?" bar at the bottom. Visual also: agenda, attachments, comments consolidated into scannable rows; RSVP buttons neutral.

#### P20 — 2026-12-10 carousel, 1,589 likes — Mobile train ticket
- **Before flaw:** On the station floor, bag in one hand, user needs departure time + platform. Platform exists only in a grey Ticket Details grid under the QR code, as "4 (check boards)" in 10 px type.
- **After, 4 exact fixes:** (1) Ticket opens with departure time + platform, big; platform on a black-and-yellow tile like station boards; "On time · Platform confirmed" under it. (2) Journey as two stops on a line, with coach and seat. (3) QR code kept big; ticket type, price, reference under it. (4) "Add to Apple Wallet" is the one main button (large black, visual); "Journey Info" and "Get Help" as two equal buttons under it. Visual: header renamed "My Ticket" → "Your Ticket".

#### P22 — 2026-12-09 carousel, 138 likes — Food-delivery checkout
- **Before flaw:** Every number present, but the only big one is the $28.40 subtotal. Delivery fee, service fee, tax, tip, and real total $43.28 sit in 9 px grey fine print right above "PLACE ORDER". Orange upsell banner; card/promo as boxes labelled CHANGE / APPLY.
- **After, 4 exact fixes:** (1) Every fee pinned to bottom, one line each, Total bold right above "Place Order" — explicitly "the way Uber Eats and DoorDash do it". (2) Dollar amount under each tip percent: 18% reads as $5.11; selected 18% visually distinct (visual). (3) Orange upsell banner → one quiet row stating the saving: $2.99 on this order. (4) Card + promo code as plain rows with the real Visa mark, instead of boxes with CHANGE / APPLY.

#### P25 — 2026-12-09 carousel, 76 likes — Shoe-store reviews page ("Cloud Runner 2", $129, 4.8)
- **Before flaw:** People read shoe reviews for one thing — will my size fit? Answer exists but sits in a 10 px grey line under the Write a Review button and again in tiny "Fit:" notes at the bottom of each review. Sort box + three filters in three different styles; red "BUY NOW" (visual).
- **After, 4 exact fixes:** (1) Fit first, above the stars: "Runs half a size small" on a small→large scale, with advice to order half a size up. (2) Rating as one calm line with a quiet chart. (3) Sort + filters → one row of chips with a clear selected one (visual chips include "Most Relevant", "Runs Small"). (4) Each review gets a real title and its size + fit as an at-a-glance tag; "Verified buyer" status added (visual). CTA becomes black "Add to Bag" (visual).

### A/B and trust posts

#### P12, P14, P15, P16 — Restaurant reviews A/B, same image 4× (19, 22, 37, 17 likes)
- **Domain:** Review-summary format. No before/after and **no verdict given** — caption only asks "Which one is better, A or B? Answer in the comments."
- **A — Star ratings:** "Nonna Rosa", Carroll Gardens Italian; 4.6 stars from 1,238 reviews, star breakdown, Maya Ross 5 stars, Daniel Kim 3 stars.
- **B — Thumbs up/down:** Same restaurant, same review text/photos; 92% recommend, 1,139 recommendations vs 99 not recommending; Maya Ross "Recommends", Daniel Kim "Doesn't recommend".
- Observed design move: identical layout/content, only the rating primitive changes (5-point scale vs binary + percentage) — a controlled single-variable comparison.

#### P21 — 2026-12-09 image, 69 likes — Sign-in A/B
- **A — "Type a password":** Email + password fields, "Sign In", continue with Apple or Google.
- **B — "Use a passkey":** Password field replaced by prominent "Sign In with Passkey" (Face ID / Touch ID), same Apple/Google alternatives, same background photo.
- Again: no verdict stated; single-variable swap (credential entry method), everything else held constant.

#### P19 — 2026-12-10 image, 0 likes — Client trust proof
- "BRAINY / CLIENT LOVE", large black "4.7" over five black stars, "on Trustpilot", five circular client photos, "Word for word, from the people we worked with", handwritten "Read them all" pointing to a "Trustpilot reviews" button. This is studio marketing, not an app screen.

### Empty entries — no extractable domain, flaw, or fix

P2–P11 (2026-12-11, 10 images), P18 (2026-12-10 image), P23 (2026-12-09 image), P24 (2026-12-09 video): empty caption, no visual description, 0 likes/comments. Counted in the 25; excluded from all pattern denominators.
