# Hour 3 — New accounts: paywall, fintech onboarding, health UI

Method (2026-12-21, ~06:52 IST): `account-search` queries "paywall design" (0 results),
"fintech ui", "health app ui", "mobile onboarding ux" (0), "subscription ux",
"fintech design", "onboarding design", "mobile ui", "ui design tips" etc.
Screened posts for 19 candidate handles; deep-studied 8 NEW accounts below
(none in hour1/hour2 list). `media-understanding` on 19 posts (image posts often
return `understanding: unavailable` — those were read visually from thumbnails).
18 thumbnails saved to `../screenshots/hour3-*.jpg` (all real JPEG, 36KB–1.5MB,
via hatch-zeitgeist thumbnail_url; posts/MU expose no thumbnail/video URL).
8 thumbnails visually read. No 429 encountered.

Evidence tags: **[P]** = primary (caption / media-understanding / visible screenshot).
**[S]** = synthesis (standard practice anchored to a visual, not claimed by source).
Paywall-specific primary evidence was thin — no account found teaching paywalls
directly; paywall rules are mostly [S] and flagged as such. Do not cite them as sourced.

## Accounts studied

| Handle | Followers | Focus | Posts screened / MU |
|---|---|---|---|
| uiuxmobile | 69,779 | Curated mobile UI: medical, banking, subscriptions, fitness | 301 / 5 |
| designill4u | 82,148 | UI tips, mistakes, card design | 121 / 2 |
| uxui.heroes | 39,671 | Premium color/type, freebies | 140 / 1 |
| theuichamp | 12,348 | App UI, onboarding animation | 191 / 2 |
| mirjamol.b | 702 | Fintech product design (Uzbek), money-screen rules | 102 / 3 |
| jayvaishnav.design | 628 | Fintech & AI design, trust audits | 13 / 3 |
| berlat.design | 358 | Fintech UX audit, onboarding teardowns | 9 / 2 |
| fintechlabuiux | 65 | Fintech/agency concepts (Leobank) — weak, 1 MU | 32 / 1 |

Rejected after screening: dietginy (nutrition influencer, not UI), dailyux.design /
uidesign.tips / ui.sensei (repost feeds), nataly.mollyna (personal), zofia.kaminska.design
+ mobile.ui (0 posts returned), fintech.design (1 post), ux.tips / theuxbite (generic, tiny).

---

## A. Paywall & subscription

### A1. Paywall anatomy order [S]
- **Definition:** Fixed vertical stack: close (X) → outcome headline → 3 benefit rows →
  plan selector (2–3 plans) → trial/price line → CTA → restore/terms row.
- **Why:** Users scan top-down for "what do I get / what does it cost / how do I leave";
  any missing slot reads as a trap and kills conversion + App Store review.
- **Values:** X 44×44pt top-right (or top-left), never <12pt glyph, opacity ≥60%;
  headline 28–32/34 semibold, ≤2 lines; benefit rows 3 max (4 only if each ≤5 words),
  icon 24 + text 16/22, row gap 12; plan cards height 64–76, radius 16, gap 12,
  selected border 2pt accent + filled radio; CTA height 56, radius 16 (or pill),
  pinned 16 above safe-area bottom; terms 12/16 centered, ≥4.5:1 contrast.
- **Example:** Headline "Sleep deeper in 7 nights", benefits with check icons,
  Yearly card preselected, CTA "Start free trial".
- **Proof:** Synthesis; subscription-list visual `hour3-uiuxmobile-subscriptions-manager.jpg`
  shows the price+period pairing users expect to see mirrored on the paywall.

### A2. Trial timeline, not trial adjective [S]
- **Definition:** Show the 3-step timeline: Today (free) → Day N−2 (reminder) → Day N (charged $X).
- **Why:** "Free trial" alone hides the charge date; dated timeline is the single
  biggest trust lever and reduces refund/complaint rate.
- **Values:** 3 nodes, dot 10, connector 2pt; labels 14/18 semibold + sublabel 13/17 muted;
  actual calendar dates ("Mar 3"), not only "in 7 days"; reminder step mandatory if trial ≥3 days.
- **Example:** "Today: full access · Mar 1: we remind you · Mar 3: $59.99/year, cancel anytime".
- **Proof:** [S] — no primary source this hour; flagged for hour-4 verification.

