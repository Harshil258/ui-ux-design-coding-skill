# Hour 5 — New accounts: notifications/push, widgets, accessibility, data-viz, tokens, search/settings

Method (2026-12-21 ~08:52 IST): `account-search` ("ux design", "design
system", "data visualization design", "accessible design") + topic search
for notifications/widgets/accessibility/dashboard/tokens/search/settings,
then per-post `post` lookups. Deep-studied 8 NEW accounts below (none in
hour1–4 list) + 5 screened. `media-understanding` on 18 posts in one batch,
18 thumbnails saved `../screenshots/hour5-*.jpg` (51KB–177KB, all verified
JPEG 540×960–1080×1920), 8 visually read. No 429 encountered.
No video-URL surface in instagram-cli: motion below is **described** from
captions/media-understanding/on-screen text, not frame-extracted.

Evidence: **[P]** primary (caption / media-understanding / on-screen text /
visible screenshot — numbers stated by the source). **[S]** synthesis —
numeric values are standard-practice specs anchored to the visual, NOT
claimed by the source. Most teaching posts here DO state numbers (toasts,
tokens, push copy), so [P] density is higher than hour 4.

## Accounts studied

| Handle | Followers | Why chosen | Posts deep / MU |
|---|---|---|---|
| memorisely | 219,799 | Design-token naming + 3-layer token architecture, Revolut audit | 2 / 2 |
| designmotionhq | 71,050 | Toast rules with numbers, 5-token system, settings-as-system | 3 / 3 |
| glean_ux | 61,732 | Notification-list redesign (3 changes), Design Tokens 101 | 2 / 2 |
| pxdx.baddies | 21,277 | Widget portfolio: calendar / zen-mode / music widgets, dark+light | 1 / 1 |
| kadapps | 9,990 | Mobile analytics dashboard, KPI + chart hierarchy | 1 / 1 |
| theglidestudio | 7,245 | Notification-permission timing case study | 1 / 1 |
| sharkylemon | 3,731 | Accessibility tools from a legally-blind designer (lived-experience source) | 1 / 1 |
| byandrej.design | 104 | Search-screen + settings-screen 4-fix before/afters (small, precise) | 2 / 2 |
| ux_nishit (screened) | 10,283 | Push permission after value; iOS one-chance framing | 1 / 1 |
| ux.amish (screened) | 17,078 | Push patterns (cart/habit/context/event) + <50-char rule | 1 / 1 |
| ale.uiux (screened) | 23,953 | 8 notification styles taxonomy | 1 / 1 |
| wigebox (screened) | 61,582 | 5 Android widget styles (neumorphic→transparent) | 1 / 1 |
| mominarahim20 (screened) | 112,533 | 10 dashboard layout rules (desktop-leaning, adapted) | 1 / 1 |

Rejected/screened out: ux.jemish (collab branding-studio posts, not UI
teaching), agency/shopify accounts, accessible-design interior/bathroom
accounts from search, homescreen-setup showcase accounts (wallpaper, not
widget UX), mosseri/product-announcement accounts.

---

## A. Notifications, push, toasts

### A1. Earn the permission: ask after first value, soft-prompt first [P]
- **Definition:** Never fire the OS notification dialog at launch/login.
  Wait for a value moment (order placed), show an in-app soft prompt naming
  the gain, and only on "Turn on" trigger the system dialog.
- **Why:** Glide: at-launch ask = "Wrong — you say no, it never asks again"
  (iOS gives one system prompt; ux_nishit: Android gives ~two chances, iOS
  effectively one). After-order ask converts because the benefit is concrete.
- **Values:** Soft prompt = 1 headline naming the event ("Know when your
  order ships"), 1 subline bounding scope ("One message when it ships, and
  nothing else"), 2 actions (Not now / Turn on) [P copy]. Trigger point:
  immediately after the value action completes, not on next app open [S].
  "Not now" must be re-askable at the next value moment; system-dialog "no"
  is not [P/S].
- **Example:** Ferne plant store: launch prompt (wrong) → browse → order
  Olive tree → soft prompt → system dialog → shipped notification [P].
  Motion (described): sequence runs launch-dialog → order → soft prompt →
  system dialog → success banner; end card contrasts AT LAUNCH–NO vs
  AFTER THE ORDER–YES.
- **Proof:** `hour5-theglidestudio-notification-permission.jpg` [P];
  `hour5-ux-nishit-push-permission-value.jpg` [P].

### A2. Notification row: identity visual, not a generic bell [P pattern / S values]
- **Definition:** Each notification row leads with a source-specific visual
  (sender avatar, bank logo, card icon), never the same bell glyph repeated.
- **Why:** glean_ux: repeated bells add "no value" — the eye can't triage by
  source. Relevant visuals make scanning source-first.
- **Values:** Leading visual 40–44, radius 12 (logo) / full (avatar), title
  15/20 semibold with the amount/entity bolded, body 14/19 regular muted,
  row padding 12–16 vertical, unread dot 8 accent at trailing edge [S].
- **Example:** "Anushka sent you ₹2,000 via UPI" with her photo vs bell;
  HDFC statement with bank logo; card renewal with card icon [P].
- **Proof:** `hour5-glean-ux-notification-redesign.jpg` (cover; row detail
  from MU/on-screen text) [P].

### A3. Group by day, relative time, delete repeated timestamp text [P/S]
- **Definition:** Section notifications under day headers (Today/Yesterday);
  per-row time is a compact relative duration ("1h", "2h", "5h") placed
  after the content, not "Today at 12:00pm" repeated per row.
- **Why:** glean_ux change #2: "less text, more focus" — the header carries
  the date once; relative time answers "how fresh" faster than clock time.
- **Values:** Section header 13/18 semibold uppercase or 15 semibold,
  sticky on scroll; relative label 12–13 muted, trailing-aligned; switch to
  absolute date after 7 days ("12 Jul") [S]. Finance caveat from comments:
  keep exact timestamp inside the detail view for statements/transactions.
- **Example:** Today header + 3 rows at 1h/2h/5h vs three "Today at …" lines.
- **Proof:** `hour5-glean-ux-notification-redesign.jpg` [P via MU].

### A4. Separate rows with whitespace/proximity, borders only when data-dense [P/S]
- **Definition:** Drop per-card borders and gaps in the notification list;
  group by proximity (tight within row, larger between rows). Re-add hairline
  dividers only in finance/ledger contexts where rows must be auditable.
- **Why:** glean_ux change #3 (Law of Proximity) cuts cognitive load;
  commenters pushed back for banking apps (HDFC/ICICI/GPay precedent) —
  dividers signal "record", whitespace signals "feed".
- **Values:** Row internal gaps 2–4, between-row space 16–20, no card
  border; if dividers: 1pt at 8–12% opacity, inset to text start (56–72
  from left) [S].
- **Example:** Borderless list (social) vs inset-divider list (bank alerts).
- **Proof:** `hour5-glean-ux-notification-redesign.jpg` [P via MU + comments].

### A5. Toast timing tiers: 4–5s info, 7–8s warning, errors persist [P]
- **Definition:** Auto-dismiss duration scales with severity: informational
  4–5s, warning 7–8s, error stays until acknowledged.
- **Why:** designmotionhq "Toasts done right" rule 02 — a payment-failed
  toast that vanishes in 4s loses the recovery action.
- **Values:** Info 4000–5000ms, warning 7000–8000ms, error ∞ + explicit
  action/close [P]. Pause timer on touch-hold/hover [P rule 04]. If toast
  carries Undo, minimum 5s so the undo is reachable [S].
- **Example:** "File uploaded Cover.png — 2.4 MB · 4s", "Session expiring ·
  7s", "Payment failed — waiting for user action · ∞" [P on-screen text].
- **Proof:** `hour5-designmotionhq-toasts-done-right.jpg` [P].

### A6. Toast position, stacking, dismissal, color+icon (never color alone) [P]
- **Definition:** Mobile toasts anchor top (below safe area), desktop
  bottom-right, never center. Max 3 visible, stacked with spring motion.
  Always dismissible (close button + swipe). Status = color + icon + text.
- **Why:** Center blocks the content being acted on; unbounded stacks bury
  the screen; ~8% of users can't distinguish status colors alone [P].
- **Values:** Max 3 visible [P]; stack spring damping 20 / stiffness 180
  [P]; anatomy from thumbnail: dark surface, 3–4pt left status bar, icon in
  tinted rounded square, title 15 semibold + subline 13 muted, close × in
  28–32 chip trailing, radius 12–16, side margins 16, top offset = safe
  area + 8–12 [P visual / S numbers]. Colors: blue info / green success /
  yellow warning / red error [P].
- **Example:** "Payment received — $240.00 from Maria Lopez" green check;
  "New message — Alex sent you a file" blue info icon [P thumbnail].
  Motion (described): toasts enter stacked, newest pushes older down with
  the spring above; swipe/× removes, stack reflows.
- **Proof:** `hour5-designmotionhq-toasts-done-right.jpg` [P, visually read].

### A7. Pick the notification surface by interruption budget [P taxonomy / S values]
- **Definition:** Eight surfaces, escalating interruption: badge (count,
  zero interruption) → inline alert (at the field) → toast (quick confirm +
  undo) → progress toast (long task) → live pill (ongoing activity, always
  visible) → push banner (outside app) → stacked/grouped (many, lock
  screen) → dialog (only decisions that matter, e.g. irreversible delete).
- **Why:** ale.uiux: "the right notification keeps users informed without
  breaking their flow"; dialogs spent on trivia train users to dismiss
  dialogs that matter.
- **Values:** Badge 16–18 diameter, cap "99+"; live pill height 36–44
  persistent while activity runs; dialog only when action is irreversible
  or blocks progress; inline alert within 8 of its field [S].
- **Example:** Message archived→toast+Undo; order shipped→push; now
  playing→live pill; unread→badge; form error→inline; delete 3 files→
  dialog; lock screen→stacked; upload→progress toast [P].
- **Proof:** `hour5-ale-uiux-notification-styles-8.jpg` [P, visually read —
  8 phone mockups labeled 01–08].

### A8. Push copy: <50 chars, personalized, one job per push [P/S]
- **Definition:** Push headline under 50 characters, personalized with name
  or behavior, timed to a real trigger (cart left, streak at risk, location
  condition, appointment near), rich content only if it adds information.
- **Why:** ux.amish patterns: cart recovery (UberEats), habit nudge
  (Duolingo), contextual alert (AllTrails), event reminder (Zocdoc) — each
  push exists because of a user state, not a marketing calendar.
- **Values:** Title ≤50 chars [P], body ≤90 chars before truncation [S];
  max 1 marketing push/day, transactional exempt but grouped; quiet hours
  respected (no non-urgent 22:00–08:00 local) [S]; every push deep-links to
  the exact screen it references, never home [S].
- **Example:** "Your cart misses you" + item name vs generic "Sale ends
  soon!!!".
- **Proof:** `hour5-ux-amish-push-notifications-guide.jpg` [P].

## B. Widgets / home screen

### B1. Widget = one glanceable fact + one action, sized to the grid [P visual / S values]
- **Definition:** A home-screen widget answers one question in <1s (next
  event? mode on? what's playing?) and offers at most one primary tap
  target beyond opening the app.
- **Why:** pxdx.baddies set: calendar widget = today count + 2 events;
  zen widget = mode + Active state; music widget = track + progress +
  elapsed/total. Nothing else competes.
- **Values:** Support small (2×2), medium (4×2), large (4×4) [S platform
  grid]; primary number/title ≥20 semibold on small, label 12–13 muted;
  corner radius follows platform widget radius (~20–28 iOS, Material You
  dynamic on Android); content padding 12–16; tap targets ≥44 [S].
- **Example:** "Today · 2 / Kickoff 12:30–12:50 / Review 14:00–15:00" with
  attendee avatar stack + "+2" overflow [P thumbnail].
- **Proof:** `hour5-pxdx-baddies-widgets-zen.jpg` [P, visually read].

### B2. Widget state must read without opening the app [P/S]
- **Definition:** On/off/active states are explicit in the widget itself
  (label + icon + color), and stale data is marked, not silently wrong.
- **Why:** "Zen mode / Active" with moon glyph reads at arm's length; a
  widget showing yesterday's calendar destroys trust in all widgets.
- **Values:** State label 13–15 medium + status icon in 32–40 tinted
  circle; refresh on data change + at most every 15–30 min background
  budget [S]; if data >1 refresh cycle old, dim to 60% + "Updated 2h ago"
  11 muted [S].
- **Example:** Zen Active (purple moon) vs Social mode Active (cloud/sun)
  variants in the same set [P via MU].
- **Proof:** `hour5-pxdx-baddies-widgets-zen.jpg` [P].

### B3. Widget style families: pick one, keep contrast on any wallpaper [P/S]
- **Definition:** Five Android style families — neumorphic, minimal, card,
  adaptive (Material You dynamic color), transparent/glass. Choose per app
  brand; transparent/glass must carry its own scrim or text shadow.
- **Why:** wigebox roundup shows all five on real home screens; transparent
  widgets fail on busy/light wallpapers without a backing treatment.
- **Values:** Glass/transparent: background blur + 20–40% dark or light
  scrim behind text, text contrast ≥4.5:1 against worst-case wallpaper
  [S]; adaptive: derive palette from wallpaper (Material You) but lock
  semantic colors (error/success) [S]; neumorphic: avoid for data-dense
  widgets — low-contrast shadows hurt legibility [S].
- **Example:** Card-style calendar/battery/search stack on photo wallpaper
  (center phone) vs transparent monochrome grid (right phone) [P thumbnail].
- **Proof:** `hour5-wigebox-android-widget-styles.jpg` [P, visually read].

### B4. Live/ongoing widget: progress + join/resume action inline [P/S]
- **Definition:** Ongoing-activity widgets (call, delivery, workout, music)
  show live progress and the resume action (Join now / pause) inside the
  widget; elapsed + total time both shown.
- **Why:** pxdx call widget: "Kickoff group call" + 4 avatars + Join now;
  music widget: progress bar + 04:38 / 05:29. Leaving the home screen to
  resume defeats the widget.
- **Values:** Progress bar height 4–6, radius full; elapsed 16–20 semibold,
  total 12 muted superscript-style; action button height 36–40, radius
  12–full [S].
- **Example:** Spotify widget with artwork, title/artist 1 line each
  truncated, progress, times [P thumbnail].
- **Proof:** `hour5-pxdx-baddies-widgets-zen.jpg` [P].

## C. Accessibility / inclusive design

### C1. Contrast is checked with a tool, per token pair, before ship [P/S]
- **Definition:** Every text/background token pair is run through a contrast
  checker (WebAIM) in both themes; failing pairs change the token, not the
  screen.
- **Why:** sharkylemon (legally blind designer) demos WebAIM Contrast
  Checker as step one — "no excuses"; contrast failures are the most common
  and cheapest-to-fix a11y defect.
- **Values:** Body text ≥4.5:1, large text (≥18pt / 14pt bold) ≥3:1, icons/
  UI components ≥3:1, placeholder text still ≥4.5:1 if it carries meaning
  [S = WCAG AA]; check disabled states too — exempt legally, illegible
  practically below ~3:1 [S].
- **Example:** Muted 13px caption on tinted card is the usual failure —
  darken text token one step rather than enlarging type.
- **Proof:** `hour5-sharkylemon-accessible-design-tools.jpg` [P].

### C2. Screen-reader pass is part of QA: VoiceOver/TalkBack, real order [P/S]
- **Definition:** Walk every primary flow with the platform screen reader
  (VoiceOver iOS, TalkBack Android; NVDA/JAWS for web companions). Reading
  order = visual order; every icon-only control has a label; state changes
  are announced.
- **Why:** sharkylemon demos VoiceOver (built-in, free) + NVDA (free) +
  JAWS (paid) — cost is not a barrier; unlabeled icon buttons are invisible
  to blind users.
- **Values:** Label = verb + object ("Delete photo", not "button"); value
  traits for toggles/sliders (on/off, %); decorative images hidden from AT;
  touch target ≥44×44 iOS / 48×48 Android even if glyph is 20 [S]; dynamic
  type: layout survives 200% text without clipping [S].
- **Example:** Toast from A6 must post an accessibility announcement, not
  just appear visually [S].
- **Proof:** `hour5-sharkylemon-accessible-design-tools.jpg` [P].

### C3. Never encode status by color alone [P]
- **Definition:** Success/warning/error and chart series always pair color
  with icon, label, pattern, or position.
- **Why:** designmotionhq toast rule 05: ~8% of users can't distinguish the
  status colors; kadapps KPI deltas pair green/red with +/− signs.
- **Values:** Delta always signed (+1.2% / −1.1%) [P visual]; chart series
  differ by dash/marker as well as hue; form errors = red border + icon +
  text message [S].
- **Example:** Conversion Rate 4.8% −1.1% in red — sign carries meaning if
  red/green is indistinguishable [P thumbnail].
- **Proof:** `hour5-kadapps-mobile-analytics-dashboard.jpg` [P];
  `hour5-designmotionhq-toasts-done-right.jpg` [P].

### C4. Pay disabled designers / test with disabled users, don't simulate [P]
- **Definition:** Inclusive design process includes disabled people as
  paid consultants/testers; automated scans (PowerMapper-style) supplement,
  never replace, that.
- **Why:** sharkylemon caption: paying disabled designers is "one of the
  best ways" to ensure access; invisible disabilities get deprioritized
  when only automated checks run.
- **Values:** ≥1 disabled tester per major release flow; automated scan on
  every build (0 critical issues to merge); a11y bugs severity = functional
  bugs, not polish backlog [S process values].
- **Example:** Scan flags missing labels; blind tester flags reading order
  that scan can't judge.
- **Proof:** `hour5-sharkylemon-accessible-design-tools.jpg` [P].

## D. Mobile data-viz / dashboards

### D1. KPI row first: 3 metrics, value + signed delta + micro-bar [P/S]
- **Definition:** Dashboard opens with ≤3 KPI cards: label, big value,
  signed % delta vs prior period, and a small progress/share bar. Period
  context ("Last 30 days", +7.4%) sits above the row.
- **Why:** kadapps: Monthly Sales 1,234 +1.2% / Active Client 654 +3.2% /
  Conversion 4.8% −1.1% — the whole business state in one glance before
  any chart.
- **Values:** Value 24–28 semibold, label 12–13 muted, delta 12 medium
  signed + colored (C3), micro-bar height 6–8 with track at 10–15% tint;
  card padding 12–16, gap 8–12; >3 KPIs → horizontal scroll row or 2×2,
  never shrink type [S].
- **Example:** As above, purple bars on lavender surface [P thumbnail].
- **Proof:** `hour5-kadapps-mobile-analytics-dashboard.jpg` [P, visually read].

### D2. One chart per screen section, range switcher above it [P/S]
- **Definition:** A single primary chart with a segmented range control
  (Daily/Weekly/Monthly/Annually) directly above; selected segment filled.
  Secondary charts stack below, each answering a different question.
- **Why:** kadapps keeps one line chart dominant; mominarahim20 rule 05:
  match chart to question (bars compare, lines trend, scatter relate,
  donut parts-of-whole), rule 10: remove what doesn't help the decision.
- **Values:** Segmented control height 40–44, selected = filled dark/accent
  + white text; chart height 200–260; axis labels ≤6 ticks, 11–12 muted;
  gridlines dashed at ≤10% opacity or none [S].
- **Example:** Monthly selected (black segment), Jan–Jun line beneath [P].
- **Proof:** `hour5-kadapps-mobile-analytics-dashboard.jpg` [P];
  `hour5-mominarahim20-dashboard-layout-rules.jpg` [P].

### D3. Chart touch = scrub with anchored tooltip card [P/S]
- **Definition:** Touch-drag on the chart scrubs a highlighted point with a
  tooltip card showing date, exact value, unit, and delta; a vertical
  guide + band marks the selected period.
- **Why:** kadapps tooltip "5 March 2026 / 400 Product / +3.2%" turns a
  trend shape into a citable number without a data table.
- **Values:** Point marker 10–12 with white ring; tooltip card radius
  12–16, padding 12–16, value 24–28, flips side near screen edges; haptic
  tick per data point while scrubbing [S]; also expose the same values to
  screen reader as a list (C2) [S].
- **Example:** Black tooltip card + pointer notch over purple line [P].
- **Proof:** `hour5-kadapps-mobile-analytics-dashboard.jpg` [P, visually read].

### D4. Dashboard layout system: purpose → wireframe → consistent spacing [P]
- **Definition:** Build order: (1) one purpose/business question, (2)
  wireframe KPI/chart/filter/insight placement, (3) consistent spacing
  grid, (4) color has a job (status/variance/priority), (5) standardized
  numbers (units/decimals/currency), (6) predictable type hierarchy, (7)
  filters only if they enable real exploration.
- **Why:** mominarahim20's 10 rules: dashboards fail from jumping to
  visuals before structure; insights don't convert to decisions.
- **Values:** Spacing grid consistent (source says 32px desktop; mobile:
  16 screen margin, 12–16 card gaps, 8 within card) [P/S]; number format
  fixed per metric (1,234 not 1234; 4.8% one decimal everywhere) [P/S];
  type hierarchy ≤4 sizes on one dashboard [S].
- **Example:** Revenue/orders/conversion KPI set with bar+line+donut each
  assigned one question [P via MU].
- **Proof:** `hour5-mominarahim20-dashboard-layout-rules.jpg` [P].

### D5. Visual lightness: one accent hue, whitespace over chrome [P/S]
- **Definition:** Mobile analytics uses a single accent hue for data,
  neutral surfaces, minimal borders/shadows; hierarchy from size/weight,
  not boxes.
- **Why:** kadapps caption: visually light, easy to navigate, handles large
  data; dense desktop dashboards ported to mobile overwhelm.
- **Values:** 1 accent + semantic green/red only for deltas; chart line
  2–2.5 stroke with 8–15% area fill; cards borderless on tinted background
  or 1pt hairline, radius 12–20 [S].
- **Example:** Purple line/bars/segments on lavender, black only for
  selected state + tooltip [P thumbnail].
- **Proof:** `hour5-kadapps-mobile-analytics-dashboard.jpg` [P].

## E. Design systems / tokens

### E1. Three token layers: hex → primitive → semantic [P]
- **Definition:** Raw hex values feed primitive tokens (grey-100…500,
  blue-100…400, ordered light→dark); components reference only semantic
  tokens (--color-bg, --color-bg-surface, --color-text…) that point at
  primitives.
- **Why:** memorisely Revolut audit: 7 hexes (#191B1F, #F7F7F7, #EDEFF3,
  #777F8A, #FFFFFF, #E8EFFD, #2966E9) grouped into neutrals + accent blues;
  applying grey-100 directly everywhere makes a rebrand a find-replace
  across every component.
- **Values:** Primitive scale 5–9 steps per hue; semantic layer is the
  only layer components may consume (lint-enforced); dark mode = remap
  semantic→primitive, zero component changes [P/S].
- **Example:** --mem-color-bg-fill → grey-100 → #FFFFFF; rebrand changes
  one mapping [P on-screen text].
- **Proof:** `hour5-memorisely-token-guide-revolut.jpg` [P].

### E2. Semantic token naming grammar: category-element-priority-state [P]
- **Definition:** Name = prefix (color) + UI element (bg, bg-surface,
  bg-fill, text, border, icon) + optional priority (primary/secondary) +
  optional state (hover/active/disabled). Never appearance names
  ("color-front", "blue-button").
- **Why:** memorisely: six core tokens (color-bg, color-bg-surface,
  color-bg-fill, color-text, color-border, color-icon) mapped onto a
  banking UI; structured names = cleaner systems, and AI codegen reads
  token meaning from names — hex-only tokens make AI guess [P caption].
- **Values:** Start with the 6 core color tokens; add priority/state
  layers only when a component needs them; same grammar for spacing/
  radius/type tokens [P/S].
- **Example:** color-text-primary, color-border-disabled,
  color-bg-fill-hover [P pattern].
- **Proof:** `hour5-memorisely-token-naming.jpg` [P].

### E3. Never assign primitives directly to components [P]
- **Definition:** A component bound to a primitive (Blue) breaks when the
  primitive changes for another purpose; bind to a role token (Button Blue
  / Text Blue) that references the primitive.
- **Why:** glean_ux Tokens 101: changing the blue primitive would hit both
  buttons and headings; separate semantic variables let buttons change
  without touching text — "watch the magic" one-variable update.
- **Values:** Figma: Primitives collection + semantic Colours collection
  aliasing it [P]; code: components import semantic tokens only; audit
  rule — grep for primitive names in component files = 0 [S].
- **Example:** Button Blue → new primitive updates every button app-wide,
  Text Blue unchanged [P].
- **Proof:** `hour5-glean-ux-design-tokens-101.jpg` [P].

### E4. Five foundational tokens before components [P]
- **Definition:** Minimum viable system = (1) color roles (semantic names,
  not teal-500), (2) spacing on a 4pt grid, (3) type scale, (4) nested
  radius, (5) two shadows (sm surfaces, lg toasts/overlays).
- **Why:** designmotionhq builds a full card screen from just these five;
  most inconsistency is these five decided ad hoc per screen.
- **Values:** Spacing multiples of 4 (8/16/24…), padding token not 13px
  [P]; type scale 28/20/16/13 [P]; nested radius outer = inner + padding
  (24 = 8 + 16) [P, visually read]; shadow-sm for cards, shadow-lg for
  toasts/menus [P]; layer order background → surface → text → components
  → toast [P via MU].
- **Example:** Sprint-review card: avatar, title 28, rows radius 8 inside
  card radius 24 padding 16, CTA filled primary [P thumbnail].
- **Proof:** `hour5-designmotionhq-five-tokens.jpg` [P, visually read].

### E5. Token audit before system build [P/S]
- **Definition:** Start by auditing the existing app's actual colors/type/
  spacing, grouping near-duplicates, then naming primitives — don't invent
  a palette in a vacuum.
- **Why:** memorisely starts from Revolut's real 7 hexes; glean_ux step 1
  is listing colors on screen before creating variables.
- **Values:** Audit output = unique hex list with usage counts; merge
  colors within ~2% lightness; target ≤10 primitives per hue family before
  semantic mapping [S].
- **Example:** 7 hexes → grey-100…500 + blue-100…400 [P].
- **Proof:** `hour5-memorisely-token-guide-revolut.jpg` [P];
  `hour5-glean-ux-design-tokens-101.jpg` [P].

## F. Search/filter + profile/settings depth

### F1. Search entry: real bar at top, never a hidden icon [P/S]
- **Definition:** Search-first screens open with a full-width search bar
  (placeholder naming the corpus: "Search shoes, gear, brands"), not a
  corner magnifier icon over a blank state.
- **Why:** byandrej step 1: "a tiny icon in the corner is easy to miss; put
  it right at the top" — blank "Nothing here yet" explore screen wastes
  the landing.
- **Values:** Bar height 48–52, radius 12–full, icon 20 leading, placeholder
  15–16 muted, margins 16; autofocus only when search is the screen's sole
  job (keyboard up = content hidden) [S].
- **Example:** Explore before: blank + tiny icon; after: prominent bar [P].
- **Proof:** `hour5-byandrej-search-screen.jpg` [P].

### F2. Pre-query state: recent searches + clear-all [P/S]
- **Definition:** Before typing, show recent searches (tappable rows) with
  a Clear all action; add trending/suggested only below recents.
- **Why:** byandrej step 2: blank screen leaves people guessing; recents
  let users resume ("Trail running shoes, Rain jacket, Merino socks,
  Headlamp").
- **Values:** Show ≤5 recents, row height 48, clock icon 18 muted leading,
  trailing remove × per row optional; section label RECENT 12–13 semibold
  uppercase + Clear all trailing [P visual pattern / S numbers]; persist
  recents locally, never sync without account consent [S].
- **Example:** 4 recents + Clear all under the bar [P on-screen text].
- **Proof:** `hour5-byandrej-search-screen.jpg` [P].

### F3. Filters as visible chips, one tap away [P/S]
- **Definition:** Top filters (In stock, Price, Size, Brand) render as a
  horizontal chip row under search; full filter sheet holds the long tail.
  Active chips are filled and countable.
- **Why:** byandrej step 3: hidden filter menu gets ignored; chips keep
  filtering one tap away and show current state.
- **Values:** Chip height 36–40, padding-x 14–16, gap 8, radius full;
  selected = filled accent + check or × to clear; row scrolls with next
  chip peeking ≥24; results count updates live ("128 results") [S];
  Clear-all appears when ≥1 filter active [S].
- **Example:** In stock / Price / Size / Brand chip row [P].
- **Proof:** `hour5-byandrej-search-screen.jpg` [P].

### F4. Clear (×) inside the search field [P/S]
- **Definition:** Once text exists, an × clear button appears inside the
  field trailing edge; one tap empties query and returns to pre-query
  state (F2), keeping focus/keyboard.
- **Why:** byandrej step 4: deleting letter-by-letter is slow; clear is
  the most-used search action after submit.
- **Values:** × glyph 16–18 in 32–36 hit area, appears at ≥1 character;
  Cancel text button trailing outside field on iOS pattern dismisses
  search entirely [S].
- **Example:** Query "trail" → × → recents return [P pattern].
- **Proof:** `hour5-byandrej-search-screen.jpg` [P].

### F5. Settings anatomy: profile card → grouped sections → isolated logout [P/S]
- **Definition:** Settings opens with a profile card (avatar/initials,
  name, email — whose account), then labeled groups (ACCOUNT /
  PREFERENCES / SUPPORT), then Log out alone at the bottom in red.
- **Why:** byandrej: 10 flat rows are hard to scan; grouping + identity
  card + quarantined session-ending action fix scanning and safety.
- **Values:** Profile card padding 16, avatar 44–48, name 16 semibold,
  email 13 muted; section label 12–13 semibold uppercase muted, 20–24
  above group; rows 52–56, icon 20 leading, value text 14 muted trailing
  ("English", "2.4 GB") + chevron; logout row centered red text, separated
  by ≥24 gap [P visual / S numbers].
- **Example:** Mia Lane card; Account/Notifications/Privacy; Dark mode/
  Language/Storage; Help/About; Log out [P, visually read].
- **Proof:** `hour5-byandrej-settings-screen.jpg` [P, visually read].

### F6. Binary settings are inline toggles; settings save model is explicit [P]
- **Definition:** On/off settings (dark mode, notifications) toggle inline
  in the row — never push a screen. Light preferences save instantly;
  identity/security changes (email) require explicit Save. Destructive
  actions live in a quarantined danger zone with typed confirmation.
- **Why:** byandrej step 3 + designmotionhq "Settings is a system":
  instant-vs-explicit, group by user task not database table, search
  settings when >~20 rows ("nobody scrolls to row 40"), show changed
  state visibly with undo/reset, quarantine destructive (type workspace
  name to delete).
- **Values:** Toggle 51×31 iOS / Material switch Android, row tap also
  flips it; changed indicator dot 6–8 or "Modified" tag + reset per
  section; settings search appears at ≥20 rows, filters instantly
  ("Email digest"); danger zone last, red border/text, confirm requires
  typing the exact name for irreversible deletes [P pattern / S numbers].
- **Example:** Dark mode + Notifications toggles on; Language/Storage
  rows show value + chevron; Delete workspace behind typed confirm [P].
- **Proof:** `hour5-byandrej-settings-screen.jpg` [P];
  `hour5-designmotionhq-settings-system.jpg` [P].

---

## Motion notes (described, not frame-extracted)
- Toast stack: spring damping 20 / stiffness 180, max 3, reflow on
  dismiss [P, designmotionhq].
- Permission flow sequence: launch dialog (wrong) → value action → soft
  prompt → system dialog → success notification [P, theglidestudio].
- Notification taxonomy reel: cursor highlights 8 mockups in sequence
  01→08 [P, ale.uiux].
- Token card build: five tokens highlighted in turn on one card, then
  dark/light toggle [P, designmotionhq].

## Gaps remaining
- Widgets: no first-party iOS WidgetKit / Android Glance account found —
  sizes/refresh budgets above are [S]; verify against platform docs in
  integration.
- Accessibility: one lived-experience account; no VoiceOver gesture/
  rotor or TalkBack-specific teaching post found this hour.
- Push: no frequency-cap / opt-out-rate data from sources; caps in A8 [S].
- Data-viz: no mobile chart-library (scrub gesture implementation) source;
  D3 values [S] anchored to kadapps visual.
