# Daily 2027-01-01 — technique contrast, banner contract, date-picker variant

Evidence marks: [W] watched frames, [L] listened/transcribed voiceover,
[V] opened official page, [O] repo-observed, [S] synthesis. Captions were
screening index only, never evidence. No handles/post links in rule text.

## Counts (honest)

- Backlog redesign-studio account: retry 3 attempted / 0 downloaded, all
  rc=1, 0 bytes, "Instagram sent an empty media response" — 5th identical
  failure (Dec 28–Jan 1), still 0/200 watched, login wall never bypassed.
  Recommendation [S]: stop daily retries until a changed condition exists;
  keep it as the only backlog item, retry on condition change, not calendar.
- New author account: 64 own reels listed complete, first 48 attempted,
  47 downloaded, 1 unavailable (empty-media). 47/47 contact sheets read
  visually (18-frame tiles, ≈800 frames), 47/47 transcribed locally,
  17 usable voiceovers, 30 music-only/no-speech (frames = evidence).
  16 reels remain (older tutorial style per caption index, lower priority).
- 429: 0 real. One false alarm — substring "429" inside a profile-picture
  URL in a successful (rc=0) response; full raw response had been saved
  before screening (Dec 31 lesson), detector fixed to error patterns.
  Dec 31's unretained 429 may have been the same false positive —
  unprovable, payload was not kept. Rule: a 429 stop requires an error
  response (HTTP 429 / "Too Many Requests" / rate-limit error body),
  never a substring anywhere in a success payload.
- Account caveat [W]: web/landing + AI-asset-workflow heavy, many duplicate
  concepts (≈25 unique of 47). Mobile transfer is principles, not recipes.
  Count distinct patterns, not reels, when judging account depth [S].

## Instagram patterns (requirement → user thought → decision → tradeoff)

### 1. Anti-clone = contrast of technique, not of colour [L][W]
Requirement: product must not look like every AI-generated competitor.
User thought: "seen this dark gradient + neon before" → distrust before
content is read. Decision: three levers — (1) contrast the *technique*
(tactile texture/photo/3D vs flat vector), (2) unexpected type pairing
(serif display for a tech product), (3) one alive personality element
(mascot/illustration). Frames confirm serif headlines over tactile heroes.
Tradeoff: each lever costs asset production; pick 1–2, not all three [S].
Rule: **technique-contrast audit** — for any screen mistakable for a generic
AI template, name exactly 1 primary contrast lever (technique / type /
personality), max 2 per flow [S]. Lever lives in theme tokens (display font
family, hero asset slot), not per-screen hacks. Extends anti-AI-made 10
instructions; does not replace them.

### 2. One hero detail carries "premium"; rest stays flat [L][W]
Requirement: premium feel on a small budget. User thought: judges quality
by the single most salient element. Decision: spend the whole visual budget
on ONE detail (hero occupies ~40–60% of hero area [W]), surrounding UI plain,
typography quiet. Tradeoff: hero asset must be sharp at display size
(creator upscales textures before export [L]); a blurry hero inverts it [S].
Rule: **hero-detail budget** — one element per key screen (onboarding,
paywall, empty state) gets the budget: hero ≤60% viewport height, asset
≥2x display px, surrounding type ≤2 sizes, everything else flat tokens [S].
Compose: fixed height fraction + `ContentScale.Crop`; Flutter:
`FractionallySizedBox` heightFactor ~0.5 + `cacheWidth` = 2x logical width.