### A3. Price anchoring with honest math [S]
- **Definition:** Anchor yearly against monthly with per-month equivalent AND total billed.
- **Why:** Per-month framing converts, but hiding the total is a dark pattern and a
  store-policy rejection risk (Apple 3.1.2 / Google: total + period must be clear).
- **Values:** Show both: "$4.99/mo" large (20–24 semibold) + "billed $59.99/year" 13/17
  directly under, same card, no footnote-only placement; savings badge "Save 58%" only if
  arithmetic is exact vs monthly×12; never strikethrough a price never charged.
- **Example:** Monthly $9.99 vs Yearly $4.99/mo billed $59.99 — badge "Save 50%".
- **Proof:** [S]; price+period pairing visible in `hour3-uiuxmobile-subscriptions-manager.jpg`
  ("$12.99 Monthly", "$15/Month" on every card — period never detached from price) [P for pairing].

### A4. Renewal countdown on subscription home [P]
- **Definition:** Every active subscription card shows amount, period, and days remaining
  or next charge date.
- **Why:** "When am I charged next?" is the top subscription anxiety; answering it on the
  card prevents cancellation-by-panic.
- **Values:** Card: logo 40×40 radius 12, price 16 semibold + period 12 muted,
  countdown ring 28 with day number 12 semibold or date chip ("21 May") 12/16 pill;
  warn state ≤3 days: amber chip; ≤1 day: red text + "Renews tomorrow".
- **Example:** Netflix Standard $12.99 Monthly, ring "6 Days Remain".
- **Proof:** `hour3-uiuxmobile-subscriptions-manager.jpg` — upcoming-payment cards with
  6/12-day rings, active list with date chips, payment-history bar chart [P].

### A5. Subscription spend chart rules [P/S]
- **Definition:** Monthly spend bars with axis labels; total for period stated in text.
- **Why:** Users audit subscriptions visually; unlabeled bars (common in concepts) are decoration.
- **Values:** Bars width ≥12, gap ≥8, radius top 4; y-axis 3–4 ticks ($0/$10/$20/$40 in
  proof — note non-linear-looking spacing, do NOT copy: ticks must be linear);
  month labels 11/14; highlight current month full accent, past months 40% opacity.
- **Example:** Mar–Aug bars, June peak annotated "$31".
- **Proof:** `hour3-uiuxmobile-subscriptions-manager.jpg` statistics panel [P, incl. its flaw].

### A6. Cancel path parity [S]
- **Definition:** Cancel reachable in ≤3 taps from subscription detail, same visual weight
  as upgrade; save-offer max 1 screen with equally prominent "Continue cancelling".
- **Why:** Roach-motel cancel flows are regulated (FTC click-to-cancel direction, EU DSA)
  and destroy re-subscribe rate.
- **Values:** Cancel row 52 height in detail list (not buried in FAQ); save offer:
  two buttons both 52 height, primary/secondary swapped is forbidden;
  confirmation states exact end date "Access until Mar 3, 2027".
- **Example:** Detail → Cancel → (optional 1 save offer) → Done with end date.
- **Proof:** [S].

## B. Fintech onboarding & trust

### B1. One branching question before KYC [P]
- **Definition:** Ask account-type (Personal vs Business) as screen 1; branch flows after.
- **Why:** Ziina audit: 8 screens, 6 data requests, mandatory Instagram field, endless
  verification spinner — because business KYC was forced on personal users.
  One question "eliminates 80% of the friction" (source claim).
- **Values:** Personal path ≤2 steps (phone → first payment); business path full KYC;
  branch screen: 2 cards 96–120 height, icon 32, title 18 semibold, sub 14 muted, gap 16.
- **Example:** "Personal or Business?" → personal: phone OTP → done.
- **Proof:** `hour3-berlat-ziina-onboarding-audit.jpg` + MU of carousel (findings:
  wrong "Professional" label, mandatory Instagram, spinning verify) [P].

### B2. Never ask data you can't justify on that screen [P]
- **Definition:** Every field carries a one-line why, or is deferred/optional.
- **Why:** Mandatory Instagram/website/monthly-volume before first value reads as invasive
  and triggers "am I signing up for the right thing?" abandonment.
