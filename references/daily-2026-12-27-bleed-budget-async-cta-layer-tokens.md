# Daily 2026-12-27 — bleed budget, async CTA, contextual layer tokens

Evidence: [W] watched frames, [L] voiceover (local transcription),
[V] opened official page, [O] observed repo, [S] synthesis. Guide only —
no links/handles in lessons. Instagram evidence is curation-account
examples (reposts prove what travels, not author reasoning).

## Coverage (watch+listen backlog — curation account COMPLETE)
- Redesign-studio account: download retry 0/3 again (login-wall,
  not bypassed, no cookies). Reels watched stays 0/200; carousel
  covers frame-verified 100/100 (2026-12-25). This is now the only
  backlog item; retry daily, never bypass.
- Curation account: final 68 reels downloaded sequentially (indices
  207–274, no 429, no failures), 1,224 frames read visually
  (68 contact sheets × 18), voiceovers transcribed locally
  (whisper-tiny): 24 usable, 44 music-lyrics/trivial/silent
  (frames are the evidence). Cumulative **275/275 watched —
  account complete**. Caption-vs-frame mismatches in every batch;
  frames trusted.

## 1. Controlled bleed budget [W]
Requirement: hero/product feels bigger than its card. Thought:
"that object is the point." Decision: exactly one element may break
its container edge (planet, plane, product overflowing the card),
and only when the cropped part is non-informative. Bleed fails the
moment it crops decision data — a CTA bleeding off-edge, a product
silhouette whose shape is the spec. One bleed per screen; a second
bleed is just a layout error. Background carries the mood, the
bleeding object carries identity, text stays inside the safe grid.

## 2. State-as-shape needs a static twin [W]
Fill level = temperature, equaliser bars = playing, arc = progress,
waveform = resume point: shape/motion states read faster than
numbers at a glance. But every shape-state needs a static twin —
numeric/text value beside it and a reduced-motion fallback —
because shape alone fails colour-blind, low-vision, and
motion-sensitive users, and none of the source reels ship one.
Arc beats gradient ring (one variable, one meaning). Compose:
animate the shape, expose the value in semantics; Flutter:
CustomPainter + Semantics label with the number.

## 3. Sell screen ≠ use screen; browse ≠ decide [W]
Saturation and scale are spent on entry (onboarding, marketing
hero) and withdrawn for reading/working (white data screen,
checklist). Same split inside one app: light dense list for
scanning, dark hero surface for deciding. Keep exactly one accent
and one type family across the seam so it reads as one product.
Anti-patterns in frames: full card number on a marketing screen;
proof (rating, donation chips, spec callouts, itemised bundle
price) belongs attached to the artefact it defends — straddling
the photo edge, leader lines on the object, price breakdown under
the CTA — not in a separate trust section.

## 4. CTA owns its async state machine in place [W+L]
Requirement: pay/submit without losing place. Thought: "did it go
through?" Decision: the button itself morphs Pay now → spinner →
check in the same footprint, no navigation, no layout shift;
ease-out-back/overshoot reserved for success only. The reels omit
the failure state — specify it (error morph + retry in place,
entered data preserved) or the pattern is incomplete. Not for
long operations: those need progress + escape, not a spinner in a
button. Compose: AnimatedContent on button content, fixed height;
Flutter: AnimatedSwitcher keyed by state, same constraints.

## 5. Authored intermediate states; affordance = future state [W+L]
- Liquid/mass morphs need an authored intermediate keyframe
  (thumb stretches to full-track oval, ~300ms) chained so one tap
  plays the full gesture; tweening end states alone doesn't sell
  physics. Same for icon morphs (bars → line → X, 2026-12-26).
- Confirmation triple-encoding: colour fill + ring-burst/scale +
  count delta confirm at different distances/times; reserve burst
  for the primary like, never feed rows.
- Affordance icon encodes the future state when current state is
  already legible elsewhere (password eye shows "reveal" because
  dots already say hidden); encodes current state only when
  otherwise invisible. Pair with toggling accessibility label.
- Time-pressure glyph budget: under time stress (incoming call)
  binary choice first by position/colour, branching deferred
  behind commitment as plain text — the one legitimate icon-only
  exception to icon+label. Icon-only rails otherwise are earned
  only by prior labelled exposure + tooltip + active indicator.
- Hover-reveal CTAs do not transfer to touch: CTA/count exist at
  rest on mobile; hover state translates to pressed/focused.
