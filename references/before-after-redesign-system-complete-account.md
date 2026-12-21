# Before/after redesign system — complete-account study

Evidence: account with 169,191 followers and 3,521 posts at read time; 278 posts fetched (2023-11-14 to 2026-12-21; 127 video, 85 carousel, 66 image), recent 100 + 25 top-liked older posts deep-read via captions and media-understanding (81 of 125 returned narrative summaries; many recent video records returned empty caption/visual and are counted as unusable, never guessed). No thumbnail/video URLs were exposed by the media surfaces, so no new screenshots; anatomy is from caption + visual narrative. [O]=observed in source, [S]=synthesis/reconstruction. Guide only; no social links.

## The one-sentence system [S from 33 redesign carousels]

**The screen already knows the answer the user came for — it is buried in 8–13px grey fine print under a promotion. Redesign = promote that one answer to first/biggest/on-the-control, demote the shout to one quiet row, flatten containers to rows, and end with one verb-first CTA. Invert, don't add.**

## Editorial/redesign formula [O, 33/33 captioned redesigns]

1. Headline names the burial: "Your [screen] hides [the one thing you came for]."
2. Before = a junior's draft; after = the same screen fixed (same content, re-ranked).
3. A concrete physical moment frames priority (arena at night, elevator with bags, dark stairs, returns counter, platform edge) — rank by the user's next physical action, not by business value.
4. Exactly **four changes**, each isolating one component before/after, then full-screen repeat.
5. Close: component file offer + save prompt + studio pitch. (Content-marketing layer; the design lesson is steps 1–4.)

## Diagnosis: answer burial / priority inversion [O]

- The job-critical fact exists but is smallest, greyest, last: post-trial price + charge date under the paywall button; platform as "4 (check boards)"; $43.28 total under a big $28.40 subtotal; fit verdict under Write a Review; Continue Watching last and tiny; delay/new gate under an obsolete time + upgrade banner; the usual coffee order after promos/categories.
- Audit question (extends the variant-picker rule): **"What does this screen know that it makes the user guess, squint for, or tap to reveal?"** List every such fact; each is a burial candidate.
- Burial forms: 9px footnote, folded summary, table row, paragraph, identical tiles, dropdown-hidden options, ALL-CAPS promo banner outranking the answer.

## Fix sequence [O pattern, S ordering]

1. **Promote the one answer** — first, biggest, boldest, or pinned: balance, seat, room number (60pt), minutes left, data *left* (not used), arrival bound, net "You get back $86.40", due dose, platform confirmed. If the answer is a choice state, put it **on the control** (stock on size, +$1.50 on topping row, total on the button).
2. **Attach state to the promoted item**: "Starts in 3 min", "On time · Platform confirmed", "Charged on Dec 7", "11 of 12 in range… Nothing urgent", autopay-on/no-action-needed states. Personal + directional copy ("you lent/borrowed").
3. **Flatten containers**: pale tiles/banners/boxes/face-piles → plain rows with value at right, quiet check columns, one chip row with explicit selected state. Grey is for breakdowns/bounds, never the decision value.
4. **Demote, never delete, the shout**: promos/offers/discovery become "one quiet row"; caps/gradient/glow removed; former hero (trailer, QR, subtotal, stars, weekly math) becomes a row, second line, or one-tap link. Business content survives — ranked below the user's task.
5. **One CTA**: single filled, sentence-case, verb+object ("Resume Lesson 5", "I'm Here", "Add to Apple Wallet", "Place Order"), bottom-anchored; price+date pinned into the commerce bottom bar. Secondaries = quiet links or one calm equal pair (Share = Cancel). **Design the exit**: "Not now / Explore first", "Print a Label Instead", "Save for Later", two-tap cancellation ("People who can leave in two taps trust the app enough to stay" [O]).

## Pricing & trust [O]

- Largest number = amount actually paid, with period + charge date attached; unit math demoted but shown converted ($1.15/week as second line; 18% tip = $5.11; $0.39/min + $1.00 unlock + worked 10/20/30-min examples).
- Price never travels without its condition: "Included" bag, free-shipping as calm green confirmation, "100% of your tip goes to Dani", renewal/end dates, latest-arrival bound.
- Trust via specifics, never adjectives: exact dates, confirmed status, real card mark, Verified buyer, quantified proof with denominators (4.6/1,238; 92% = 1,139 vs 99). Easy exit is a trust feature.
- The expensive/scarce/anxious fact is the most legible thing on screen.

## Copy [O]

Sentence case over caps; specifics over categories ("Arrives Thursday, Dec 3" not "FREE SHIPPING"); relative time when waiting (4 min, 1 hr 44 min left); complete answer sentences that survive a glance; shout copy ("UPGRADE!!!") treated as hierarchy noise. Named precedents (Amazon, Airbnb, Duolingo, Monzo…) used to justify one-answer-first ranking.

## Per-domain answers worth promoting [O examples]

Ride meeting point + plate; size stock; topping price deltas + running total on button; delivery arrival bound; balance/net position; course progress left; next bus; bag fee included; booking time/room/seat/platform; returns label; health result normal-range framing (range bar, not red "H"); paywall post-trial price; cinema showtimes without dropdowns; meeting join + starts-in; train platform confirmed; checkout true total; review fit verdict; streaming continue-watching; flight delay/new gate; coffee usual order; grocery in-cart stepper; sneaker drop time + dead controls removed pre-launch; bill due date + autopay state; split-expense direction.

## Motion & settling [O absence]

No durations/easing/transitions specified anywhere in the corpus — states are designed, transitions are not. Observed interaction fragments only: sheet-over-list with keyboard up, swipeable chips, "+"→stepper morph, static progress. Implementation [S]: promoted answer settles first (no layout shift when it updates — fixed geometry, tabular numbers), state changes morph in place (stepper, CTA label), demoted row never re-expands. Do not attribute motion specs to this account.

## What performs (content layer) [O, selection-biased]

Impossible-demo tutorial (gyroscopic 3D in Figma, 13,977 likes = constraint removal + countable inputs + one secret rule + physical proof) and memes (reach) outperform breakdowns on likes; breakdowns manufacture comments via keyword-for-file CTAs; A/B polls get 10–13% comment-to-like but publish no verdict — never cite them as preference evidence. Dark-mode exact-values carousel (4,257) shows universal pain + hex/contrast numbers + cheat-sheet beats inspiration collections. Motion wins when it proves something (tilt, price feedback), decorative motion floors.

## Anti-patterns in the source itself [O]

Lorem ipsum in mockups, realistic account numbers/addresses, A/B comparisons confounded by extra features, no metrics/fallbacks/loading-empty-error states (0/8 in one chunk), lead-gen comment counts ≠ design validation. Copy the ranking method, not these habits.

## Review checklist [S]

- [ ] One answer named; it is first/biggest or on its control; cover test passes
- [ ] No decision fact in <13px grey, footnote, folded summary, or behind a tap
- [ ] Promo/discovery demoted to quiet row, not deleted, not outranking task
- [ ] Containers flattened to rows; selected state explicit, never color-only
- [ ] Largest price = paid amount + period/date/condition attached
- [ ] One verb+object CTA; exit designed; cancellation ≤2 taps where applicable
- [ ] State sentence attached to promoted item; no-action states explicit
- [ ] Copy specific, sentence case, relative time when waiting
- [ ] Loading/empty/error states designed (source gap — do not inherit)

---
# Appendix: per-chunk extractions (125 posts)



## Chunk 1 of 5
# the account chunk 0 — redesign synthesis (25 posts)

Source: `chunk0.md` only — captions + visual summaries (+ OST/transcript for the one video). No social links reproduced. Exact values/copy below are transcribed from that source; anything not transcribed there (e.g. hex codes said to be on a slide, 10/20/30-minute scooter totals) is marked **not in source text**, never reconstructed.

**Labelling convention**
- **[Observed]** = stated in caption or visual summary.
- **[Synthesis]** = my coding/inference across posts. Counts derived by coding are synthesis, even when the underlying facts are observed.

---

## 1. Corpus counts [Observed format; Synthesis coding]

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

## 2. Per-post extraction

### 2.1 Before/after redesigns (15)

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

### 2.2 Finished-concept showcases (2) — no "before"; the system is the lesson

#### 16. Bakery order-ahead — "Larkin: warm bread, ready on time" (6 screens)
- **Screens [Observed]:** home (what just came out of the oven; greeting "Good morning, Maya"), menu with real pastry photos, item page (Butter Croissant **$4.25**; **"Warm it up"** switch), bag with pickup times (4 items, **$21.23**), order-ready, rewards (**341 points**).
- **Hero mechanic:** pickup card — pick **10:00** and the app states where the bag will be: "warm on shelf B, under your name" ("Maya R."). Ready screen: shelf letter big, three-step tracker, one **"I'm Here"** button.
- **Design system slide:** **Fraunces** titles/prices, **Inter** everything else; five colours named **espresso, crust, caramel, butter, cream** (hex codes on slide, **not in source text**).

#### 17. City-weekend travel — "Byway: your weekend, all planned" (Lisbon, 5 screens)
- **Screens:** explore home with trip dates (**June 12–14**; Tram 28, Belém Tower, Jerónimos Monastery), Belém Tower place page (hours, transit, best photo light), saved places on map, day plan, entry ticket with one big QR.
- **Hero mechanic:** day plan reads top-to-bottom — nata at **9**, monastery at **10** (ticket ready), tower at **12**, lunch at **2**, sunset in Alfama — with transport between every stop (**"6 min walk"** or **"Tram 15E"**) "so nobody opens a second app".
- **Design system slide:** **Bricolage Grotesque** titles, **Inter** everything else; five colours named **ink, Atlantic blue, azulejo blue, tram yellow, limestone** (hex **not in source text**).

### 2.3 "A or B?" polls (7) — no verdict given in source; both options exact