- **Values:** Why-line 13/17 muted directly under label; optional fields marked "(optional)"
  in label, never asterisk-only; ≤1 data category per screen in fintech onboarding.
- **Example:** "Monthly volume — sets your transaction limit" + Skip.
- **Proof:** berlat Ziina findings slide 3 [P].

### B3. Verification wait-state contract [P/S]
- **Definition:** Any verify step shows: what's being checked, expected duration,
  progress or timeout, and a fallback (retry / support / save-and-exit).
- **Why:** Endless spinner at final step = worst abandonment point; user has invested
  everything and gets zero feedback.
- **Values:** Spinner alone forbidden >3s; after 3s show step text; after 10s show
  "Taking longer than usual" + options; hard timeout 30–60s with resumable state;
  progress as "Step 2 of 3" text, not fake %.
- **Example:** "Verifying your Emirates ID… usually under a minute" + "We'll notify you" exit.
- **Proof:** Ziina finding 3 (button spins endlessly) [P]; numeric thresholds [S].

### B4. First-30-seconds test [P]
- **Definition:** A new user must reach understood value (or clear next step) within 30s
  of first open; audit by timing cold start → first meaningful action.
- **Why:** "Most startups lose users not because the product is bad, but because the
  first 30 seconds are confusing" — user deletes and stays with the worse-but-clearer rival.
- **Values:** Splash ≤1.5s; value prop readable ≤5s; first action completable ≤30s;
  verification walls before any value = fail unless regulated (then B1/B5 apply).
- **Example:** Ziina personal path phone→payment link inside 30s.
- **Proof:** `hour3-berlat-first-30-seconds.jpg`, transcript [P].

### B5. Regulatory trust block next to CTA [P]
- **Definition:** License/regulatory number and custodian placed adjacent to sign-up CTA,
  not footer.
- **Why:** First-time user decides in ~10s whether you're safe to hold money; footer
  placement = invisible at decision moment.
- **Values:** 12–13/16 text within 16 of CTA, shield icon 16; include regulator name +
  license no.; real product screenshots instead of floating-coin illustrations.
- **Example:** "Licensed by [Regulator] No. 12345 · Funds held at [Bank]" under CTA.
- **Proof:** `hour3-jayvaishnav-fintech-trust-10s.jpg` MU (3 checks) [P].

### B6. Next-step specificity in KYC [P]
- **Definition:** Replace "Verify your identity" with duration + required item + outcome.
- **Why:** Vague KYC copy causes mid-flow dropout when users lack documents at hand.
- **Values:** Pattern: "[Action] · takes ~2 min · keep [document] handy";
  step indicator "1 of 3" persistent; save-and-resume link on every KYC screen.
- **Example:** "Verify identity · 2 minutes · keep your passport handy".
- **Proof:** jayvaishnav trust reel check 3 [P].

### B7. Money-screen trust quartet [P]
- **Definition:** (1) currency+commission beside every amount; (2) full summary
  (who/how much/when) before confirm; (3) instant receipt after; (4) error states
  state exactly where the money is.
- **Why:** On money screens users ask one question — "Is my money safe?" — answered by
  exact numbers, not brand color.
- **Values:** Commission line 14/18 same card as amount, never tooltip-only;
  summary rows: recipient, amount, fee, total debited, arrival time;
  receipt within 1s of success with reference ID + share; error copy includes
  state ("not sent / refunded / pending until HH:MM") + next action.
- **Example:** "Send 500 AED · fee 5 AED · total 505 AED · arrives today 14:00".
- **Proof:** `hour3-mirjamol-fintech-trust-drawn.jpg` + `hour3-mirjamol-fintech-8-rules.jpg`
  (rules 1–2: commission+final before confirm; design error states first) [P].

### B8. Celebrate outcomes, not transactions [P]
- **Definition:** Confetti/celebration only on user-outcome milestones (goal hit, debt
  cleared), never on buy/trade/deposit actions.
- **Why:** Robinhood confetti on first trade drew a Massachusetts regulators' complaint
  (Dec 2020, per caption; MU transcript says 2022 — caption date preferred) and removal
  by Mar 2021; gamifying risk actions is a regulatory + trust hazard.
- **Values:** Celebration ≤1.5s, skippable, respects reduced-motion; copy names outcome
  ("Savings goal reached"), never action ("You bought!").
