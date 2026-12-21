# Hour 4 — Authoritative commerce, AI chat, maps, agent-skill guidance

> Scope: official sources only, opened 2026-12-21. Every numeric claim below was read on the opened page cited next to it, unless marked **UNVERIFIED — do not cite as fact**. No Instagram used. No copyrighted video downloaded; motion is described from official text specs.
> How to use: each rule = Definition / Why / Exact values (or "no official numeric value") / Example / Proof (source URL). If a value is a design recommendation synthesised from a qualitative official rule, it is labelled **SYNTHESIS**, not an official number.

## Sources opened (proof index)

1. Baymard — Cart Abandonment Rate: 50 Statistics (2026), last updated Oct 28, 2026 on page: https://baymard.com/blog/cart-abandonment-rate
2. Apple HIG — Apple Pay: https://developer.apple.com/design/human-interface-guidelines/apple-pay
3. Google Pay API for Android — Brand guidelines / best practices: https://developers.google.com/pay/api/android/guides/brand-guidelines
4. W3C WAI — What's New in WCAG 2.2 (WCAG 2.2 Recommendation 5 Oct 2023): https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/
5. Apple HIG — Generative AI: https://developer.apple.com/design/human-interface-guidelines/generative-ai
6. Apple HIG — Maps: https://developer.apple.com/design/human-interface-guidelines/maps
7. Material Design 3 — Easing and duration tokens: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs/
8. Material Design (M2) — The motion system: https://m2.material.io/design/motion/the-motion-system.html
9. Agent Skills — Specification: https://agentskills.io/specification
10. Agent Skills — Evaluating skill output quality: https://agentskills.io/skill-creation/evaluating-skills
11. Agent Skills — Optimizing skill descriptions: https://agentskills.io/skill-creation/optimizing-descriptions
12. Anthropic Claude Platform Docs — Skill authoring best practices: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices

---

## A. E-commerce checkout