| # | Domain | A | B | Decision being tested [Synthesis] |
|---|---|---|---|---|
| 18 | Delivery tip | **18% ($4.50)** pre-selected, highlighted black — "Tip picked for you" | 15% / 18% / 20% / Other, none selected — "You pick the tip" (both: "100% of your tip goes to Dani") | Default vs explicit choice; trust line held constant |
| 19 | Empty bag ("Marlow") | Big bag illustration + "Your bag is empty" + "Start Shopping" | Same message + **"Picks for you"**: Ember Slip-On $72, Harbor Boat Shoe $98, Cleo Slingback $110, Rio Wedge $85, each with add button | Dead-end empty state vs merchandised recovery |
| 20 | Push permission ("Munchly") | iOS notification dialog on first open, over home/listings | Same dialog after first order, over order tracking (Luigi's Pizzeria; 214 Elm Street) | Ask before value vs after value |
| 21 | Sign-up password ("fernly") | Email pre-filled, password in plain text with show/hide eye; Create Account / Apple / Google | Masked password + **"Confirm Password"** field, both masked | Visibility toggle vs re-entry confirmation |
| 22 | iOS settings | Toggles (Allow Notifications, Run Reminders, Weekly Summary, Personal Records, Friend Activity, Quiet Hours) + green **"Save Changes"** | Identical screen, no Save button (auto-save implied) | Explicit commit vs instant apply |
| 23 | Paywall ("Grainly PRO") | Yearly picked: "Free for 7 days, then **$59.99/year**" ($4.99/month billed after trial), "Save 37%" tag, **"Start Free Trial"** | Monthly picked: "**$7.99 a month, cancel anytime**", **"Subscribe"** (both list AI Retouch, Remove Objects, 300+ Filters, 4K Export) | Trial+annual framing vs plain monthly + cancel-anytime |
| 24 | Job list | Endless scroll, "Loading more jobs" spinner (6 roles, $118k–$195k) | **"You've seen 20 of 214 jobs"** + progress bar + **"Load More Jobs"** button | Infinite scroll vs counted, user-paced loading |

### 2.4 Video explainer (1)

#### 25. Onboarding — sign-up
- **Before flaw [Observed]:** seven required fields before seeing the app — Full name, Username, Email, Phone number, Date of birth, Password, Confirm password (+ terms checkbox, marketing opt-in, "CREATE ACCOUNT").
- **Fix, in stated order:**
  1. Ask for **one thing first** (phone number or email, per Airbnb example); other six fields wait for the step that needs them.
  2. **"Continue with Google"** + **"Continue with Apple"** directly under it, full width.
  3. Leave a way out: **"Not now"** / **"Explore first"** ("Just looking? Explore first").
- **Best-example claim:** Duolingo gives a lesson (teaches the word for cat) before asking email/password. Closing line: "One thing to get in. Everything else waits until it's paying rent."

---

## 3. The recurring redesign method [Synthesis from 15/15 redesigns]

Every redesign caption follows the same rhetorical + design sequence. Counts are coded across the 15 redesigns unless stated.

1. **Name the user's moment and the one question.** Arena at night → where to stand; elevator with bags → which room + how to open it; dark arena stairs → seat; returns counter → code; bus stop → how long; blood work → "am I okay?". Headline formula **"Your X hides/buries Y" in 15/15** (14× "hides", 1× "buries" — banking).
2. **Indict the burial with measurements.** The answer exists but is demoted: explicit small type size in **12/15** (9 px ×8, 10 px ×2, 11 px ×1, 13 px ×1), grey in most, placed in a footnote / paragraph / folded summary / table row 6 of 7 / last column / under a banner. Framing device **15/15**: "a junior's [screen] and the same screen fixed"; "The first draft knows/has it, but…".
3. **Promote the one answer to first / biggest / on-the-control / pinned.** Top-of-sheet/screen lead in **12/15** (ride, headphones, scooter, banking, course, transit, flight-bags, booking, returns, health, ticket, hotel); at-the-control or pinned-bar lead in **3/15** (coat size state, pizza total-on-button, fashion total-next-to-checkout).
4. **Exactly four changes.** "Four changes made the difference" in **15/15**, and the four map consistently [Synthesis]: (a) promote the answer, (b) put state on the control/row, (c) demote the shout (banner/promo/caps), (d) settle the CTA bar / exits.
5. **Demote, never delete, the commercial noise.** Promo/upsell/offers survive as "one quiet row" (scooter pass, booking lab test, hotel upgrade, banking offers = **4/15** verbatim pattern), a tab, or a folded row (promo code). Shouting caps/gradient/glow removed in at least **10/15** (SCAN TO RIDE glow, FREE SHIPPING badge, YOU QUALIFY!!!, UPGRADE TO COMFORT+!!, Booking Successful!!, REFUND PENDING caps card, caps-on-photo ×3, gold UPGRADE YOUR STAY!!, red caps transit alert, CONTINUE chip).
6. **Collapse tables/paragraphs into plain rows.** Eight-row table → 3 rows (booking); 12-row lab table → summary + 1 card + plain rows; seven-row reservation table → key card + dates; paragraph → one bold/green line (returns deadline, free-shipping line, protection line). "Plain rows / one line / one row" language recurs in **≥9/15**.
7. **Borrow a named precedent as proof** in **6/25** posts: Amazon (headphones arrival, fashion total, returns code), Shop (fashion), Monzo + Chase (banking), Ticketmaster (ticket), Airbnb + Duolingo (sign-up). The other 9 redesigns assert without precedent.
8. **Carousel proof structure [Observed in visuals]:** slide 1 full before/after → ~4 component-isolation slides (one per change) → full before/after repeated → final CTA slide. Showcases substitute: screens → hero mechanic → design-system slide (fonts + 5 named colours) → CTA slide. Comment-keyword-for-Figma-file close in **17/17 carousels** (15 redesigns + 2 showcases), always with "every part as a component".
9. **A/B polls isolate one variable** [Synthesis]: identical screen, single difference (preselected tip, save button present/absent, dialog timing), neutral labels under each ("Tip picked for you" / "You pick the tip"). No answer is given in the source — the poll itself is the content.

---

## 4. Pattern catalogue

### 4.1 Hierarchy
- **[Observed]** One datum gets the largest type on the screen: "North door, Gate 3", "$2,418.36", "1 hr 44 min left", "Room 1204" at 60 pt, "4 min", seat band, shelf letter (Larkin), day/time (booking). Secondary context sits directly under/beside it (account above balance + pending under; floor/type under room; walk under line name; gate/doors under QR).
- **[Observed]** Solid colour bands/cards reserve emphasis for the answer only: violet SECTION/ROW/SEAT band, dark hotel "Checked in" card, white QR cards (returns, ticket, Byway), plate box (ride).
- **[Observed]** Text comes off photos: title under photo in course, ticket, hotel (**3/15**) — legibility over hero imagery; pizza keeps full-width hero but name/price/size become plain text under it.
- **[Synthesis]** Hierarchy rule: *rank by the user's next physical action, not by business value* — offers, promos, greetings ("Welcome back, Rafael!", "Good morning, Maya" only in showcase), report IDs and celebration copy all rank below the actionable answer.

### 4.2 State-on-control (state lives where the finger lands)
Strongest, most repeated mechanic. **[Observed] examples:**
- Availability on the size itself: greyed + "Sold out", orange "Only 2 left", dark ring = picked; colour named + ringed swatch (coat; same ring pattern on headphone colours).
- Price on the topping row (+$1.50/+$2.50, checkbox), price under the size, total on the add button (pizza); total + date pinned to Checkout (fashion); total biggest next to Continue (flight).
- Progress state on the row: green check done / current in colour with minutes left / download next (course); three-part progress bar (returns); three-step tracker (Larkin); "20 of 214" + progress bar (jobs B).
- Location state on the map: named pin + drawn walk (ride); numbered stop pins + blue dot (transit); shelf letter + name (Larkin); transport leg between stops (Byway).
- Health state as range bar + "Borderline high" label + doctor note on the result card, not an "H" in a table.
- Selection state made unambiguous: ring (coat/headphones), clear selected chip (transit filters), pill quantity (headphones), stepper (fashion items, flight bags), switch (flight protection, Larkin "Warm it up"), checkbox rows (pizza).
- **[Synthesis] count:** state-on-control is the primary fix in at least **10/15** redesigns and the tested variable in **4/7** A/B polls (tip preselect, password visibility, save/auto-save, paywall picked plan).

### 4.3 CTA structure
- **[Observed]** One primary next-physical-action, verb-first and specific: "Resume Lesson 5", "Scan to Unlock", "Unlock", "I'm Here", "Add to Calendar", "Add to Apple Wallet" (the one black button), "Add 1 to Order, $20.99", "Ring" (as a real button, not a link).
- **[Observed]** Secondary/destructive actions paired calmly and equally, never glowing/red: Share Trip = Cancel Ride; Reschedule = Cancel; Transfer = Sell; quiet Reserve + Scan to Unlock; Add to Cart outline + Buy Now solid in one flat bar; heart + Add to Bag in one bar.
- **[Observed]** Exits are designed, not hidden: "Done" top + all-visits link (booking); "Not now / Explore first" (sign-up); "Print a Label Instead" (returns); "Save for Later" instead of delete-or-buy (fashion).
- **[Observed]** Sticky/pinned bottom bar carries decision + price together in commerce: coat, pizza, headphones, fashion, flight (**5/15**).
- **[Synthesis]** CTA rule: *one loud button maximum; everything else equal-weight, outline, or a row.* The before-state sin is the inverse — glowing SCAN TO RIDE, red Cancel, caps buttons mid-page.

### 4.4 Trust
- **[Observed]** Price/fee honesty before commitment: per-minute + unlock + worked examples (scooter), bag fees first with "Included" stated (flight), topping upcharges pre-tap (pizza), total never behind a fold (fashion).
- **[Observed]** No manufactured urgency: free-shipping banner becomes a calm green confirmation once already earned; promo field folded so users don't leave to hunt codes; protection reduced to one line + switch (opt-in visible, fine print removed); upgrade/offers demoted to quiet rows, not deleted or disguised.
- **[Observed]** Reassurance copy where anxiety peaks: "Nothing urgent" twice on lab results + doctor note + recheck interval; "100% of your tip goes to Dani" held constant across both tip options; "cancel anytime" in paywall B headline; deadline in bold rather than buried (returns).
- **[Observed]** Permission/commitment asked after value: push dialog after first order (B), lesson before email (Duolingo), explore-before-account (sign-up), password eye instead of confirm-field friction (A).
- **[Synthesis]** Trust = *the expensive/scarce/anxious fact is the most legible thing on screen.* Every "hides" headline is framed as a trust failure, not an aesthetic one.

### 4.5 Pricing presentation
- **[Observed]** Unit price + total + worked example together: $0.39/min + $1.00 unlock + 10/20/30-min costs (scooter); size prices $12.99/$14.99/$16.99 + topping deltas + $20.99 on button (pizza); $35/$45 bags + $412 trip total biggest in bar (flight); $390.86 + arrival date at checkout (fashion).
- **[Observed]** Included/free stated explicitly, not as badge hype: personal item "Included"; "Free shipping unlocked on orders over $150" as one green line replacing "FREE SHIPPING" badge with no date (headphones) and the red shout banner (fashion).
- **[Observed]** Scarcity priced in place: "Only 2 left" orange on the size; sold-out greyed rather than selectable-then-rejected.
- **[Observed]** Paywall A/B isolates framing: "$59.99/year, free for 7 days, $4.99/month, Save 37%, Start Free Trial" vs "$7.99 a month, cancel anytime, Subscribe" — same feature list both sides.
- **[Observed]** Showcase pricing is concrete and small-basket realistic: croissant $4.25, bag $21.23, 341 reward points; empty-bag picks $72–$110 with add buttons.
- **[Synthesis]** Never a price without its condition (per what, included in what, arrives when, left how many) — the condition travels with the number onto the same row/button.

### 4.6 Copy
- **[Observed]** Sentence case replaces caps shouting (headphone name, quiet rows); caps survive only as structural labels on the answer band (SECTION/ROW/SEAT).
- **[Observed]** Specifics over categories: "North door, Gate 3" not "Pickup"; "Arrives Thursday, Dec 3" not "FREE SHIPPING"; "12 to Hollywood, 4 min" not clock times; "Shelf B, under your name"; "Room 1204"; colour by name; "Where to?" as search placeholder.
- **[Observed]** Relative time over absolute time where the user is waiting: minutes-to-pickup, 4 min, 1 hr 44 min left, order-by countdown; absolute date kept where planning (Dec 3, Dec 10, Dec 14, June 12–14).
- **[Observed]** Plain-English status sentences: "11 of 12 in range… Nothing urgent", "You're booked", "Your order is ready", "You've seen 20 of 214 jobs", "Warm bread, ready on time", "Your weekend, all planned".
- **[Observed]** Recurring demotion vocabulary: "one quiet row", "one calm row", "plain rows", "one line", "instead of a banner/ad/card in caps".
- **[Synthesis]** Copy does the hierarchy work typography alone can't: the promoted line is a complete answer sentence (what + where/when/how much), so it survives being read at a glance on stairs/at a counter.

### 4.7 Animation & settling — mostly absent [Observed absence]
- **[Observed]** No motion specification anywhere in the 25 posts: no durations, easing, transitions, skeleton/loading states, gesture specs, or element-settling behaviour are described in captions or visual summaries. 24/25 posts are static carousels/images; the one video's transcript/OST gives narration order only, no timing or motion values.
- **[Observed]** Interaction *states* are specified, their *transitions* are not: toggle/switch (Warm it up, protection), checkbox rows, steppers, swipeable service chips (hotel), selected rings/chips, progress bars/trackers, "Loading more jobs" spinner vs Load More button. How any of these animate/settle is **not in source**.
- **[Synthesis]** The carousel itself is the settling device: full screen → isolated component → full screen again lets each change "land" before the next — a presentation rhythm, not a UI motion spec. Any duration/easing values for these patterns would have to come from another source; do not attribute motion numbers to this account based on chunk 0.
- **[Synthesis]** Implied motion posture, if extrapolated (flagged as extrapolation): calm/equal buttons, no glow, demoted banners suggest restrained motion — but this is inference from static hierarchy, not observed evidence.

### 4.8 Visual system (showcases only)
- **[Observed]** Both showcases pair a display serif/grotesque for titles (Fraunces; Bricolage Grotesque) with **Inter** for everything else, and exactly **five named colours** drawn from the domain (espresso/crust/caramel/butter/cream; ink/Atlantic/azulejo/tram/limestone). Hex values are on the slides but **not in source text**.
- **[Synthesis]** Redesigns deliberately use neutral product UI (white/grey, one accent: violet ticket band, blue Buy Now, green confirmations, orange scarcity) so the hierarchy change — not branding — is the visible difference.

---

## 5. Observed vs synthesis — summary

**Directly observed (safe to cite as this account's stated method):**
- "Your X hides Y" + junior's-draft framing + exactly four changes (15/15 redesigns).
- Buried-answer measurements (9–13 px grey, footnote/paragraph/table-row placement).
- Promotion of one answer to first/biggest/on-control/pinned, with exact copy/values in §2.
- Quiet-row demotion of promos; calm equal secondary buttons; one primary verb CTA.
- Named precedents: Amazon, Shop, Monzo, Chase, Ticketmaster, Airbnb, Duolingo.
- Showcase system: display font + Inter + five domain-named colours; hero mechanic = pickup shelf / day-plan transport legs.
- A/B polls present both options with no verdict in source.

**Synthesis (my coding — reuse as hypotheses, not as the account's claims):**
- The 4-change template mapping (promote / state-on-control / demote shout / settle CTA).
- Counts for state-on-control primacy (≥10/15), caps-shout removal (≥10/15), plain-rows language (≥9/15).
- "Rank by next physical action", "one loud button maximum", "price never without its condition", "trust = most legible fact".
- Engagement correlation with state/price-on-control posts.
- Any animation/settling characterisation — source contains **no** motion specs.

**Gaps in source (do not fill from this chunk):** hex codes; scooter 10/20/30-min totals; booking visit price; ticket gate/door-time values; headphone price/rating value; A/B poll outcomes/comments' verdicts; all motion timing/easing; whether "after" screens were ever tested with users.


## Chunk 2 of 5
# the account chunk 1 — analysis

Source: chunk1.md, 25 entries dated 2026-12-09 to 2026-12-11. No links reproduced.
Labels: **Observed** = stated/shown in caption or visual description, with count.
**Synthesis** = reusable rule inferred from those observations; not claimed by the posts.

## 1. Corpus audit — read the denominator first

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

## 2. Per-post extraction

### 2.1 The six redesign carousels — exact before flaw and after fixes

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

### 2.2 A/B and trust posts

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

### 2.3 Empty entries — no extractable domain, flaw, or fix

P2–P11 (2026-12-11, 10 images), P18 (2026-12-10 image), P23 (2026-12-09 image), P24 (2026-12-09 video): empty caption, no visual description, 0 likes/comments. Counted in the 25; excluded from all pattern denominators.

## 3. Recurring method (observed, n=6 carousels unless stated)

The carousel formula is rigidly templated — this is the single strongest signal in the chunk:

1. **Accusation headline, 6/6:** "Your [screen] hides [the one thing the user came for]." (paywall→post-trial cost; cinema→showtimes; meeting→join button; train→platform; checkout→fees; reviews→whether it runs small.)
2. **"Junior's draft vs same screen fixed", 6/6:** framed as a junior's first draft and "the same screen fixed" — same content, re-hierarchised. Explicit in at least 4/6 that the before screen already contains everything needed ("has everything a paywall needs", "has every detail", "has every number on it", "knows the answer").
3. **Named user moment, 6/6:** the job is stated as a concrete situation before any fix — pick a time and buy a ticket; three minutes before the call; station floor, bag in one hand; will my size fit; cost after the trial; fees until the last tap.
4. **Exactly four changes, 6/6:** "Four changes made the difference" verbatim, then four fixes. 24 fixes total across the chunk.
5. **Buried-in-fine-print diagnosis, 6/6:** the critical item is specified by size and colour — 9 px grey (paywall, checkout) or 10 px grey/small (cinema, meeting, train, shoes) — and by position: under the button, last, mid-paragraph, under the QR, above the order button, under Write a Review.
6. **Component isolation, 6/6:** 8 slides; full before/after plus slides isolating one element each (showtimes grid, fit module, QR area, tip selector…). Final slide is always the offer.
7. **Identical closing funnel, 6/6:** "Comment [KEYWORD] and I'll send you the Figma file, both screens with every part as a component" (PAYWALL / CINEMA / MEETING / TRAINS / DELIVERY / SHOES) + "Save it for your next redesign" + studio pitch to DM Brainy for a redesign of the viewer's own app.

Synthesis — the method in one line: **find the one fact/action the user came for, prove it is currently the smallest/greyest/latest element, then promote it to first/biggest/boldest and demote everything else to quiet rows — without adding content.**

## 4. Pattern breakdown by dimension

### 4.1 Hierarchy
Observed:
- **Invert, don't add, 6/6:** the buried item becomes the opening/headline element (price in paywall headline; showtimes as big buttons; Join button under countdown; time+platform open the ticket; fees pinned with bold Total; fit above the stars).
- **Demote the former hero, 5/6 explicitly:** trailer top-half → one-tap row; green title card → plain title text; QR-first → code kept big but after time/platform; $28.40 subtotal → itemised lines under a bold total; stars → below the fit verdict. Paywall equivalent: weekly math demoted to second line.
- **Compress identity into one row, 3/6:** poster+title+rating+length (cinema); title+plain time (meeting); two stops on one line (train).
- **Tiles/boxes/banners → quiet rows, checks, or chips, 6/6:** feature tiles→check columns; dropdowns→row + date strip; face pile→guest rows; details grid→status card/timeline; upsell banner + CHANGE/APPLY boxes→plain rows; sort box + 3 filter styles→one chip row.
- **One visual system per control group, 4/6 explicitly:** one chip style with clear selected (shoes), two equal secondary buttons (train), one radio-row format per plan (paywall), neutral Yes/No/Maybe in one bar (meeting).

Synthesis: hierarchy is expressed almost entirely through **order + size + weight + colour saturation** (big/bold/black vs small/grey/quiet), not through new components or decoration. "Quiet" is their word for de-emphasised: quiet columns, quiet links, quiet row, quiet chart (4/6 use the word).

### 4.2 State
Observed:
- **Live status line attached to the promoted item, 4/6:** "Starts in 3 min" (meeting), "On time · Platform confirmed" (train), today picked in date strip (cinema), "Charged on Dec 7" (paywall).
- **Selected state made explicit, 4/6:** radio plan rows (paywall), today selected (cinema), selected 18% tip distinct (checkout), clear selected chip (shoes).
- **Per-person / per-item state on the item itself, 2/6:** each guest's answer on their face/row (meeting); size+fit tag and Verified buyer on each review (shoes).
- **Uncertainty removed from copy, 2/6:** "4 (check boards)" → "Platform confirmed"; raw long URL → short link.
- No loading, empty, error, offline, or disabled states appear in any of the 6 redesigns or 2 A/B topics. Observed count: **0/8**. Any state-system rule beyond selected/confirmed/countdown is synthesis, not evidence.

### 4.3 CTA
Observed:
- **One dominant primary action, 5/6 named + 1 equivalent:** solid flat-bar trial button (paywall), big Join Video Call (meeting), "the one main button" Add to Apple Wallet (train), Place Order under bold Total (checkout), black Add to Bag (shoes, visual); cinema's equivalent is the grid of big showtime buttons as the primary tap target.
- **Primary pinned or bottom-anchored, 4/6:** paywall flat bar, meeting Going? bottom bar, checkout fees+Total pinned above Place Order, train wallet button with secondaries under it.
- **Secondaries demoted to quiet links / equal plain buttons / single row, 6/6:** Restore/Terms/Privacy links; Watch Trailer + theatre Change; Join by phone; Journey Info + Get Help equal pair; card/promo plain rows; Write a Review no longer sits above the fit answer.
- **ALL-CAPS shouting removed, 3/6 visible:** START FREE TRIAL → Start Free Trial; PLACE ORDER → Place Order; BUY NOW → Add to Bag. CHANGE/APPLY box labels also removed (checkout).
- **CTA label states the real action/object, 4/6:** Join Video Call (not a URL), Add to Apple Wallet, Add to Bag, Watch Trailer.

Synthesis: one filled, full-width, sentence-case verb+object button; everything else is a text link, plain row, or equal-weight outline pair. Never two competing filled buttons.

### 4.4 Trust
Observed:
- **Price honesty as trust, 2/6 core:** post-trial price + charge date in headline (paywall); all fees + real total before the tap (checkout). Both frames accuse the before design of hiding cost.
- **Verifiable specifics over claims, 5/6:** exact charge date, confirmed platform, real Visa mark, Verified buyer, named leads/guests with answers. The one exception pattern is the standalone Trustpilot post (4.7, five stars, five faces, "word for word").
- **Escape hatches kept visible but quiet, 2/6:** Restore Purchases/Terms/Privacy under paywall CTA; Get Help as equal secondary on ticket.
- **Social proof quantified with denominator, 3 entries:** 4.6 from 1,238 reviews; 92% from 1,139 vs 99; 4.7 on Trustpilot. Percentages never appear without counts in the A/B post.
- No privacy, security, guarantee, refund, or accessibility claims in the redesigns: 0/6. Passkey A/B implies biometric trust (Face ID/Touch ID) but states no claim.

### 4.5 Pricing
Observed (pricing is central in 2/6, present in 4/6):
- **Full price first, unit math second, 2/2 pricing screens:** $59.99/year headline, $1.15/week as second line; $43.28 total bold, fees itemised one per line. The before sin in both is leading with the flattering partial number ($1.15/week; $28.40 subtotal).
- **Convert percentages to money at the point of choice, 1/6 but explicit:** 18% tip shown as $5.11 under the percent.
- **Savings stated as an exact amount on this order, 1/6:** quiet row "saves $2.99 on this order" replaces orange banner.
- **Price/reference demoted when not the job, 2/6:** ticket type/price/reference under the QR (train); $129 shoe price present but fit verdict outranks it (shoes).
- **Benchmark named once:** checkout pinning justified by "the way Uber Eats and DoorDash do it" — the only competitor citation in 6 carousels.

Synthesis: never let a partial, per-week, or pre-fee number be the largest number on a money screen; the largest number is what the user will actually pay, with the date/conditions attached.

### 4.6 Copy
Observed:
- **Plain-sentence headlines with exact values, 6/6:** "Free for 7 days, then $59.99/year. Charged on Dec 7."; "Today · 10:15 to 11:00 AM"; "Runs half a size small"; "On time · Platform confirmed".
- **Advice attached to the verdict, 2/6:** order half a size up; platform confirmed (no need to check boards).
- **Raw technical strings removed, 2/6:** long video URL → short link + Join by phone; "(check boards)" hedge deleted.
- **Sentence case over caps, 3/6 visible** (see CTA); captions themselves are short declarative sentences, one fix per sentence, concrete nouns and numbers, no adjectives like "seamless/delightful" in the fix lists.
- **Repeated caption skeleton, 6/6:** accusation → junior/fixed framing → user moment → "Four changes made the difference" → four fixes → keyword/Figma → save → studio DM pitch.

### 4.7 Motion
Observed: **none.** 0/6 carousels and 0/2 A/B topics mention animation, transition, gesture, haptics, or timing; all evidence is static before/after frames. The only temporal elements are content states ("Starts in 3 min", charge date, showtimes), not interface motion. Any motion rule attributed to this account from this chunk would be invented — flag as a gap, not a pattern.

## 5. Synthesis — reusable recipe (inferred, not stated)

1. Name the single job of the screen as a user moment ("bag in one hand", "3 min before the call"). If you cannot, the screen has no hierarchy to fix yet.
2. Audit for the buried critical: search the draft for the job-critical fact/action rendered smallest, greyest, latest, or behind a dropdown/paragraph. In this chunk it was 9–10 px grey in 6/6.
3. Promote it to position 1 at display size/weight; attach its status (confirmed / starts in / charged on / today) directly under it.
4. Demote the previous hero (trailer, title card, QR, subtotal, stars, weekly math) to a row, second line, or one-tap link — keep it, shrink it.
5. Flatten containers: tiles, banners, boxes, piles, and mixed control styles become quiet rows, check columns, or one chip row with an unmistakable selected state.
6. One filled sentence-case verb+object CTA, bottom-anchored where the decision is made; secondaries as quiet links or one equal pair; legal/help visible but quiet.
7. On money screens, largest number = amount actually paid, full period and charge date attached; percentages always paired with their currency value.
8. Copy pass: replace caps, raw URLs, hedges, and partial numbers with a plain sentence containing the exact value and the next action.

Limits of this synthesis: derived from 6 templated marketing carousels + 2 A/B prompts; no motion, accessibility (contrast/target-size numbers), error/empty/loading states, dark mode, or measured outcome data are present in the chunk. A/B posts pose questions without verdicts, so no preference (stars vs thumbs, password vs passkey) can be attributed to the account from this material.


## Chunk 3 of 5
# the account chunk 2 analysis

## Scope and evidence quality

**Observed**

- Records analysed: **25**.
- Records with both a caption and a visual description: **5/25 (20%)**.
- Records with an empty caption, no visual description, and `likes=0 comments=0`: **20/25 (80%)**.
- Record types overall: **13 video, 9 image, 3 carousel**.
- Substantive records by type: **3 carousel, 2 image, 0 video**.
- Empty records by type: **13 video, 7 image, 0 carousel**.
- Dates represented: **2026-12-07: 13 records; 2026-12-08: 12 records**.
- Substantive records by date: **2026-12-07: 2; 2026-12-08: 3**.

**Interpretation limit:** the 20 empty records cannot support any domain, flaw, fix, format, or performance conclusion. Their zero like/comment fields are treated here as missing extraction data, not proof that the posts received no engagement. All pattern counts below therefore use the **5 substantive posts** as the denominator unless another denominator is stated. This chunk is too sparse and format-biased—especially because every video record is empty—to generalise about the whole account.

## Per-post extraction

### Substantive posts: 5

| # | Date / type / engagement in extract | Domain and screen | Flaw or decision presented | Fixes or alternatives |
|---|---|---|---|---|
| 1 | 2026-12-08, image, 124 likes, 10 comments | Podcast app; primary navigation for Home, New, Library, and Search | No flaw or verdict is stated. The post asks viewers to choose between two navigation patterns. Option B also contains Downloads, Settings, and an account section, so the comparison is not perfectly content-identical. | **A:** persistent bottom tab bar with Home, New, Library, Search. **B:** side menu containing those four destinations plus Downloads, Settings, and account access. |
| 2 | 2026-12-08, carousel, 140 likes, 12 comments | Streaming app; home screen | Continue Watching—the content viewers are already halfway through—is placed last, below a large hero and Trending Now. Its cards are small, progress is only a 2 px red line, and titles are 8 px. The header uses a caps text menu; the featured title has three equal caps buttons and nine facts; Trending Now has no explicit order. | 1. Move Continue Watching first; use wide cards, a play button, progress on the artwork, and episode plus minutes remaining. 2. Reduce the header to logo, cast, and search; replace the caps menu with Shows, Movies, and Categories chips. 3. Give the featured show one white **Play** button and a grey **My List** secondary action. 4. Convert Trending Now into a Top 10 with large outlined rank numbers. |
| 12 | 2026-12-08, carousel, 157 likes, 7 comments | Airline app; flight-status/details screen | The flight is delayed by 1 hour 25 minutes and its gate has changed, but the obsolete 10:05 AM departure remains large while the new time and gate are in a 10 px grey paragraph at the bottom, below an upgrade banner and six information tiles. Related actions are separated from the information they affect. | 1. State **“Delayed 1h 25m”** first in plain language, then show the new departure prominently with gate, terminal, boarding time, and Boarding Pass action. 2. Show new route times in orange and strike through old times. 3. Replace tiles and mismatched buttons with information-action rows: Seat/Change and Bags/Track. 4. Keep the upgrade offer, but demote it to one quiet row. |
| 13 | 2026-12-07, image, 141 likes, 10 comments | Habit app; create-habit flow | No flaw or verdict is stated. The same habit form and settings are shown in two containers, isolating presentation pattern as the decision. | **A:** full-screen form with name, icon/colour, repeat days, reminder, and Add Habit. **B:** the same form as a bottom sheet over the dimmed Today screen. |
| 14 | 2026-12-07, carousel, 1,505 likes, 195 comments | Coffee-ordering app; home screen | The user's usual drink is the last card above the tab bar, after a holiday banner, rewards strip, five category circles, and four featured items, and its Reorder button is small. Rewards and pickup-store information are weakly expressed; the pickup address is full-length 10 px grey text. | 1. Put **Your usual** first with drink, size, price, pickup time, and one large Reorder button. 2. Turn rewards into a number plus progress bar showing distance to the next free drink. 3. Keep the holiday offer as one clean card with copy, drink, and Order Now. 4. Reduce pickup store to one row with a Change action. |

### Empty records: 20

For each record below, **domain: unknown; flaw: unknown; fixes: unknown**. The extract contains only the date, media type, and zero-valued engagement fields.

| # | Date | Type |
|---|---|---|
| 3 | 2026-12-08 | video |
| 4 | 2026-12-08 | video |
| 5 | 2026-12-08 | image |
| 6 | 2026-12-08 | image |
| 7 | 2026-12-08 | image |
| 8 | 2026-12-08 | image |
| 9 | 2026-12-08 | image |
| 10 | 2026-12-08 | video |
| 11 | 2026-12-08 | video |
| 15 | 2026-12-07 | image |
| 16 | 2026-12-07 | video |
| 17 | 2026-12-07 | video |
| 18 | 2026-12-07 | video |
| 19 | 2026-12-07 | video |
| 20 | 2026-12-07 | video |
| 21 | 2026-12-07 | video |
| 22 | 2026-12-07 | video |
| 23 | 2026-12-07 | video |
| 24 | 2026-12-07 | video |
| 25 | 2026-12-07 | image |

## Recurring formats

### Observed counts

- **Before/after redesign carousel: 3/5 substantive posts.**
- **“A or B?” pattern-choice image: 2/5 substantive posts.**
- Side-by-side phone comparisons appear in **5/5** substantive posts: before/after in the carousels and A/B in the images.
- A stated winner or rationale appears in **0/2** A/B posts in the extract.
- The A/B caption formula—“Which one is better, A or B?” followed by “Answer in the comments.”—appears in **2/2** A/B posts.
- The A/B visuals carry an `@the account` watermark in **2/2** cases.
- Each redesign carousel has **8 slides: 3/3**.
- Each redesign combines component-level before/after comparisons, full-screen before/after views, and a final call-to-action slide: **3/3**, although the exact slide order varies.
- Each redesign caption uses a direct second-person problem hook: **3/3**.
  - Streaming: the app “buries” Continue Watching.
  - Flight: the app “hides” the delay.
  - Coffee: the app “makes people scroll for their usual.”
- Each redesign caption frames the before state as a junior's draft and the after state as the same screen fixed: **3/3**.
- Each redesign caption says “Four changes made the difference”: **3/3**.
- Each redesign offers a Figma file in exchange for a domain-specific comment keyword: **3/3** (BINGE, AIRLINE, COFFEE).
- Each redesign says both screens are included with every part as a component: **3/3**.
- Each redesign includes a save prompt and a studio-services direct-message call to action: **3/3**.
- A named external benchmark is invoked in only **1/3** redesigns: Netflix and Max for Continue Watching. It should not be treated as a universal part of the method from this chunk.

### Synthesis

The chunk shows two complementary teaching devices:

1. **Redesign carousel = authoritative diagnosis.** It names one costly hierarchy failure, decomposes the screen into four repairs, then proves the result at full-screen scale.
2. **A/B image = participatory judgment.** It withholds the answer and asks the audience to supply the reasoning in comments.

The redesign format teaches a method; the A/B format elicits preference and discussion. That functional distinction is an inference from the captions and structures, not a stated account strategy.

## Recurring flaw pattern

### Observed counts across the 3 redesigns

- **Highest-value information or task is buried: 3/3.**
  - In-progress shows are last.
  - The delay and new gate are at the bottom in small grey text.
  - The usual coffee order is last.
- **Lower-priority discovery, promotion, or stale information receives earlier or louder placement: 3/3.**
  - Hero and Trending Now precede Continue Watching.
  - The obsolete departure time and upgrade banner dominate the flight update.
  - Holiday promotion, rewards, categories, and featured items precede the usual order.
- **Critical text or action is explicitly small: 3/3.**
  - 8 px streaming titles and a 2 px progress line.
  - 10 px grey flight-update paragraph.
  - Small coffee Reorder button and 10 px grey pickup address.
- **State or progress is hard to read at a glance: 3/3.**
  - Viewing progress is nearly invisible.
  - Delay/gate change is not the headline state.
  - Rewards progress is a text strip rather than a visual measure.
- **Competing or mismatched actions weaken the primary action: 2/3 explicitly.**
  - Three equal featured-show buttons.
  - Three mismatched flight buttons separated from related information.
  - Coffee has a small primary Reorder action, but the caption does not describe equal competing buttons in the same way.
- **Information is separated from its relevant action or context: 3/3.**
  - Continue Watching lacks immediately legible episode/time/play context.
  - Seat and bags are separated from Change and Track.
  - Pickup location is presented as an address rather than a store row with Change.

### Synthesis: the central diagnosis

The repeated flaw is **priority inversion**: the screen is ordered by promotional or catalogue logic rather than by the user's immediate intent, urgency, or repeat behaviour.

The three examples cover three forms of priority:

- **Resume intent:** “Let me continue what I started” (streaming).
- **Urgent changed state:** “Tell me what changed and what I must do now” (flight).
- **Repeat intent:** “Let me repeat my usual action with minimum effort” (coffee).

A reusable audit question follows: **What is the user most likely trying to resume, learn, or repeat on this screen, and is that the first and clearest thing shown?** This is synthesis, not a quotation or an explicitly stated rule in the posts.

## Recurring fix pattern

### Observed counts across the 3 redesigns

- **Promote the primary task/state to first position and larger scale: 3/3.**
  - Continue Watching first with wide cards.
  - Delay and new departure first.
  - Your usual first with a large Reorder button.
- **Create one dominant action and demote secondary actions: 3/3.**
  - White Play over grey My List.
  - Boarding Pass grouped with the urgent trip summary; Seat/Change and Bags/Track become row actions.
  - One large Reorder button for the usual drink.
- **Retain secondary commercial/discovery content but reduce its visual weight: 3/3.**
  - The featured streaming title remains, with fewer facts and clearer action hierarchy.
  - The flight upgrade remains as a quiet row.
  - The holiday coffee offer remains as one clean card.
- **Replace dense text, tiles, or menus with scannable structures: 3/3.**
  - Category chips and ranked Top 10.
  - Struck-through old times, highlighted new times, and information-action rows.
  - Rewards progress bar and one-row pickup selector.
- **Pair information with the context or action needed to use it: 3/3.**
  - Show artwork + progress + episode + minutes left + play.
  - Seat + Change; bags + Track; delay + new gate/time + boarding pass.
  - Drink + size + price + pickup time + Reorder; store + Change.
- **Make progress/state visual rather than merely textual: 3/3.**
  - Progress bar on artwork.
  - Plain-language delay headline plus old/new time treatment.
  - Rewards number plus progress bar.
- **Use concrete measurements and positions to substantiate the critique: 3/3.**
  - Examples include 2 px, 8 px, 10 px, last position, six tiles, five category circles, four featured items, and a 1-hour-25-minute delay.

### Synthesis: reusable repair sequence

1. **Rank by user intent before visual novelty.** Put resume, urgent-change, or repeat-task content first.
2. **State the current truth plainly.** Do not make the user infer a delay, remaining time, reward distance, or next action from small supporting text.
3. **Give the primary action one unmistakable treatment.** Secondary actions should be visibly quieter and placed beside the information they modify.
4. **Demote rather than automatically delete promotion.** Keep offers and discovery, but below the primary task and in a calmer container.
5. **Convert facts into decision units.** Each unit should combine the object, its current state, the consequence or remaining effort, and its action.
6. **Use order as information.** Ranking, progress, struck-through old values, and highlighted replacements communicate relationships that an unordered tile grid does not.
7. **Audit exact sizes and positions.** The critique becomes credible when it can say what is last, how small it is, and what louder element displaced it.

## A/B comparison pattern

### Observed

- Navigation choice: **bottom tab bar vs side menu**, 1 post.
- Creation-flow choice: **full-screen form vs bottom sheet**, 1 post.
- The habit comparison keeps the form/settings materially the same across A and B.
- The podcast comparison changes both container and available destinations: the side menu includes Downloads, Settings, and account access that the tab bar does not show.
- Neither extract includes the author's preferred option, decision criteria, accessibility analysis, or comment outcomes.

### Synthesis

The cleanest A/B construction is the habit post because it isolates one variable: **container**. The podcast post is less controlled because B offers more destinations, so a preference for B could reflect extra functionality rather than the side-menu pattern itself.

For reusable design evaluation, an A/B pattern post should therefore:

- keep content, labels, and capabilities constant when testing presentation;
- state the user context that changes the answer, such as frequency of destination switching or need to preserve background context;
- distinguish persistent access from hidden capacity;
- avoid treating comment votes as usability evidence without task performance or accessibility data.

Those are methodological recommendations derived from the examples, not claims made by the account.

## Engagement observations

### Observed

- Coffee redesign: **1,505 likes, 195 comments**.
- Other substantive posts: **124–157 likes and 7–12 comments**.
- The coffee post has about **9.6 times** the likes of the next-highest substantive post and **16.25 times** its comments.
- All 3 redesigns use a comment-keyword Figma offer, so the mere presence of that call to action does not explain why the coffee post differs from the other two redesigns.
- The two A/B posts have similar like counts to the streaming and flight redesigns: 124 and 141 versus 140 and 157.

### Synthesis, with caution

The coffee example may be more immediately relatable because it concerns a frequent, habitual task with an obvious “usual” action. That is only a hypothesis. This extract contains no reach, saves, shares, follower count at posting time, posting hour, traffic source, or comment content, and the dates are too close and the sample too small to attribute the difference to domain, hook, visual execution, or distribution.

## Bottom-line method extracted from this chunk

**Observed core:** identify a screen where the user's most urgent, resumable, or repeatable task is buried beneath promotion, discovery, stale information, or dense equal-weight elements; then repair exactly four things—priority order, state legibility, action hierarchy, and information-action grouping—while demoting rather than necessarily removing secondary content.

**Synthesis for application:** start every screen audit by naming the primary user intent in one sentence. If the first viewport does not answer that intent with current state, remaining effort, and one dominant next action, the hierarchy—not merely the styling—is the flaw.

## Gaps requiring other chunks or source recovery

- 20/25 records have no usable content.
- No video post can be analysed from this chunk.
- No A/B winner, rationale, or comment reasoning is available.
- No saves, shares, reach, watch time, profile actions, or conversion data is available.
- Only two dates are represented, so cadence and longer-term pattern frequency cannot be established here.
- The extract does not show whether the four-change redesign formula persists outside these three carousels.


## Chunk 4 of 5
# the account chunk 3 analysis

Source scope: 25 posts dated 2026-12-03 to 2026-12-07, in source order. No links are reproduced.

## Evidence key and counts

- **[Observed]** = stated in a caption, visual description, or on-screen text in the source.
- **[Synthesis]** = a pattern or design rule inferred across posts; not claimed as the account's stated rule.
- **[Absent]** = not supplied, so no conclusion is drawn.

### Corpus counts [Observed]

| Type | Count | Likes | Comments | Extractable design content |
|---|---:|---:|---:|---|
| Carousel | 9 | 2,927 total; median 100; range 52–1,085 | 158 | 9 before/after redesigns |
| Image | 5 | 279 total; median 62 | 30 | 4 A/B comparisons; 1 blank |
| Video | 11 | 0 recorded for all | 0 recorded for all | 1 app walkthrough; 10 blank |
| **Total** | **25** | **3,206** | **188** | **14 substantive posts; 11 blank** |

- 12/25 posts have no caption. Of those, 1 video has a visual/on-screen-text description and 11 have neither caption nor visual description.
- 9/9 carousels are 8-slide, junior-screen before/after redesigns with exactly “Four changes made the difference,” a keyword-comment Figma offer, “Save it for your next redesign,” and a studio DM pitch.
- 8/9 redesign headlines use “hides”; the exception is the add-task headline about asking ten things first. All 9 begin “Your …”.
- 4/4 substantive images use the same A/B poll format and give no winner or rationale.
- Highest recorded engagement: food-delivery tracking, 1,085 likes / 51 comments; grocery, 628 / 34; phone plan, 481 / 31; sneaker drop, 344 / 20. [Synthesis] Universal, time/money-answer screens outperformed narrower account-management screens in this chunk, but date, reach, saves, shares, and distribution are absent, so this is not causal evidence.
- [Absent] The zeroes on blank posts cannot safely be read as real performance; they may be missing extraction data.

## Per-post extraction, source order

### 1. 2026-12-07 image — blank
- **Domain/flaw/fixes:** [Absent] No caption, visual description, likes, or comments supplied.

### 2. 2026-12-07 carousel — split-expenses group screen; 79 likes, 1 comment
- **Headline:** “Your split app hides who owes what.”
- **Domain/context:** Lisbon Trip 2026, Nov 14–18, 4 people, trip total $2,148.00.
- **Flaw [Observed]:** Big trip photo and trip total lead. The actual answer, “you are owed $86.40,” is in a 10 px grey sentence. Four member faces have no amounts.
- **Fix 1:** Put net balance first: “You get back $86.40” in big green.
- **Fix 2:** List who owes what person by person, amount at right, green or orange. Visual values: Maya owes $54.20; Leo owes $44.50; you owe Sam $12.30.
- **Fix 3:** Mark each expense by its meaning to the viewer — “you lent” or “you borrowed” — instead of the full bill.
- **Fix 4:** Replace five buttons in five styles with two: “Settle Up” and “Add Expense.”
- **Post CTA:** Comment “SPLIT” for the Figma file; save; DM the studio.

### 3. 2026-12-07 video — blank
- **Domain/flaw/fixes:** [Absent].

### 4. 2026-12-06 image — social profile bio alignment A/B; 62 likes, 6 comments
- **Domain:** Instagram-style profile for Nora Castell, travel photographer; 248 posts, 12.4K followers, 389 following; same photos and stats in both variants.
- **A:** Bio centered under the name.
- **B:** Same bio left-aligned.
- **Flaw/fix/verdict:** [Absent] The post asks “Which one is better, A or B?” and gives no answer or criterion.

### 5–12. 2026-12-06 videos — eight blank posts
- **Domain/flaw/fixes:** [Absent] for each. No captions, visual descriptions, likes, or comments supplied.

### 13. 2026-12-06 video — BrandBrainy / FORGE community app walkthrough; 0 recorded likes/comments
- **Domain:** Brand-design community app home, submissions, colour lab, and quests.
- **Observed flow:** Home welcomes Boon and prompts sending files for “Löyly”; feed shows HAIZE beauty packaging and HYPERION athletic apparel; More opens Submissions, including published “STACKHOUSE sandwich shop” and items in team review; Lab > Colours shows free palettes such as “Five bold” and “Five soft”; Quests shows “Collect your first prompt,” Elite level 10, and 7,582 BT.
- **Flaw/fix:** [Absent] This is a product demonstration, not a redesign critique.
- **Data inconsistency:** The visual description spells a creator “Ayeida (@ayeida)”; on-screen text spells “Ayesida.” Do not silently normalize either spelling.

### 14. 2026-12-06 video — blank
- **Domain/flaw/fixes:** [Absent].

### 15. 2026-12-06 carousel — mobile-carrier home screen; 481 likes, 31 comments
- **Headline:** “Your phones plan app hides how much data is left.”
- **Flaw [Observed]:** Opens with an upgrade banner and a red amount due. Data is a ring of amount used, 72%, with “4.2 GB left” in 8 px grey underneath.
- **Fix 1:** Put data left first: “4.2 GB” big and bold, “of 15 GB, resets Dec 9,” with a bar of what is left. Caption cites Mint Mobile and T-Mobile as the pattern.
- **Fix 2:** Turn the bill into one row: “$45.00 on Dec 9” and autopay is on, because nothing needs paying today.
- **Fix 3:** Shrink the gradient upgrade banner to one quiet row with “See Plan.” Visual copy: “Go Unlimited — $15 more a month.”
- **Fix 4:** Replace eight pale quick-link tiles with a short list with clear names; visual example includes “Travel and roaming.”
- **Post CTA:** Comment “PHONES”; save; DM the studio.

### 16. 2026-12-06 carousel — to-do add-task screen; 78 likes, 4 comments
- **Headline:** “Your add-task screen asks ten things before the task.”
- **Flaw [Observed]:** Full-page form asks project, section, priority, due date, due time, reminder, repeat, tags, people, and attachments before the task. Task name is the eleventh field, a 10 px grey box near the bottom.
- **Fix 1:** Open a sheet over the list with task name focused and keyboard already up, so the user just types. Visual example: “Pick up the dry cleaning.”
- **Fix 2:** Turn date, time, reminder, and repeat into chips under the title, with “Today” already set.
- **Fix 3:** Combine project and section into one “Inbox” picker.
- **Fix 4:** Put Save beside the keyboard as one round button; adding becomes “type and tap.”
- **Post CTA:** Comment “TODO”; save; DM the studio.

### 17. 2026-12-05 image — meditation onboarding A/B; 88 likes, 6 comments
- **Domain:** Hush meditation app first run.
- **A — Intro slides:** Scenic lake/mountain card, “Ten minutes a day to a calmer mind,” and “Continue.”
- **B — Straight to the app:** “Good morning,” “Your first session: Three minutes of breathing,” and a “For you” list: “Let go of stress,” “Find your focus,” “Wind down for sleep.”
- **Flaw/fix/verdict:** [Absent] No winner, activation data, or rationale supplied.

### 18. 2026-12-05 carousel — grocery-delivery fruit aisle; 628 likes, 34 comments
- **Headline:** “Your grocery app hides the price per pound.”
- **Flaw [Observed]:** Unit price is printed on every card but in 8 px light grey under the name, while pack price “shouts in big orange.” The 6 oz blueberries at $2.99 look like the deal; their $7.97/lb versus $5.32/lb for the 18 oz box is missed.
- **Fix 1:** Put price per pound directly under every price, one size down and bold. Caption cites Instacart and Walmart.
- **Fix 2:** Make the title bar the store and delivery time; cart becomes a green pill; use one grey search field. Visual store: Greenleaf Market.
- **Fix 3:** Make aisles swipeable chips, with one selected.
- **Fix 4:** Replace “ADD TO CART” on every card with a white “+” on the photo, then a small quantity stepper once the item is in the cart.
- **Post CTA:** Comment “GROCERY”; save; DM the studio.

### 19. 2026-12-05 carousel — food-delivery order tracking; 1,085 likes, 51 comments
- **Headline:** “Your delivery app hides when the food arrives.”
- **Flaw [Observed]:** Small map, five-step timestamped timeline, rider card, and full order summary come first. Arrival time is the last line, 9 px grey, under the fees: “Estimated arrival: 9:52 PM (may vary).”
- **Fix 1:** Put “Arriving at 9:52 PM” first and big, with the latest time under it.
- **Fix 2:** Replace the five-step timeline with a four-part progress bar and one plain sentence about what is happening now. Visual sentence: “Marco picked up your order and is on the way.”
- **Fix 3:** Make the rider one row with message and call buttons. Visual rider: Marco, Honda PCX, 4.9 stars.
- **Fix 4:** Fold the order summary into one row, with the receipt a tap away. Visual row: “Smash Club • 2 items • $31.40” plus “Receipt.”
- **Post CTA:** Comment “TAKEOUT”; save; DM the studio.

### 20. 2026-12-04 image — shoe-category layout A/B; 73 likes, 10 comments
- **Domain:** MARLOWE Shoes category, 248 items.
- **A — Two columns:** Leather Slingback $129, Patent Pump $119, Striped Wedge Sandal $98, Suede Slip-On $89.
- **B — One big column:** Same Leather Slingback shown large at $129.
- **Flaw/fix/verdict:** [Absent] No winner or browsing/conversion criterion supplied.

### 21. 2026-12-04 carousel — music subscription management; 52 likes, 1 comment
- **Headline:** “Your subscription page hides the song button.”
- **Flaw [Observed]:** Gradient card says “You're PREMIUM!”; yellow banner pushes an upgrade; price and next bill are in one small paragraph; “Song membership” is 10 px grey text under the FAQ and the last line before the tab bar.
- **Fix 1:** Put “Song Subscription” in red directly under the plan, with one line saying when Premium ends.
- **Fix 2:** Show the plan as one card: name, price, renewal date. Visual: Tunely Premium Individual, $10.99/month, renews December 14, 2026.
- **Fix 3:** Replace the upgrade banner and “CHANGE PLAN” button with one plan list, a check on the current plan, and Duo's saving as a small tag. Visual plans: Individual $10.99; Duo $14.99, “Save 32%”; Family $16.99; Student $5.99.
- **Fix 4:** Give payment, billing history, and help plain rows with the value at right. Visual payment value: Visa •••• 4242.
- **Stated principle:** “People who can leave in two taps trust the app enough to stay.”
- **Data inconsistency:** Caption says “Song Subscription” in red; visual description calls the control “Cancel Subscription.” Preserve that distinction rather than treating the wording as settled.
- **Post CTA:** Comment “SONG”; save; DM the studio.

### 22. 2026-12-04 carousel — electricity bill-pay home; 80 likes, 6 comments
- **Headline:** “Your bill app hides the due date.”
- **Flaw [Observed]:** Amount owed and due date exist only as small grey lines in an Account Summary card, under a greeting, paperless banner, and a full year of usage bars, beside a tiny “PAY” button.
- **Fix 1:** Put the bill first: amount due big, due date under it, one “Pay Now” button, and the autopay switch. Exact amount/date are not supplied in the extraction.
- **Fix 2:** Show usage as one number for this bill with six quiet months instead of twelve loud bars. Visual value: 612 kWh, 8% decrease.
- **Fix 3:** Turn eight colored icon tiles into one short list. Visual examples include “Start, Stop or Move” and “Paperless Billing.”
- **Fix 4:** Replace greeting and extra avatar with the address being paid for.
- **Post CTA:** Comment “BILLS”; save; DM the studio.

### 23. 2026-12-03 image — team-chat format A/B; 56 likes, 8 comments
- **Domain:** #product-design channel, 8 members, discussing onboarding screens and a sticky-note photo.
- **A — Chat bubbles:** Rounded message bubbles without visible sender names or inline timestamps.
- **B — Flat list:** Same conversation with avatars, full names — Priya Shah, Marcus Bell, Alex Kim, Dana Ortiz — and timestamps beside messages.
- **Flaw/fix/verdict:** [Absent] No winner or readability/attribution criterion supplied.

### 24. 2026-12-03 carousel — hotel room booking page; 100 likes, 10 comments
- **Headline:** “Your hotel page shows the nightly rate and hides the total.”
- **Domain/context:** Garden King Room, Casa Palma Hotel & Gardens, Tulum; Dec 12–15; 2 guests.
- **Flaw [Observed]:** $189/night is the loudest element. The stay total including taxes is a 9 px grey line with an asterisk. Bottom bar repeats the nightly rate beside “BOOK NOW.”
- **Fix 1:** Lead with the total: “$674.73 for three nights,” big and bold, with how it adds up in one grey line underneath. Caption cites Airbnb's total-price pattern.
- **Fix 2:** Turn boxed date and guest fields into two rows — “Dec 12 to 15” and “2 guests” — each with “Change.”
- **Fix 3:** Replace eight pale amenity tiles with the three that matter plus “Show All 24 Amenities.”
- **Fix 4:** Bottom bar carries total and dates beside one “Reserve” button, so “the number people see is the number they pay.”
- **Trust/regulatory claim [Observed as caption claim]:** Since May 2025, the US FTC fee rule requires hotels to show total price including mandatory fees more prominently than any other price.
- **Post CTA:** Comment “HOTEL”; save; DM the studio.

### 25. 2026-12-03 carousel — limited sneaker launch page; 344 likes, 20 comments
- **Headline:** “Your sneaker app hides when the drop goes live.”
- **Domain/context:** Cloud Trainer “Volt,” $140; visual size range US 7–12; draw on Dec 10, 2026.
- **Flaw [Observed]:** Launch time is inside a grey Product Details paragraph under the sizes and a big “Add to Wishlist” button, with a tiny “Remind me” link under it.
- **Fix 1:** Put launch first after the name: date and time big, with one “Notify Me” button. Visual: “Thu, Dec 10, 10:00 AM ET · Draw opens.”
- **Fix 2:** Clear the photo down to back, share, and save controls.
- **Fix 3:** Give the name its own line with price under it instead of one long title.
- **Fix 4:** Replace a size grid that cannot be used yet with three plain rows: how the draw works, the sizes, and the limit per member.
- **Post CTA:** Comment “SNEAKER”; save; DM the studio.

## Recurring method

### Editorial formula [Observed, 9/9 redesigns]
1. Accusatory, concrete headline: “Your [app/screen] hides [the answer].”
2. Name the screen as a junior's draft and promise the same screen fixed.
3. State the user's real job in one sentence: who owes what, how much data is left, when food arrives, how much/by when, when the drop opens.
4. Show that the information already exists but is visually buried — repeatedly as 8–10 px grey text, under a banner/photo/form/receipt, or last before a tab bar.
5. Give exactly four fixes, usually ordered: primary answer → supporting state/list → demoted promotion or secondary content → CTA/control simplification.
6. Close with a one-word keyword for the Figma file, a save prompt, and a studio-service DM pitch.
7. Carousel structure is consistently full before/after, isolated component comparisons, full screens again, then the keyword end card.

### Design diagnosis [Synthesis]
- The recurring flaw is not missing data. It is **answer burial**: decoration, totals that do not answer the immediate question, upsells, forms, timelines, and receipts outrank the one value the user opened the screen to get.
- The recurring cure is **re-ranking, not adding features**: promote the answer, translate raw data into the user's frame, collapse secondary detail into rows, and remove competing controls.
- Quantified burial makes the critique concrete: 8 px, 9 px, 10 px, eleventh field, five buttons/five styles, eight tiles, twelve bars, five timeline steps.
- Benchmarks are used selectively, not decoratively: Mint Mobile/T-Mobile for remaining data, Instacart/Walmart for unit price, Airbnb for total price. [Observed in 3/9 redesigns]

## Hierarchy

- **Answer first and largest [Observed across 9/9]:** net balance, data left, task input, unit price beside pack price, arrival time, cancel control under plan, amount + due date, stay total, launch date/time.
- **Reframe the metric [Observed]:** owed to you rather than trip total; data left rather than percent used; your lent/borrowed share rather than full bill; price per pound rather than pack price alone; total stay rather than nightly rate.
- **Demote, do not always delete [Observed]:** upgrade banners become quiet rows; receipts become one tappable row; amenities become three plus “Show All”; usage becomes one number plus six quiet months; order and plan details move behind plain rows.
- **Lists beat tile grids for named destinations [Observed in phone, bills, subscription, hotel, sneaker]:** eight pale/colored tiles repeatedly become short rows with clear names and values at right. [Synthesis] Tiles are treated as low-information decoration when labels, values, or current state matter.
- **Grey is for explanation, not the answer [Observed]:** breakdowns, reset dates, latest-arrival bounds, and “how it adds up” may be grey; the decision value is big, bold, colored, or directly under the price.
- **One visual shout per screen [Synthesis]:** remove gradient/yellow/orange promotional blocks when they compete with money, time, cancellation, or the primary task.

## State

- **Personal state over aggregate state:** “You get back,” “you lent/borrowed,” data left, this bill's usage, current plan check.
- **Direction is encoded redundantly:** green/orange amounts plus owes/owed wording; red cancel control plus end-date sentence; selected aisle chip; current-plan check.
- **No-action-needed state is explicit:** autopay on and next bill date replace a false “PAY NOW” urgency; subscription end date explains what cancellation does.
- **Progress is summarized, not audited:** four-part delivery bar plus one present-tense sentence replaces five timestamped steps.
- **In-cart state changes the control:** grocery “+” becomes a quantity stepper after adding.
- **Pre-availability state removes dead controls:** sneaker size selection is replaced by draw rules, sizes, and per-member limit until buying is possible; “Notify Me” is the only meaningful action.
- **Default state does the work:** add-task opens focused with keyboard up and “Today” preselected; project defaults to one Inbox picker.
- [Synthesis] Every state should answer three things in place: what is true now, what happens next, and whether the user must act.

## CTA

### In-app CTA rules [Observed + Synthesis]
- Reduce competing actions: five split-app buttons/styles → “Settle Up” + “Add Expense”; repeated grocery “ADD TO CART” → photo “+”/stepper; sneaker wishlist/remind hierarchy → one “Notify Me.”
- Pair the CTA with its consequence/value: hotel bottom bar shows total + dates beside “Reserve”; bill shows amount + due date with “Pay Now” and autopay; phone upgrade row shows “$15 more a month” beside “See Plan.”
- Place the CTA at the point of completion: round Save beside the keyboard; rider message/call on the rider row; receipt link on the collapsed order row.
- Do not manufacture urgency when no action is due: a future autopay bill is a calm row, not a red “AMOUNT DUE / PAY NOW” block.
- Make exit as findable as upgrade: cancellation is red and directly under the plan, while plan choices become a comparable list.

### Post CTA formula [Observed, 9/9 redesigns]
- One keyword tied to the domain: SPLIT, PHONES, TODO, GROCERY, TAKEOUT, SONG, BILLS, HOTEL, SNEAKER.
- Reward is concrete: both screens in Figma, “every part as a component.”
- Secondary asks follow in fixed order: save for the next redesign, then DM the studio about the viewer's app.
- A/B posts use a lower-effort CTA only: answer A or B in comments. No verdict or follow-up is present in this chunk.

## Trust

- **Show the payable/comparable number:** hotel total including taxes/fees, grocery unit price, subscription renewal price/date, phone bill date/autopay, split balances by person.
- **Show bounds and next events:** latest delivery time under the estimate; data reset date; Premium end date; draw date/time and per-member limit.
- **Keep proof one tap away:** delivery receipt, billing history, payment method, full amenities, draw rules.
- **Name the real-world anchor:** store + delivery time, property address being billed, named rider with vehicle/rating, named people who owe specific amounts.
- **Easy exit as trust:** the subscription post explicitly links two-tap leaving with willingness to stay.
- **Regulation as supporting evidence:** the hotel post cites the FTC total-price rule; no other redesign uses a legal claim.
- [Synthesis] Trust is created by removing surprise at the moment of commitment, not by badges, testimonials, or reassurance copy. None of the nine redesigns relies on social proof as a fix.

## Pricing

- **Lead with the amount that decides:** $86.40 back, $674.73 total, amount due + date, $10.99/month + renewal date.
- **Unit price must sit with pack price:** $2.99 for 6 oz is incomplete without $7.97/lb; comparison value is $5.32/lb for 18 oz. Unit price is one size down but bold, not light grey.
- **Breakdown is secondary but adjacent:** hotel total first, one grey line explaining the sum; subscription alternatives list every price with current-plan check and Duo saving tag.
- **Future charges need date + automation state:** $45.00 on Dec 9 with autopay on; Premium renewal/end date beside plan/cancel.
- **Upsell price must be incremental and quiet:** “Go Unlimited — $15 more a month — See Plan,” not a gradient banner above the user's remaining data.
- **Sticky bars repeat the commitment number:** hotel bar repeats total/dates, not the nightly teaser rate.
- [Absent] No post specifies tax/fee line-item values beyond the hotel total, currency localization, price-change consent, refunds, or failed-payment states.

## Copy

- **Headlines name the hidden answer, not a vague UX sin:** “hides who owes what,” “hides how much data is left,” “hides when the food arrives,” “hides the due date,” “hides when the drop goes live.”
- **User-job sentence before critique:** “People open a group for one reason…”; “Everyone opens it for one answer…”; utility users ask “how much do I owe, and by when?”
- **Plain present-tense status:** “You get back $86.40,” “Marco picked up your order and is on the way,” “Arriving at 9:52 PM.”
- **Verb + object controls:** Settle Up, Add Expense, See Plan, Pay Now, Notify Me, Show All 24 Amenities.
- **Labels carry values at right:** balances, plan prices, payment method, dates/guests with Change, draw/sizes/limit rows.
- **Remove shout copy when state is calm:** “UPGRADE TO UNLIMITED DATA!!!,” “You're PREMIUM!,” and “FREE CANCELLATION!!” are treated as hierarchy noise in the before screens.
- **Specific numbers replace adjectives:** 8–10 px buried text, ten fields before the task, eight tiles, twelve bars, five buttons in five styles.
- [Synthesis] Copy rule: if a label needs a paragraph, banner, or asterisk to become true, the hierarchy is wrong; put the true value in the label and the explanation directly under it.

## Motion and interaction

### Observed
- Add-task: sheet opens over the list, title focused, keyboard already up; Save sits beside the keyboard.
- Grocery: aisle chips swipe; one chip is selected; “+” becomes a stepper after adding.
- Delivery: four-part progress bar communicates stage; no animation is described.
- FORGE walkthrough: navigation sequence is Home → More → Submissions → Lab/Colours → Quests. No transition, duration, easing, gesture, or haptic detail is supplied.
- A/B images are static; no transition between variants is described.

### Absent
- No durations, easing curves, spring values, skeleton/loading states, success/error motion, reduced-motion behavior, or animation purpose is specified in any of the 25 posts.

### Synthesis for implementation
- Motion should confirm the state change the redesign already made visible: sheet rise + focus for quick add, stepper morph for in-cart quantity, progress fill for delivery stage, chip selection movement for aisle change.
- Do not animate the primary answer into place late; balance, data left, arrival time, total, due date, and launch time must be readable immediately.
- Keep promotional motion subordinate to money/time/cancel information; a moving upsell would recreate the banner problem the redesigns remove.


## Chunk 5 of 5
# the account chunk 4 analysis — 25 top-liked older posts

## Scope and evidence limits

**Observed:** 25 posts, 1,151–13,977 likes, median 1,644 likes; 5–2,443 comments, median 26. Formats: 11 video, 10 carousel, 4 image. Dates in the source span 2023–2026. The top post alone holds 21.8% of all likes in the chunk; the top 3 hold 39.7%.

**Synthesis / caution:** This is a top-liked selection, not a representative feed sample. There are no views, saves, shares, reach, follower counts, or posting-time controls, and account size presumably changed across the date range. So the analysis can identify mechanisms present among winners, not prove causation or estimate flop rates. Comment counts are especially non-comparable: keyword lead magnets and A-or-B votes manufacture comments by design.

### Primary-intent counts (mutually exclusive, analyst-assigned)

| Primary intent | n | Median likes | Median comments | Range of likes |
|---|---:|---:|---:|---:|
| Teachable: rule, tutorial, or redesign breakdown | 10 | 1,464 | 46.5 | 1,151–13,977 |
| Meme | 5 | 1,870 | 25 | 1,169–7,179 |
| Showcase / concept / product demo | 6 | 1,607 | 21 | 1,224–3,811 |
| A-or-B opinion poll, no answer given | 2 | 2,245 | 270.5 | 1,644–2,845 |
| Reference / inspiration collection | 2 | 1,407 | 12.5 | 1,233–1,581 |

Secondary tags overlap: the API analogy is teachable content in meme clothing; the pizza builder is both demo and lead generation; the sofa and pillbox carousels are teachable breakdowns that also sell studio services.

## What made the high performers

### 1. Gyroscopic 3D Figma effect — 13,977 likes, 80 comments

**Observed:** 1.95× the second post and 8.5× the chunk median. The hook is an apparent impossibility plus constraint removal: 3D motion in Figma, no code, no After Effects, three frames, one plugin. The proof is physical — the published link is opened on a phone, motion permission is granted, and tilting turns the character's head. One memorable secret carries the tutorial: move existing anchor points, never add new ones.

**Synthesis:** This stacks four advantages no other post combines: (a) a result that looks impossible in the named tool, (b) a tiny input cost (3 frames, 1 plugin, "two minute trick"), (c) proof on a real device rather than a mockup, and (d) replicability — the viewer can imagine doing it tonight. It is also legible to non-designers in the first seconds, widening the audience beyond the niche. Notably, comments are only 0.6% of likes: this is awe/save/share-shaped engagement, not discussion.

### 2. Wireframe → Mockup → Final Product meme — 7,179 likes, 28 comments

**Observed:** A three-row degradation joke using a universally recognized children's show: line drawing, polished original, messy adult party costumes.

**Synthesis:** Zero learning cost, instant before/after contrast, and an insider truth (the shipped product never matches the mockup) wrapped in familiar IP. Like the gyro post, likes vastly outrun comments — recognition and forwarding, not debate.

### 3. "Dark mode is not #000000" — 4,257 likes, 26 comments

**Observed:** The strongest pure-teachable carousel. Every claim carries a number: base #121212, elevation steps to #383838, text at 87/60/38% white with contrast ratios 14.2/7.2/3.6:1, accent softened from 2.5:1 to 7.1:1. Slide 6 is an explicit cheat sheet of all 10 hex codes; the CTA is "save it and send it to your dev."

**Synthesis:** Universal recurring pain + exact stealable values + a named recipient for the send. It teaches a system (lighter = higher because shadows have nothing to fall on), not a palette. That is why it beats the two color-collection posts by roughly 3.5×.

### 4. Build-your-pizza ordering demo — 3,811 likes, 2,443 comments

**Observed:** Handheld phone, toppings dragged on one by one, price climbing $14.00 → $28.50 with each addition, then a "Fire it" flame payoff at 480°. The comment count is 64% of likes, driven by a comment-a-keyword CTA aimed at restaurant owners.

**Synthesis:** Direct manipulation with visible state change (topping appears, price moves, status copy reacts: "Looking extra cheesy") makes the product feel real in a way static screens do not. But the comment number is a lead-gen artifact, not organic discussion, and the buyer-targeted CTA narrows the audience even as it monetizes it.

### 5. Kotak Mahindra bank redesign — 3,549 likes, 32 comments

**Observed:** Sketchbook wireframes → digital screens → labeled BEFORE/AFTER pairs for login, home, and account activity, ending with a sketchbook product plug.

**Synthesis:** A named, locally familiar institution gives instant stakes; the hand-drawn-to-digital process shows craft, not just outcome; before/after pairs let viewers judge improvement without reading. The product plug rides along without being the content.

### The pattern across the top tier

**Synthesis:** Winners share (1) a first frame that states a contrast or impossibility, (2) a concrete artifact — phone in hand, hex codes, before/after pair, price ticker, (3) specificity with numbers or named brands/tools, and (4) an action matched to the content: replicate it, send it to a dev, vote, comment a keyword, forward the joke. Polished showcases without a decision or lesson sit at the floor of this chunk (Nike speed-UI 1,234; console store 1,224; signup screens 1,668) despite good craft. Reference collections without usage rules also sit low (color sets 1,233; app evolution 1,581) — pretty and nostalgic, but nothing to decide or steal.

## Domains

**Observed (primary subject, non-exclusive tags):**

- Generic UI systems and patterns: dark mode, navigation styles, cleaner-UI rules, accent/ink contrast, color sets — 5 posts, including the #3 performer.
- E-commerce / product pages: sofa, AR sneakers, Nike, console game store — 4, plus a rental listing A-or-B.
- Food ordering: pizza builder as primary; a food-delivery screen also backdrops one meme.
- Fintech: Kotak bank redesign — 1, but top-5.
- Health: medication reminder redesign — 1.
- Auth/onboarding: signup showcase and social-login correctness quiz — 2.
- Project management list-vs-grid, developer concepts (API analogy), famous-app evolution — 1 each.
- Figma craft itself: gyro tutorial, plugin roundup, prototype-wiring meme — 3.
- Workplace/process humor: the remaining memes.

**Synthesis:** Domain matters less than decision density. The same e-commerce domain produces both the pizza demo (3,811, interactive state) and the Nike/console showcases (~1,230, static polish). Generic system topics win when they ship exact values; named-brand redesigns win when the brand is familiar enough to create stakes. Health and furniture — unglamorous, high-consequence decisions (next dose, will it fit) — support the strongest breakdown format even at modest like counts.

## Flaws and fixes extracted

**Observed fixes taught in the posts:**

- **Dark mode:** Pure #000000 causes glare and kills depth. Fix: start #121212, lift each elevation layer lighter (#1E1E1E cards → #383838 dialogs), dim white text to 87/60/38%, soften the accent until it passes contrast on dark.
- **Sofa product page:** The deciding question (will it fit?) was buried in line three of 10px description text under a sale banner, caps title, and dropdown. Fixes: dimensions as four standalone numbers with View-in-Your-Room beside them, price led at 26px bold with struck-through original and one sale tag, color dropdown replaced by visible swatches, two caps buttons replaced by one sticky Buy/Add bar, delivery as a single row.
- **Pill reminder:** Six identical pale tiles with identical icons and identical PENDING chips hid the dose due now, under a gradient chart and a caps warning banner. Fixes: due-now doses first in one card with Skip/Take, overdue dose as one line above, 92% chart replaced by a week of rings so the missed day shows itself, medicines drawn as they actually look (white oblong, yellow softgel, tan oval), refill demoted to one quiet row.
- **Cleaner UI:** Too many colors → restrained three-color scheme; too many fonts/weights → two; cramped spacing → padding that also fixes touch targets; heavy shadows → borders; decorative background shapes → removed. Caption adds hierarchy and filter chips.
- **Accent color:** White text on amber sits at 2.9:1 and fails; the fix is dark ink on the amber, not a darker amber. Teal/cobalt/rose carry white at ≥4.9:1. Rule: an accent must survive the words placed on it; specify accent + ink + surface as a triad.
- **Social login:** Brand-colored buttons for each provider compete with each other and blur individual actions. Fix: neutral/white buttons with colored logos only.
- **Navigation:** Eight established patterns (grid, side menu, tab bar, FAB, sheet, overflow, rectangular, rudder); the stated flaw is inventing when best practice exists.
- **A-or-B trade-offs:** List = depth, one project at a time; grid = breadth, three previews. Rental card: price/button below the photo on white vs overlaid on a photo gradient with price as a top pill.

**Synthesis — flaws in the posts themselves:**

- Showcase posts (signup, Nike, console, color sets, app evolution) show no rationale, states, errors, accessibility, or outcomes; the signup carousel still carries lorem ipsum, and color sets give hex grids with no roles or contrast guidance — the exact weakness the dark-mode and accent posts correct.
- The Kotak video displays realistic account numbers and balances; the rental card shows a full street address. Even if fabricated, realistic financial/personal data in mockups is a bad habit to model.
- The gyro trick depends on an external publish step and a gyroscope permission prompt; no fallback is shown for denied permission, desktop, or reduced-motion users.
- The API analogy labels the actors but never shows a request, response, auth, or error — memorable, but shallow.
- The pizza demo never addresses quantity, half-and-half toppings, allergens, or drag alternatives for motor accessibility; the price nearly doubles without any friction cue.
- Redesign breakdowns assert improvement without metrics, user testing, or edge cases (long medicine names, out-of-stock sizes, dose conflicts).

## Motion and Figma techniques

**Observed:**

- **Gyroscopic morph:** Three frames of one character (head left/center/right), anchor points nudged but never added so paths correspond, interpolated by the Shapelax plugin, published as an embed, driven by device orientation. The technique is correspondence-based morphing, not 3D.
- **Direct-manipulation state animation:** Drag toppings onto the pizza; each drop updates the visual stack, the price, and status copy; a final "Fire it" state triggers flame animation — motion as feedback for a transaction.
- **Process timelapse:** Hand sketch → screen build → before/after (Kotak); blank frame → duplicated product cards → detail view (Nike speed-UI). Speed itself signals fluency.
- **Prototype-wiring pan:** A dense web of blue prototype connectors across dozens of screens, used as a visual punchline about complexity.
- **AR overlay:** Real-time 3D shoe models floating over changing virtual backgrounds on a held phone, ending on a question CTA.
- **Diagonal split reveal:** Console store design shown half "see it in action," half hero robot/controller, with design-tool UI overlaid mid-transition.
- **Plugin stack tutorial:** Blobs for abstract shapes + heavy blur for gradient backgrounds; a component tile with variants run through Simple Randomizer for non-repeating patterns; corner smoothing + border + Beautiful Shadows for mockup depth; Use Contrast to check, step, and flip colors to accessible values.
- **Static motion substitutes in carousels:** Component-by-component isolation of before/after (sofa, pillbox), a cheat-sheet slide, and palette-then-applied-card alternation (accent colors).

**Synthesis:** Motion earns its keep when it proves something — tilt response, price/state feedback, process fluency, AR presence. Motion as decoration (console store, meme audio over a static design) lands at the floor. The teachable recipe format is consistent: name the constraint removed, keep inputs countable (3 frames, 1 plugin, 4 changes, 10 hex codes), state one secret rule, and end with proof on a real device or a stealable artifact. Figma is the default stage; the one Adobe XD post is a static showcase, reinforcing that the account's craft identity is Figma-native.

## A-or-B mechanics

**Observed:** 3 comparison posts total. Two are open opinion polls with no answer (list-vs-grid 2,845 likes / 375 comments; rental card 1,644 / 166). One is an answered quiz (social-login buttons 1,265 / 65, answer revealed on slide 2 with check/X and rationale). Open polls average a 10–13% comment-to-like ratio versus a chunk median near 1.6%; the answered quiz sits at 5.1%.

**Synthesis:** The one-letter vote is the lowest-effort comment in the chunk, and it lets viewers signal expertise publicly — that, not the design content, drives the comment counts. The list-vs-grid poll is the cleaner instrument: one structural trade-off, depth vs breadth. The rental poll changes several variables at once (price position, button color, overlay treatment), so votes measure taste, not a testable hypothesis. Neither poll supplies context — user task, device, accessibility needs — so results cannot support a design decision, and no follow-up answer post appears in this chunk. The answered quiz trades raw engagement for teachability and save-worthiness: it is the only A-or-B that leaves the viewer knowing something. Best use of the format, by this evidence: poll for reach, then close the loop with a rationale post; or skip the poll and teach the rule directly as the login quiz does.

## Memes vs teachable (kept separate)

**Observed:**

- Memes: 5 posts, all carrying the FridayMeme label. Median 1,870 likes, median 25 comments, and no meme exceeded 28 comments — including the 7,179-like Teletubbies post. Formats: three-stage degradation, split-screen contrast (electricians vs Figma wiring; food app vs bungee platform; empty site vs deadline timelapse), and a four-slide meme dump.
- Teachable: 10 posts. Median 1,464 likes, but that is skewed by the gyro outlier; excluding it, the teachable median is 1,265. Median comments 46.5, inflated by two keyword-CTA redesigns (232 and 269 comments).
- Hybrids: the API analogy (1,954 likes) and a layout-grid shortcut joke inside the meme carousel show meme wrappers carrying one usable fact.

**Synthesis:** Memes are the reach and identity layer: insider pain (tangled prototypes, deadline procrastination, designer-vs-developer blame, shipped-vs-mockup gap) recognized in under two seconds, forwarded rather than discussed. They build community belonging but transfer no skill, depend on borrowed IP/formats, and carry brand-safety risk — the top meme's payoff is revealing party costumes, and two memes lean on designer/developer stereotypes. Teachable posts are the authority and utility layer: lower median likes, but they produce the saves, sends-to-dev, file downloads, and studio leads that memes cannot. Judging memes by comments or teachables by likes misreads both; the chunk's healthiest pattern is the hybrid — a joke or impossible demo on the surface, one stealable rule underneath.

## The recurring system

**Observed:**

- Credit-and-community era: 19 of 25 posts carry a "Brain By" creator credit; 13 use a "find your way into our community" hashtag invitation and 5 a "catch my attention" variant. Older captions stuff 20–30 hashtags; the 2026-dated posts use 0–10 and replace hashtag volume with long teaching captions.
- Keyword lead magnets: 4 posts (pizza, sofa, pillbox, accent colors) trade a comment keyword for a file, kit, or link; their median is 1,224 likes but 250.5 comments. Two of them add an explicit studio-services pitch.
- Save/send CTAs appear on the system-teaching posts (dark mode, navigation, sofa, pillbox); vote CTAs on A-or-B; follow-for-hacks on the gyro tutorial.
- Repeated structures: before/after pairs, exactly-four-changes breakdowns, cheat-sheet slides, palette-then-applied-example alternation, split-screen meme contrast, sketch-to-screen process.

**Synthesis:** The account runs a three-layer system. (1) **Curation with credit** supplies volume and community goodwill — most of this chunk is other designers' work, reposted under a consistent credit + community-hashtag frame. (2) **Memes and polls** supply reach and comment volume on a predictable cadence (Friday memes; A-or-B whenever a binary trade-off exists). (3) **Original teachable breakdowns** supply authority and revenue: a pain-named hook ("Your sofa page hides the size in a paragraph"; "Your pill app lists six pills when people need the next one"), four numbered fixes, a component-built Figma file as the lead magnet, and a studio pitch. The newer posts show the center of gravity shifting from layer 1 to layer 3 — fewer hashtags, longer captions, owned artifacts. The risk in that shift is visible in the numbers: lead-gen posts trade likes for comments, so reach must still be fed by the meme/poll/impossible-demo layer or the funnel starves.