- **Example:** Confetti at "Emergency fund complete", plain receipt at "Order placed".
- **Proof:** `hour3-jayvaishnav-robinhood-confetti.jpg` [P].

### B9. Balance hero + safe-to-spend framing [P/S]
- **Definition:** Home hero = one number (balance or safe-to-spend) 36–44 semibold,
  currency symbol smaller (60–70% size), freshness timestamp under it.
- **Why:** One dominant number answers the home-screen question in <1s; stale balance
  without timestamp erodes trust.
- **Values:** Hero number 40/44 tabular; label 14 muted above ("Okay to spend" /
  "Your wallet balance"); "Updated today 9:41" 12 muted; bills-before-payday strip
  with per-bill amount + due ("Tomorrow", "In 2 days") as horizontal cards 104–120 wide.
- **Example:** "₴6,412 · Updates yesterday at 9am" (proof has typo "yerstarday" — QA money copy).
- **Proof:** `hour3-uiuxmobile-bank-app.jpg`, `hour3-berlat-ziina-onboarding-audit.jpg`
  (2,739 AED wallet card) [P].

### B10. Amount-entry dial alternative + arrival-time options [P]
- **Definition:** Large amount display with slider/dial for loan/transfer amount;
  delivery options as radio rows each stating arrival time.
- **Why:** Arrival time ("by 8pm tonight" vs "immediately") is the real decision variable,
  not the channel name.
- **Values:** Amount 40 semibold centered; radio rows ≥64 height, title 16 semibold,
  arrival sublabel 14 muted; selected = filled radio + border; CTA pinned bottom 56.
- **Example:** "Bank deposit — arrives by 8pm tonight" vs "Cash pick-up — available immediately".
- **Proof:** `hour3-uiuxmobile-bank-app.jpg` right screen [P].

### B11. Calculator: result first, inputs below, breakdown donut [P]
- **Definition:** Estimated result hero at top; sliders with live value chips;
  breakdown screen donut + line-item table that sums exactly.
- **Why:** Users came for the number; inputs-first calculators bury it.
- **Values:** Result 40 semibold + unit "/mt" 16 muted; slider thumb 24, track 4,
  value chip above thumb showing both % and $ ("20% · $60,000"); min/max labels 12;
  donut center repeats total; legend rows dot 8 + label 14 + amount 16 semibold;
  parts must sum to total (105+300+1170=1575 ✓ in proof).
- **Example:** Mortgage $1,575/mt, sliders down-payment/rate/tax.
- **Proof:** `hour3-uiuxmobile-mortgage-calculator.jpg` [P].

### B12. Card visual anatomy [P/S]
- **Definition:** Payment-card component mirrors physical card: brand top-right,
  number grouped 4-4-4-4, expiry MM/YY, holder name; aspect 1.586:1 (85.6×54mm).
- **Why:** Recognition = trust; wrong aspect/grouping looks fake.
- **Values:** Radius 16–20 at 320 width; number 18–20 mono/tabular, letter-spacing 1–2;
  masked "•••• 2263" default, reveal behind biometric; gradient ≤2 stops, text ≥4.5:1.
- **Example:** Teal-blue gradient Visa, "11/24" expiry.
- **Proof:** `hour3-designill-credit-cards.jpg` [P visual; values S].

## C. Health app UI

### C1. Medication schedule list [P]
- **Definition:** Day list of dose/appointment cards: item, dose, time chip, countdown if near.
- **Why:** Health home = "what's next today", sorted by time, not by category.
- **Values:** Card radius 16, padding 16, gap 12; time chip pill 12 semibold white on accent;
  dose sublabel 14 muted ("2 × 50 mg"); overdue/near state shows delta ("−00:18") in muted red;
  date header 18 semibold ("12 June, Thursday").
- **Example:** Ibuprofen Max 12:30, Visit to doctor 15:20, Aspirin L 18:00.
- **Proof:** `hour3-uiuxmobile-medical-app.jpg` [P].

### C2. Dose confirmation screen [P]
- **Definition:** Single-dose focus: time chip, drug name + dose large, course progress,
  instruction line, Skip (secondary) / Done (primary) pair.