### A1. Budget form elements, not just steps
- **Definition:** A *form element* = every displayed field, checkbox, dropdown, radio interface in the default flow; *form fields* = text-entry fields only. Count both separately.
- **Why:** Length/complexity is a named abandonment cause; most checkouts show far more than an ideal flow needs.
- **Exact values (verified, Baymard [1]):** ideal flow as short as **12–14 form elements (7–8 form fields)**; average US checkout **23.48 form elements displayed by default (14.88 form fields)**; **20–60% reduction** in displayed elements possible for most checkouts; **17%** of US shoppers abandoned due to "too long / complicated checkout"; **70.22%** average documented abandonment = unweighted mean of **50 studies, 2006–2025, range 55–84%**; **35.26%** potential conversion increase for average large site from solvable checkout UX issues; **$260B** recoverable on **$738B** US+EU sales (Baymard's extrapolation — treat as vendor estimate, not a guarantee for any one store).
- **Example / pass-fail:** Count default-visible elements in guest checkout. PASS ≤14 elements / ≤8 fields for a standard physical-goods checkout; FAIL if >14 without conditional hiding (e.g. billing address hidden until "different from shipping" is chosen). Regulated/financial checkouts may legitimately exceed this — document why per extra element.
- **Proof:** [1].

### A2. Show total cost early; never surprise with extra costs
- **Definition:** Total = items + shipping + tax + fees, or a clearly-labelled estimate with what is still unknown, visible before payment authorisation.
- **Why:** Extra costs are the top non-browsing abandonment reason.
- **Exact values (verified, Baymard [1], excluding "just browsing"):** **40%** extra costs too high (shipping/tax/fees); **20%** delivery too slow; **19%** didn't trust site with card; **18%** forced account creation; **17%** too long/complicated; **17%** errors/crash; **13%** returns policy; **12%** couldn't see/calculate total up-front; **10%** card declined; **9%** not enough payment methods; **42%** abandoned because "just browsing / not ready to buy" (separate segment). Note: an older Baymard statistics page found in search listed different percentages (e.g. 48% extra costs) — **do not mix vintages**; cite the page + date you used.
- **Example:** Cart shows "Subtotal ₹X · Shipping calculated at checkout" is weaker than showing estimated shipping+tax in cart; payment sheet line items must explain charges/discounts/pending costs (Apple [2]).
- **Proof:** [1], [2].

### A3. Guest checkout first; account creation after purchase
- **Definition:** A buyer can pay without creating a password/account; account offer appears on confirmation, prefilled from checkout data.
- **Why:** Forced account creation is a measured abandonment cause (18%, [1]).
- **Exact values:** No official numeric threshold; rule is binary. Apple: "Avoid requiring account creation before purchase… ask on the order confirmation page. Prepopulate as many registration fields as possible" [2]. Google: "Let your customers make purchases without an account… allow them to do so after they complete their purchase" [3].
- **Example / pass-fail:** FAIL if email+password creation gates the Pay button. PASS if guest pay is the most prominent path and account creation is post-purchase + prefilled.
- **Proof:** [1][2][3].

### A4. Wallet pay (Apple Pay / Google Pay) is primary, equal-or-larger, never hidden or shrunk
- **Definition:** System wallet button rendered only via the platform API/assets, initiating only the payment sheet, shown wherever payment methods are shown if supported/credentialed.
- **Why:** Wallet removes card/address typing; hiding/shrinking it re-imposes the form burden in A1.
- **Exact values (verified):**
  - Google Pay Android [3]: minimum clear space **8 dp on all sides**; button minimum width **90 dp**; "Buy with Google Pay" minimum width **152 dp**; mark clear space **≥0.5× height of the super G** on all sides; size **equal to or larger than** other buttons; dark button on light bg, light on dark/colourful; never create/alter own button, never translate "Pay", use same style throughout.
  - Apple Pay [2]: if APIs show an active Wallet card, Apple Pay **must be primary (not necessarily sole)** everywhere APIs are used; don't separate into a different step/flow; don't hide or make appear unavailable — if size/colour missing, point out problem after tap; custom button must not display "Apple Pay"/logo (use mark/text on same page instead); mark graphic is never a button; website icon **60×60 pt (120×120 px @2x, 180×180 px @3x)**.
- **Example:** Product page: wallet button for single-item buy-now (excluding cart items) + cart express checkout for multi-item, single shipping method/destination [2][3]. Collect size/colour/quantity, gift message, promo, shipping speed, per-item destinations **before** the sheet — sheet confirms one payment method (Google) / one shipping method+destination (Apple) [2][3].
- **Proof:** [2][3].

### A5. Payment-sheet content: essential only, line items short, disclose pending costs
- **Definition:** Sheet shows card, amount incl. tax/fees, shipping options, contact — nothing extraneous.
- **Why:** Extraneous fields confuse and raise privacy concern (e.g. shipping address for an emailed gift card implies physical delivery) [2].
- **Exact values:** No numeric limit official; qualitative pass/fail: each line item = label + cost, fits **a single line** where possible; recurring line item includes frequency; Pay line = "Pay [Business_Name]" matching bank-statement name; marketplace = "Pay [End Merchant (via Your Business)]"; unknown final total → explain + subtotal marked **Amount Pending** [2]. Confirmation/receipt identifies wallet without full account number, e.g. "Network •••• 1234 (Google Pay)" / "Paid with Google Pay" [3]; Apple example "1234 (Apple Pay)" [2].
- **Example:** Coupon: support entry in sheet and/or display active code on sheet, especially express checkout [2].
- **Proof:** [2][3].

### A6. Errors: forgiving parsing, specific in-sheet recovery, no duplicate progress UI
- **Definition:** Accept equivalent input formats; report the exact field + fix; let system sheet own progress.
- **Why:** Errors/crashes = 17% abandonment reason [1]; forcing business-logic formats creates false errors.
- **Exact values / examples (verified, Apple [2]):** 5-digit ZIP required but user enters ZIP+4 → ignore extra digits, don't error; phone with/without dashes/country code → accept; invalid data → system highlights field, custom message in detail view, correct status code; missing option → highlight/warning + auto-navigate to field; during payment, **defer to payment sheet** — extra spinners confuse transaction state.
- **Proof:** [1][2].

### A7. WCAG 2.2 forms/checkout criteria that change mobile design
- **Definition / exact values (verified, W3C [4]; WCAG 2.2 adds 9 criteria over 2.1, 4.1.1 Parsing obsolete):**
  - **2.5.8 Target Size (Minimum) AA:** pointer target **≥24×24 CSS px**, except spacing (24 px-diameter circles centred on undersized targets don't intersect another target/circle), equivalent control, inline, user-agent control, essential. *Note:* this is a floor, not a mobile design target — platform touch guidance is larger (not verified in this hour's opened pages; do not cite a platform number from this file).
  - **3.3.7 Redundant Entry A:** information already entered in same process, required again, must be **auto-populated or available to select**; exceptions: essential, security, no longer valid. → "Billing same as shipping" prefill, not re-typing.
  - **3.3.8 Accessible Authentication (Minimum) AA:** no cognitive function test (remember password, solve puzzle, transcribe code) required at any auth step unless alternative, mechanism (password manager support, copy-paste), object recognition, or personal content. **3.3.9 AAA** drops object-recognition/personal-content exceptions.
  - **2.4.11 Focus Not Obscured (Minimum) AA:** keyboard-focused component not entirely hidden by author content (sticky checkout footer/banner is the classic failure); **2.4.12 AAA:** no part hidden; **2.4.13 Focus Appearance AAA:** indicator area ≥ **2 CSS px thick perimeter** of unfocused component and **≥3:1** contrast focused vs unfocused.
  - **2.5.7 Dragging Movements AA:** dragging functionality achievable by single pointer without dragging, unless essential/user-agent. → quantity/reorder/address-pin must have tap alternative.
  - **3.2.6 Consistent Help A:** repeated help mechanisms (human contact, self-help, automated contact e.g. chat) in same relative order across pages.
- **Example / pass-fail:** Sticky "Pay" bar covering focused promo field = fail 2.4.11. Blocking paste in OTP/password field = fail 3.3.8 mechanism. Re-asking email entered in step 1 at step 3 blank = fail 3.3.7.
- **Proof:** [4]. Older form criteria (labels, error identification/suggestion, input purpose/autocomplete) were **not re-opened this hour** — cite them from earlier references, not this file.

---

## B. AI chat / generative AI UI

Source limit: Apple HIG Generative AI [5] is the authoritative page opened; it gives **no numeric values** for bubble width, streaming speed, typing-indicator timing, or suggestion-chip counts. Any such number in a design must be labelled SYNTHESIS/UNVERIFIED (see §F).

### B1. Disclose AI, set capability limits, offer curated starts
- **Definition:** User can tell where AI is used, what it can/can't do, before relying on output.
- **Why:** Sets expectations, enables informed choice; never trick user into thinking AI content is human-authored; align disclosure with regional regulation [5].
- **Exact values:** None official. Pass/fail: AI surface labelled; limitations stated up front; open-ended prompt/search offers **curated suggestions / diverse predefined example inputs** to get started [5].
- **Example:** Empty chat = capability line + example prompts spanning real intents (not 3 paraphrases of one intent). SYNTHESIS: 3–4 suggestions fits one mobile screen without scrolling — not an Apple number.
- **Proof:** [5].

### B2. Keep user in control: dismiss, revert, retry, refine — with visible effect
- **Definition:** Every generated result has Edit / Undo / Retry / Adjust (or equivalent) near the content; correction produces a clear signal it took effect.
- **Why:** Preserves agency, builds accurate mental model and trust [5].
- **Exact values:** None official. Pass/fail: no generated content is silently applied irreversibly; feedback affordance is voluntary, clear, non-interrupting [5].
- **Example:** AI rewrites a message → original remains recoverable (Undo), Retry generates alternate, Edit opens composer with generated text — not auto-sent.
- **Proof:** [5].

### B3. Confirm before irreversible / high-consequence AI actions
- **Definition:** AI must not automate destructive or hard-to-undo actions (delete, purchase on behalf) without confirmation; consider mistake cost first.
- **Why:** Hallucination + automation compounds harm [5].
- **Exact values:** None official. Pass/fail: purchase/delete/send-on-behalf from chat shows a confirmation summarising exactly what will happen; scoped/blocked requests coach a better request (example in [5]: Image Playground "Unable to use that description" + suggested alternatives).
- **Proof:** [5].

### B4. Hallucination warning + scope factual generation
- **Definition:** UI communicates AI content may contain errors; factual generation only where verified/up-to-date data is available; never where hallucination could misinform and harm.
- **Why:** Models present plausible falsehoods confidently, incl. dates/people details [5].
- **Exact values:** None official. Example: answer surface carries error disclaimer near output (not buried in settings); citations/grounding UI is SYNTHESIS — Apple page opened does not specify a citation format.
- **Proof:** [5].

### B5. Latency feedback: specific status, background option, plain-language failure
- **Definition:** Generative latency is designed for: loading experience or background generation while user does something else; status describes actual work.
- **Why:** Specific feedback reduces uncertainty, makes waiting purposeful [5].
- **Exact values:** None official (no ms threshold on page). Examples verbatim pattern from [5]: instead of "Processing…" use "Finding substitutions for ingredients" / "Summarizing key themes from your notes"; on failure, plain language + clear next step. Streaming-token UI, stop-generation button, and typing dots are SYNTHESIS patterns consistent with, but not specified by, [5] — label them as such.
- **Proof:** [5].

### B6. Privacy, permission, non-AI fallback, inclusivity
- **Definition:** Ask permission before using personal/usage data; use minimum; clear opt-out; disclose server sharing, storage, training use; on-device vs server trade-off stated; great experience when AI unavailable/opted out where AI is complementary.
- **Why:** Trust + agency; models favour common data → bias/stereotype risk; ask rather than infer personal/cultural attributes; test across diverse people [5].
- **Exact values:** None official. Pass/fail: permission request states benefit concisely/specifically; non-AI path exists for complementary features (examples [5]: regular emoji beside Genmoji; reading notifications without summarisation).
- **Proof:** [5].

---

## C. Maps / location UI

### C1. Interactive by default; emphasis style matches content density
- **Definition:** Map supports familiar zoom/pan/rotation; standard/satellite/hybrid; default (fully saturated) vs muted (desaturated) emphasis.
- **Why:** Noninteractive overlays violate map expectations; muted lets information-rich custom content stand out; default aligns with system Maps app [6].
- **Exact values:** **2** emphasis styles. Pass/fail: dense pins/cards → muted; sparse standard map → default. Watch exception: static snapshot, tap opens Maps app [6].
- **Proof:** [6].

### C2. Search + category filter; selection unmistakable; cluster overlap
- **Definition:** Place-finding = search field + category filters; selected element gets outline + colour variation; overlapping POIs collapse to one cluster pin, expanding progressively on zoom-in.
- **Why:** Legibility at low zoom; findability without panning [6].
- **Exact values:** No cluster radius/count threshold official on page — any "cluster within X pt" is SYNTHESIS. Annotation icon string: **2–3 characters** max for readability; default marker red tint + white pin icon, tint/icon customisable to app style [6].
- **Example:** Mall map search filters: clothing, housewares, electronics, jewelry, toys [6].
- **Proof:** [6].

### C3. Attribution/legal visibility with exact padding
- **Definition:** Apple logo + legal link not permanently covered; appear fixed to map, not moving with custom UI.
- **Exact values (verified [6]):** **7 pt** padding on sides, **10 pt** above/below logo/link; if custom card pulls up from bottom, place logo/link **10 pt above the card's lowest resting position**. Temporary coverage is acceptable.
- **Example / pass-fail:** Bottom sheet at lowest detent permanently covering legal link = FAIL.
- **Proof:** [6]. (Google Maps attribution rules were not opened this hour — UNVERIFIED here; check platform docs before citing.)

### C4. Overlays, contrast, place cards, keep location visible
- **Definition:** Overlay level = above roads (default: above roads, below buildings/trees) vs above labels (hides everything beneath, for abstraction/irrelevant areas). Place card styles: automatic, callout (full/compact), caption ("Open in Apple Maps" link), sheet.
- **Why:** Wrong overlay level either hides context or fails to abstract; card must not hide the place it describes [6].
- **Exact values:** Full callout = popover on iPadOS/macOS, **sheet on iOS**; set minimum card width to prevent overflow on small devices (no official pt value); offset card so location stays visible; avoid duplicating info already on screen (choose compact/caption then) [6]. Custom controls need contrast vs map — thin stroke / light drop shadow / blend modes suggested; no contrast ratio given on page.
- **Proof:** [6].

### C5. Indoor maps: detail by zoom, floor picker, bounded scrolling
- **Definition:** Large areas (rooms/buildings) at all zooms; stores/restrooms progressively as zoom increases; floor picker = concise floor numbers list; surrounding streets/POIs for context (dimmed if noninteractive); limit scrolling outside venue, keep part of venue visible.
- **Exact values:** Watch maps: up to **5 annotations** [6]. No indoor zoom thresholds official.
- **Proof:** [6].

---

## D. Motion frame evidence (official text specs, described — no video downloaded)

### D1. Material easing + duration tokens (verified [7])
- **Emphasized set** (most common, expressive): decelerate `cubic-bezier(0.05, 0.7, 0.1, 1.0)`, accelerate `cubic-bezier(0.3, 0.0, 0.8, 0.15)`; emphasized (in-place) is a path interpolator on Android `M 0,0 C 0.05,0 0.133333,0.06 0.166666,0.4 C 0.208333,0.82 0.25,1 1,1`, CSS N/A (use Standard fallback), Flutter `easeInOutCubicEmphasized`.
- **Standard set** (small/utility): standard `cubic-bezier(0.2, 0, 0, 1)`, decelerate `cubic-bezier(0, 0, 0, 1)`, accelerate `cubic-bezier(0.3, 0, 1, 1)`.
- **Durations:** short **50/100/150/200 ms** (small utility; selection controls example **200 ms + Standard**); medium **250/300/350/400 ms** (medium area; FAB→sheet example **400 ms + Emphasized**); long **450/500/550/600 ms** (large expressive, often Emphasized; card→full-screen example **500 ms + Emphasized**); extra-long **700/800/900/1000 ms** (rare, ambient/no input; carousel auto-advance example **1000 ms + Emphasized**).
- **Proof:** [7] (page crawl dated 2026-11-26 in tool output; values read from opened page).

### D2. Frame sequences described from official pattern specs [8]
Use these as start/mid/end storyboards in code review; durations pair with D1 tokens (pairing is SYNTHESIS unless example in D1).
- **Container transform** (persistent container: card→detail, FAB→sheet/menu/player, list item→detail, search bar→expanded search): *Start* container at source bounds/shape, source content visible. *Mid* container dimensions+position+shape animate in tandem; contents pinned to container top edge, scale to container width; fade sequences outgoing→incoming. *End* container at destination bounds, destination content fully opaque. Fade-through variant: outgoing fully fades out before incoming fades in (avoids overlapping translucent frames).
- **Shared axis** (spatial/navigational relation; x = horizontal peers/onboarding, y = vertical stepper, z = hierarchy level): *Start* outgoing at rest, incoming offset along axis. *Mid* both transform in unison same direction + fade-through sequencing. *End* incoming at rest, outgoing gone. Fade variant if fade-through flashing is unwanted (esp. z-axis).
- **Fade through** (no strong relation; bottom-nav destinations, refresh, account switcher): *Start* outgoing opaque. *Mid* outgoing fades out first; then incoming fades in **scaling 92% → 100%** (scale only on incoming, starts at 92% not 0% to avoid excessive attention). *End* incoming 100%, opaque. Also: does not imply horizontal swipeability between destinations.
- **Fade** (enter/exit within screen: dialog, menu, snackbar, FAB): *Start* entering element transparent, **80% scale**. *Mid* fade + scale **80% → 100%** from centre (anchor variant: scale from trigger, e.g. menu from overflow icon top-right). *End* 100% opaque. Exit: fade out only, no scale.
- **Proof:** [8] (M2 motion system; pattern names/definitions — note M3 token page [7] is the current token source; do not present M2 page as M3).

---

## E. Agent-skill guidance update: progressive disclosure + evals

### E1. Progressive disclosure: 3 tiers with token budgets
- **Definition:** Tier 1 metadata always loaded; Tier 2 SKILL.md body on activation; Tier 3 resources/scripts/references only when referenced/needed.
- **Exact values (verified):** metadata **~100 tokens** per skill ([9]; Anthropic overview snippet in search said ~100, body under 5k — opened best-practices page [12] confirms structure, token figures here are from [9]); instructions **<5,000 tokens recommended**; keep SKILL.md **under 500 lines** ([9][12]); reference files **>100 lines** get a table of contents at top [12]; references **one level deep** from SKILL.md, relative paths from skill root, avoid nested chains ([9][12]).
- **Why:** Many skills installed without paying full instruction cost upfront; once loaded, every token competes with conversation [12].
- **Example for this skill:** SKILL.md = routing + core rules + "read references/X when Y" triggers with explicit conditions (not "see references/"); hour references = Tier 3.
- **Proof:** [9][12].

### E2. Frontmatter contract
- **Exact values (verified [9][12]):** `name` **1–64 chars**, lowercase letters/numbers/hyphens only, no leading/trailing/consecutive hyphens, **must match parent directory**; `description` **1–1024 chars**, non-empty, what + when, keywords; optional `compatibility` **1–500 chars**; Anthropic adds: no XML tags in name/description, no reserved words `anthropic`/`claude` in name, description in **third person** [12]. Description style tension to resolve deliberately: agentskills.io says imperative "Use this skill when…" + err pushy, list contexts incl. unnamed-domain cases [11]; Anthropic says third-person descriptive [12]. Both agree: description carries triggering burden.
- **Proof:** [9][11][12].

### E3. Trigger evals (description accuracy)
- **Exact values (verified [11]):** about **20 queries: 8–10 should-trigger + 8–10 should-not-trigger**; negatives must be **near-misses** (shared keywords, different need), not obvious irrelevance; vary phrasing/explicitness/detail/complexity, include casual/typos/realistic context; run each query **3 times** (reasonable starting point), trigger rate = fraction invoked; pass if should-trigger rate **>0.5**, should-not **<0.5** (0.5 = reasonable default threshold); **20×3 = 60 invocations**, script it, stop run early once outcome clear; split **~60% train / ~40% validation**, fixed split, proportional mix, optimise only on train failures, select best by validation pass rate; **5 iterations usually enough**; final sanity: **5–10 fresh queries** never used in optimisation.
- **Example near-misses for this skill:** "write backend API for checkout" (commerce keyword, not UI), "make a logo" (design keyword, not mobile UI coding), "fix CSS print stylesheet" — should-not-trigger; "this Flutter checkout screen looks messy" — should-trigger even without "UI/UX" words.
- **Proof:** [11].

### E4. Output-quality evals (with vs without skill)
- **Exact values / method (verified [10][12]):** start **2–3 test cases** (Anthropic: build **three scenarios** from observed gaps, evals **before** extensive docs [12]); case = realistic prompt + expected output + optional input files, stored **`evals/evals.json`**; assertions added **after** first outputs; run each case **twice: with skill vs without (or previous version snapshot)**; clean context per run; workspace `iteration-N/` with `with_skill/` + `without_skill/` (or `old_skill/`); record `total_tokens` + `duration_ms` in `timing.json`; grade assertions **PASS/FAIL with quoted evidence**, scripts for mechanical checks, LLM judge for the rest, blind comparison for holistic quality; aggregate `benchmark.json` delta = pass-rate gain vs time/token cost (worked example on page: **+13 s for +50 percentage points** probably worth it; **2× tokens for +2 points** maybe not); prune always-pass assertions, fix always-fail, study pass-with/fail-without, tighten on high variance, check **3× time/token outliers**; iterate: failed assertions + human feedback + transcripts → generalise (no narrow patches), keep skill lean, explain why, bundle repeated helper work into `scripts/`.
- **Good vs weak assertions [10]:** good = "output file is valid JSON", "chart has labeled axes", "report includes at least 3 recommendations"; weak = "output is good", exact-phrase brittle checks. Visual "feels right" → human review, not assertion.
- **Proof:** [10][12].

### E5. Authoring degrees of freedom
- **Definition:** High freedom (text heuristics) when many approaches valid/context-dependent; medium (pseudocode/parameterised scripts) when preferred pattern + variation; low (exact scripts) when fragile/consistency-critical/sequence must hold [12]. Test with all target models: smaller models need more guidance, larger models suffer from over-explaining [12].
- **Example:** Checkout field budget = low-freedom numeric rule (A1); AI-chat tone = high-freedom heuristic (B1–B6); motion tokens = low-freedom exact values (D1).
- **Proof:** [12].

---

## F. UNVERIFIED — flagged, do not cite as official fact

Count: **8 unverified items** below (vs verified numeric/rule claims in A–E, counted in report to parent).

1. AI chat bubble max-width %, composer height, suggestion-chip count, streaming chars/sec, typing-indicator timing — no official numeric source opened; any value is SYNTHESIS.
2. Citation/grounding UI format for AI answers — not specified on Apple GenAI page opened.
3. Stop-generation button requirement — consistent with user-control principle [5], not explicitly specified there.
4. Map cluster radius / min cluster count / pin size pt — not on Apple Maps page opened.
5. Google Maps attribution padding / logo rules — not opened this hour.
6. Material (Android) maps/location component specs — no official Material maps page found/opened; do not invent.
7. Platform touch-target numbers (iOS/Android) — not re-opened this hour; WCAG floor 24×24 CSS px [4] must not be presented as the mobile design target.
8. Baymard figures from secondary summaries / older Baymard pages with different percentages (e.g. 48% extra costs, 11.3 fields, 5.1 steps seen in search snippets) — **not verified on an opened page this hour**; the 11.3/5.1 figures in particular must not be merged with [1]'s 23.48 elements / 14.88 fields without opening their source page and checking definitions/dates.

## G. Suggested SKILL.md integrations (for parent to apply — not applied here)

- Checkout section: A1 element budget as pass/fail rubric row; A3 guest-first; A4 wallet prominence + Google 8dp/90dp/152dp, Apple primary-not-sole; A7 WCAG 2.2 rows (2.5.8, 3.3.7, 3.3.8, 2.4.11, 2.5.7).
- AI chat section: B1–B6 as checklist; explicitly mark bubble/streaming numbers as house synthesis if the skill keeps any.
- Maps section: C2 cluster + 2–3 char annotation, C3 7pt/10pt attribution padding, C4 overlay levels + place-card choice.
- Motion section: D1 token table + D2 start/mid/end storyboards (92→100 fade-through, 80→100 fade) as frame-sequence proof substitute until real frames are captured.
- Skill-engineering: E3 trigger eval set (~20, near-misses, 3 runs, 60/40 split) + E4 `evals/evals.json` 2–3 cases with/without; check SKILL.md ≤500 lines / <5k tokens, references one level deep with explicit read-triggers, >100-line references get TOC (this file included — parent may add TOC on integration).