### 3. Metaphor before style [L][W]
Requirement: differentiation that survives copying. User thought: remembers
the idea, not the palette. Decision: concrete metaphor tied to the product
promise first (nostalgia detail props, explicitly "not a retro style site,
but the details" [L]; containment metaphor for security [W]), style serves
metaphor. Tradeoff: metaphor must map to a real user job or it is decoration.
Rule: **metaphor-before-style** — write promise → metaphor object → 2–3
detail props before palette/type; ban full period costume. Props are assets,
layout stays native (Compose/Flutter alike).

### 4. Mascot as a state system, not a picture [L][W]
Requirement: personality that works inside product flows. Decision: mascot
generated once, *all states* animated, transparent-background drop-in assets
reused across hero, phone mockup, cards [L][W]. Tradeoff: unplanned state
coverage confines mascot to marketing surfaces [S].
Rule: **mascot state contract** — mascot ships only with a state map
(idle/success/error/empty/loading) bound to real UI states; state crossfade
200–300ms, no mascot motion during data entry [S]. Compose `AnimatedContent`,
Flutter `AnimatedSwitcher`, transparent assets preloaded.

### 5. Physics sentence before motion code [L]
Describe each animation in words / map physics step by step before building;
prototype the riskiest asset (3D model) in isolation before assembling [L].
Rule: every non-trivial animation starts as one written sentence (object,
from→to, ms, easing, trigger); riskiest motion/asset prototyped alone first.
Extends the motion-spec schema; no new values.

### Corrections / not proven
- Fintech "one number first" reel: frames show talking-head + card overlay,
  **no dashboard visible** [W] — creator claim only, no rule taken (hero
  number already in skill from 2026-12-26 complete account).
- "Design system in 10 seconds" / "5 skills" captions unsupported by frames
  [W] — excluded. Caption ≠ screen proof, again.
- Isometric-from-basic-shapes recipe [L][W] is niche (B2B/fintech onboarding
  only); not a general rule. If used: static vector, animate 1–2 elements
  (float ±4dp, 2.4s ease-in-out), never full-scene animation [S].

## GitHub/docs — nothing new since 2026-12-31

No new stable release (Jan 1). Pins stand: Compose 1.13.1 (latest update
Dec 16, 2026 [V developer.android.com], alpha 1.14.0-alpha03), Material3
1.5.0 / BOM 2026.12.00, Flutter 3.50.4 / Dart 3.14.4 (docs reflect 3.50 [V];
archive table JS-loaded, pin standing not newly re-verified; next stable
Feb 2027, branch cutoff Jan 5 — watch next week), material_ui 1.14.0
(not re-checked today — gap), WCAG 2.2 AA (WCAG 3 Editor's Draft Dec 9,
2026, not a Recommendation), HIG no tracked change since Dec 17, 2026
(third-party tracker only — do-not-quote as Apple-official).
Do-not-quote list unchanged; date-picker day-cell/container dp added below.

## Repo pattern: banner contract [O] (Shopify Polaris Banner, opened)

Requirement: persistent condition stays visible until resolved, scoped to
exactly what it affects, without training users to ignore it. User thought:
"this screen or whole app? act now? can I dismiss it?"
- **Placement = scope**: page-top full-width / inside section below heading
  (pared-back) / immediately above-below element [O].
- Dismissible by default; non-dismissible only if critical or required
  action. Success → toast/snackbar unless delayed, persistent, or has CTA.
- Single theme, 1–2 sentence body, ≤1 primary action, never marketing,
  never a substitute for making the UI action clear, never the primary
  entry point to regular actions [O]. Scarcity is part of the contract:
  persistence buys findability, costs attention [S].
- **Announce by tone**: critical/warning assertive (`role=alert`), others
  polite (`role=status`); live on content update with opt-out [O].
- **Focus discipline** (sharpens Dec 31 error-summary rule): move
  accessibility focus only after a user submit/action that caused it,
  **never on load or appearance**; no alert tones for non-immediate info [O].
  Form failure = banner/summary at top + inline field errors, always both
  — independent confirmation of Dec 31 from a second system [O].
- Icon + colour together; remove icon only when space forces it [O].
- Compose/Flutter [S]: tone is a closed enum, never a raw colour parameter;
  `liveRegion` assertive for critical/warning else polite; close target
  ≥48dp; enter fade+slide 200ms ease-out in a **reserved slot** (Dec 30
  layout-shift rule — banner must not push tappable rows), dismiss collapses
  200ms, reduced-motion = fade only.

## Authoritative topic: date-picker variant by temporal distance [V]

Sources opened: m3.material.io date-pickers guidelines, api.flutter.dev
`showDatePicker`. Compose API names via search snippet only [flagged].
- **Distant/known dates (DOB, expiry): do NOT use modal calendar** — input
  first (modal input or docked), calendar toggle retained [V M3]. Calendar
  paging is for near dates; "don't make me swipe 300 months."
- Near date/range → calendar: full-screen modal on compact (readability +
  touch target), docked at ≥840dp (text-field dropdown 840–1199dp+);
  picker size does **not** scale responsively — don't stretch [V M3].
- Bounds + selectable-days enforced in state; initial date must satisfy
  predicate (Flutter asserts [V]); confirm disabled until valid selection
  (Compose: caller owns enablement from `selectedDateMillis` [V-search]).
- Cancel/outside discards the draft — never mutate the field on tap;
  Flutter Future resolves null on cancel [V]. Full-screen adds X + Save [V].
- Today vs selected distinguished by colour **and** fill [V] — still add
  semantics/text, colour+fill is not a label [S].
- Format error ≠ invalid-date error: distinct strings (`errorFormatText`
  vs `errorInvalidText` [V]), hint shows locale format, typed value never
  cleared on error.
- Flutter `showDatePicker` has **no state restoration** [V] — use restorable
  route + `DatePickerDialog` when process death matters.
- Numeric honesty: M3 guidelines page carries no dp specs; day-cell and
  container dp are **do-not-quote** from this run (third-party 40/48dp
  claims seen, not adopted). Usable verified numbers: 840dp breakpoint,
  existing 48dp target / 28dp dialog radius / 24dp dialog padding.

## Acceptance tests
- DOB field: input-first, bounds ≤ today, format vs invalid errors distinct,
  typed value preserved. Modal-calendar-only DOB = fail.
- Booking range (phone): full-screen range, bounds + predicate, cancel
  leaves field unchanged, Save commits both endpoints.
- Warning banner: dismissible by tone, ≤1 primary action, live-region by
  tone, no focus steal on load, focus move only post-submit, slot reserved
  (no row shift), icon+text not colour-only.
- Negative: success as non-dismissible banner with 2 CTAs → convert to
  toast/snackbar.
- Anti-clone screen: exactly 1 named contrast lever; hero ≤60% viewport,
  asset ≥2x; mascot (if any) has full state map or is removed.