- **Why:** Adherence logging must be 1-tap and unambiguous — wrong-drug errors are safety issues.
- **Values:** Drug 32 semibold, dose 28; progress "9/21 pills done" 14 + bar height 4 radius 2;
  instruction 16 ("Take pill while you eating" — proof grammar flaw; proofread health copy);
  buttons 52 height, Done filled with check icon, Skip outlined; Done never auto-advances <300ms.
- **Example:** Aspirin L 1×100mg, 9/21, Skip/Done.
- **Proof:** `hour3-uiuxmobile-medical-app.jpg` right screen [P].

### C3. Health metric hero + spark bars [P]
- **Definition:** Primary metric (steps) huge with unit smaller; secondary metrics inline;
  mini bar chart under, no axes.
- **Why:** Glanceable progress; axes/gridlines add noise at glance size.
- **Values:** Metric 36–40 semibold tabular, unit 16–18; secondaries 14 ("4,9 km · 96 kcal"
  — locale decimal comma: format per locale, don't hardcode); bars width 3, gap 6,
  accent on 40%-opacity track color; range label ("Activity") 14 with pager dots.
- **Example:** 5 748 steps (space thousands separator), 4,9 km, 96 kcal.
- **Proof:** `hour3-uiuxmobile-medical-app.jpg` [P].

### C4. Clinician day schedule [P]
- **Definition:** Date strip (selected day filled) + appointment rows: time, avatar/initial,
  patient, symptom sublabel, channel icon (video/in-person).
- **Why:** Clinicians scan by time; symptom sublabel enables prep without opening record.
- **Values:** Date cells 44×44 radius 12, selected filled dark; row height 64–72;
  time 13 muted fixed column 44 wide; avatar 40 radius 12 or initial tile pastel;
  urgency badge (red shield in proof) reserved for flagged cases only.
- **Example:** 08:00 Arvin Davidson — Abdominal Pain [video icon].
- **Proof:** `hour3-uiuxmobile-health-care-app.jpg` [P]. Note: splash side ("Your Health
  Our Care") has NO CTA visible — anti-pattern, see D1.

### C5. Workout card: duration chip mandatory [P]
- **Definition:** Content cards show title, instructor, duration chip with play icon;
  detail: hero media, duration chip, primary "Let's Go", secondary "Preview".
- **Why:** Time cost is the #1 filter for workouts; hiding it forces detail-page pogo-sticking.
- **Values:** Card radius 24, pastel tint bg; duration chip pill white 90%, play 12 + "25 min" 13 semibold;
  category icon row 48 circles; detail CTA gradient 56 height, Preview dark 52 below, gap 12.
- **Example:** Yoga with Daniel Robertson · 25 min; Drill · 10 min.
- **Proof:** `hour3-uiuxmobile-fitness-app.jpg` [P].

### C6. Health data-viz guardrails [S]
- **Definition:** Ranges (normal band) shaded on charts; units on every value;
  no red/green-only encoding; empty day = gap, not zero.
- **Why:** Misread health charts cause anxiety or false reassurance; zero-filled gaps lie.
- **Values:** Normal band fill accent 10% opacity + dashed bounds; value+unit always paired
  ("72 bpm"); chart height ≥120 for trends; tap point → tooltip with date+value+unit;
  colorblind-safe pair (blue/orange) for above/below range.
- **Example:** Resting HR 7-day line, band 55–70 shaded, missing Tuesday = break in line.
- **Proof:** [S], anchored to C3 visual.

## D. Permission, splash, biometric, card input

### D1. Splash = brand + loading only, ≤1.5s [P/S]
- **Definition:** Splash shows logo/brand on solid bg while app loads; no marketing copy
  stack, no CTA, auto-advances.
- **Why:** Splash with headline+subhead+illustration but no CTA (proof) is a dead end —
  user waits or taps expecting action.
- **Values:** Logo ≤120 wide centered; bg = app bg color (no flash on transition);
  max dwell 1.5s or load-complete, whichever first; onboarding (separate) ≤3 screens with Skip.
- **Example:** Logo on brand blue → home/onboarding.
- **Proof:** `hour3-uiuxmobile-health-care-app.jpg` left screen as anti-pattern [P]; values [S].

### D2. Permission priming sequence [S]
- **Definition:** In-app primer (benefit + mock of system dialog) → system prompt →
  if denied, settings deep-link with re-explain, max 1 re-ask per session.
- **Why:** iOS prompt is one-shot; priming lifts opt-in and preserves the single system ask
  for users who already said yes in-principle. (Hour-2 covered concept; this is the sequence spec.)
- **Values:** Primer: icon 64, headline 22 semibold benefit-led ("Never miss a dose"),
  body 16/22 ≤2 lines, primary "Allow notifications" 52, secondary "Not now" text button;
  ask in context (after first dose scheduled), never at first launch before value;
  one permission per primer.
- **Example:** After adding medication → primer → system prompt.
- **Proof:** [S] — no primary this hour.

### D3. Biometric auth placement [S]
- **Definition:** Offer Face ID/fingerprint after first successful password login;
  prompt on app open for finance/health; always with PIN/password fallback visible.
- **Why:** Asking before account exists is meaningless; hiding fallback locks users out
  after biometric failure (wet finger, mask).
- **Values:** Enroll sheet after login: icon 56, "Use Face ID next time?" primary 52 /
  "Not now"; unlock screen: biometric auto-trigger + "Use PIN" text button ≥44 target;
  re-auth for sensitive actions (reveal card number, change payout) even if unlocked;
  lock after 1–5 min background (finance 1 min, health 5 min default).
- **Example:** Bank app opens → Face ID → balance; reveal card → Face ID again.
- **Proof:** [S].

### D4. Card input formatting [S]
- **Definition:** Single field, auto-group 4-4-4-4 (Amex 4-6-5), brand icon detected at
  first digit, numeric keypad, expiry MM/YY auto-slash, CVC 3–4 with help icon.
- **Why:** Grouping matches physical card, cuts transcription errors; brand detection
  confirms correctness early.
- **Values:** Field height 56, number 18 tabular letter-spacing 1; Luhn check on blur,
  error inline 13 red + icon (not color only); autocomplete cc-number/cc-exp/cc-csc;
  paste strips spaces/dashes; scan-card button 44 target trailing.
- **Example:** "4242 4242 4242 4242" + Visa icon appears at "4".
- **Proof:** [S], card visual anchor `hour3-designill-credit-cards.jpg`.

### D5. Premium dark fintech palette (from heroes combos) [P/S]
- **Definition:** Soft off-white bg + deep plum/olive accent pairs for premium feel
  instead of pure white + saturated blue.
- **Why:** Pure white reads cheap in finance/health premium tiers (source claim).
- **Values:** Ivory Silk #F2EFEA bg, Midnight Plum #122A5C / #2C1F2E text-accent,
  Deep Olive #3E4A3F + Soft Mint #E7F3E8, Warm Sand #E9DCCB + Royal Burgundy #710014 [P hexes];
  verify body text ≥4.5:1 on tinted bg before shipping [S].
- **Example:** Subscription paywall on ivory, plum CTA.
- **Proof:** `hour3-uxuiheroes-premium-color.jpg` MU hex list [P].

### D6. Skeleton over spinner; dropdown threshold [P]
- **Definition:** Content loading = skeleton screens; 2–3 options = radio/segmented, not dropdown.
- **Why:** Spinners give no layout expectation; dropdowns hide options and cost extra taps.
- **Values:** Skeleton blocks match final layout, shimmer 1.2s loop, respects reduced-motion;
  options ≤3 visible controls, 4–7 segmented/chips if labels short, >7 dropdown/search;
  button hierarchy: 1 filled primary, secondary outline, tertiary text per screen.
- **Example:** Sign-in: filled "Sign in", text "Create account".
- **Proof:** `hour3-designill-ui-mistakes.jpg` MU slides 3–8 [P]. (Extends hour1/2, numeric threshold new.)

---

## Gaps / honesty notes
- No primary paywall-teaching account found via search (paywall queries return unrelated
  accounts). A1–A3, A6, D2–D4 are synthesis — verify against store guidelines / paywall
  case studies in a later hour before treating as sourced.
- uiuxmobile visuals are 2020–21 concept reposts: good anatomy, dated styling;
  several contain copy flaws (typos) — flagged inline as QA lessons.
- mirjamol.b / berlat.design / jayvaishnav.design are small (358–702 followers) but
  primary, specific, and on-topic — weighted above large repost feeds.