- Rolling digit readout coupled to slider thumb: value moves
  continuously during drag (masked digit column, neighbours peek),
  never updates only on release. Compose AnimatedContent per
  digit; Flutter clipped translate column. Tabular fixed slots.
- Speed-dial: sub-actions emerge from behind the FAB (origin =
  FAB), + rotates to X, colour-inverted vs primary, labels on
  every item (frames omit them — required), max ~3 sub-actions.
- Price-block baseline lock: numeral + "per month" one row,
  period ≤50% size baseline-aligned; identical perk-row order
  across tiers so comparison is scanning, not re-reading.
- Date-cell state ramp: fixed square cells, none → tint
  (preview) → solid (selected); three states, three treatments.

## 6. Bound, not copied; skeleton-first proof [W+L]
Flow connectors, annotations, and smart-animate layers must stay
bound to what they reference; detached copies rot silently —
generalises to component instances, tokens, spec diagrams.
Non-happy states are generated from the happy layout in the same
pass (empty copy, placeholder chart, skeleton mirroring final
geometry) or layout shift and generic copy teach distrust.
Skeleton-first proof by skin swap: wireframe → grey → light →
dark with identical slot geometry; if colour/art arrival forces
re-spacing, the wireframe wasn't finished. Numbered sketch
inventory: callouts + element list on paper = build checklist;
unnumbered elements don't enter hi-fi. Mockup fidelity is a
choice: clay when UI is the subject, real device only when
scale/context is the claim. Silhouette-first icons: grey
silhouette readable test → gradient, one light direction →
hue-matched shadow; palette declared before building.

## 7. Verified: nothing new; 4KB budget; grouping; layer tokens [V/O]
GitHub/docs: no releases since 2026-12-26 (Compose 1.13.1 /
m3 1.5.0 / BOM 2026.12.00, material_ui 1.14.0, repos quiet,
M3/HIG/WCAG unchanged — WCAG 2.2 AA stands, WCAG 3 draft
contrast TBD). Worked instead:
- Flutter stable corrected: **3.50.4 / Dart 3.14.4** (Dec 21),
  not 3.50.3. Pin ≥3.50.4 when Flutter UI overlays an Android
  platform view (Impeller Vulkan GPU leak fix); otherwise no
  design/API change.
- Live Activity state is a **4KB budget** [V]: attributes >4KB
  fail start; APNs payload ≤4096 bytes. IDs + scalars + short
  strings only, detail fetched on tap; same discipline for
  Android ongoing-notification extras. (U05 retired.)
- iOS notification grouping mechanism citable [V]: one
  threadIdentifier per conversation/entity, summary format
  sentence with count + entity ("3 more messages from Alice");
  grouping threshold/settings still do-not-quote. (U03 mechanism
  retired; U02 max actions still unverified — design ≤2.)
- Contextual layer tokens [O, Carbon design system]: `$layer`
  has no value; containers assign layer-01/02/03 by nesting
  depth, themes swap values only. M3 surface-container steps are
  absolute — the author must know depth, which breaks when a
  card is reused in a sheet/dialog. Fix: ambient depth context
  (Compose CompositionLocal / Flutter InheritedWidget), cap 3
  steps then border, components ask for "layer" and containers
  decide the step. Prevents same-fill card-in-sheet
  disappearance and dark-mode depth collapse.
- Motion tokens named by intent [O]: productive (task, fast —
  70/150ms class observed) vs expressive (moment) naming over
  M3 standard/expressive springs; sub-100ms only for
  user-caused state flips (press/hover), never entrances.
  Full Carbon duration scale not read — do not quote beyond
  70/150ms.

## Contradictions noted (frames vs skill — skill wins)
Icon-only bottom nav (repeated), neumorphic low-contrast tiles,
dual "on" colours / one hue for every job, corner-cut CTAs vs
concentric radius, four equal verb tiles with no primary, full
card number displayed, white-on-orange and micro-label contrast
failures, sub-44 targets (size rail, colour dots), pricing cards
with no CTA/highlighted tier, swipe-to-buy with no labelled
button, ambient drifting-blob backgrounds whose contrast must
pass at every blob position (type off blob centres, GPU +
reduced-motion cost counted). Curation rewards look; final frames
repeatedly ship tiny low-contrast grey subcopy — never copy type
sizes from curation frames.
