# Daily 2026-12-28 — boundary state, choice-count controls, nudge, control tokens

Evidence: redesign-studio backlog retry 0/3 (empty media response /
login-wall, not bypassed; reels still 0/200 watched, 100/100 carousel
covers read 2026-12-25). New author account started: 92 own reels
listed, first 48 downloaded, 48 contact sheets read visually
(~863 frames), 48/48 usable voiceovers transcribed locally, 0
music-only/silent/listen-gaps; 44 reels remain (48/92, not complete).
Author evidence with a caveat [W]: demo screens are synthetic/composited
(gibberish in-screen text, morphing signage), so principles are stated,
not product-proven; no dp/% from frames adopted as measured. GitHub/docs
[V/O]: no releases since 2026-12-27 (Compose 1.13.1 / material3 1.5.0 /
BOM 2026.12.00, Flutter 3.50.4/Dart 3.14.4, material_ui 1.14.0 stand);
one uncovered design-system repo pattern studied; one unverified item
retired from an opened official page. Guide only — no source links or
handles. [W]=watched frames, [L]=voiceover, [V]=official docs,
[O]=repo-observed, [S]=synthesis.

## 1. Impossible states unrepresentable [W+L]

Requirement: a control whose value has a real product limit (stock,
seats, quantity, validity). User thought: "the + still works, so more
must be allowed" — every reachable state reads as a promise; a later
correction feels like the app took something away. Decision: the
boundary lives inside the state holder, not in a screen per state.
Value clamps at the limit, the control stops and names the limit
("Maximum reached" / "Only 3 left"), validity is one Boolean driving
the screen — state → decision → outcome as the unit. Tradeoff: more
state modelling up front vs screens that promise what the product
cannot fulfil.

- Compose [S]: clamp in the holder (`coerceIn(1, stock)`), derive
  `canIncrement` / `isValid`; stepper `IconButton(enabled = canIncrement)`
  with the limit reason as supporting text, never a silent dead button.
- Flutter [S]: clamp in the notifier/cubit, expose `canIncrement`;
  UI never holds a value the domain would reject.
- Test: tap past the limit — value stops, reason shows, total never
  disagrees with quantity; session expiry / network loss mid-flow
  recovers to a legal value, never an illegal one.
- Generalises the PIN/OTP max-length guard: any bounded value, any
  validity — model the rule once, derive every screen from it.

## 2. Match the control to the choice count [W+L]

Two (or few, short-labelled) choices stay visible: segmented control /
pills = see → choose. A closed dropdown = click → discover → choose:
discovery costs a tap before the decision can even start, and hides
whether the alternative is worth switching to. Reserve dropdown/sheet
for long sets, long labels, or rarely-changed values. Tradeoff: visible
choices spend horizontal space — spend it when the choice is frequent
and labels are short (Monthly|Yearly, List|Grid, Pickup|Delivery).
Compose `SingleChoiceSegmentedButtonRow` / Flutter `SegmentedButton`
(2–5 segments, selected never colour-only: check icon + filled state).

## 3. Wait-expectation contract, generalised [W+L]

Any processing state long enough that the user must decide whether to
wait, leave, or retry: name the work + expected duration + progress.
"Preparing your report — usually about 2 minutes" with a progress bar
beats a bare "Processing…" spinner: unknown duration reads as stuck,
and guessing produces abandonment or duplicate submissions. Applies to
exports, uploads, report generation, AI jobs — not only verification
waits. Expectation first, spinner second; give a typical value/range
and update it if it overruns — a wrong precise estimate damages trust
more than an honest range [S]. Named-loading timing rules still apply
(show after 300ms, min display 500ms).

## 4. Guided defaults + purpose-scoped tokens [W+L]

Flexible ≠ uncontrolled. A reusable component/token set applied under
time pressure: every equally-presented option looks equally correct, so
choice overload at the API surface becomes inconsistency on screens.
Decision: defaults encode the preferred value (size Medium, style
Primary); scope each token to the properties it may serve so wrong
picks are not offered ("less noise, fewer mistakes"). Compose/Flutter
[S]: parameters default to the system value, advanced params grouped
and rare, token types separated (colour/spacing/radius/alpha) so a
spacing token cannot land in a colour slot. Extends alias tokens
(2026-12-26) and layer tokens (2026-12-27) from naming to governance.

## 5. Annotate intent in the handoff [W+L]

A disabled button is observable; "disabled until X, then Y" is not.
Every non-obvious state (disabled, hidden, delayed, conditional)
carries its trigger, outcome, and accessibility behaviour next to the
component — in the spec, the decision record, or a code comment.
In-UI disabled-with-reason serves the user; intent annotation serves
the builder. Guessing produces a build that looks right in a
screenshot and behaves wrong. Tradeoff: annotation upkeep vs silent
behavioural drift.

## 6. Edge-case taxonomy sweep; AI clusters, human validates [W+L]

Per flow, before calling it done, sweep four named failure classes:
long/extreme input, session/auth expiry, duplicate/repeat submission,
network failure. Happy path is the demo; failure states are where
trust is lost. This sits above per-component loading/empty/error:
those are states, these are the ways real use breaks the flow.
Research side: AI may cluster evidence (notes → themes), a human
validates every claimed pattern against source notes — AI summaries
feel authoritative even when fabricated. Same rule as caption-only
learning: machine text is an index, never the evidence.

## 7. Never distort type to fit [W+L]; opacity is its own dimension [W+L]

Long label, narrow slot (tab, chip, price row): use a naturally
condensed face/weight or a shorter label — never scaleX/scaleY resting
text; squashed letterforms read as broken even when users cannot name
why. Compose: no `graphicsLayer` scale on `Text`; Flutter: no
non-uniform `Transform.scale` on text; use a font-stretch axis only if
the family truly has one [S]. (Entrance scale animations are motion,
not resting distortion.)
Opacity: never fork/detach a colour token to change alpha. Colour
stays aliased, alpha varies as a separate named value
(`color.copy(alpha = alphaTokens.scrim)`), so a palette change
propagates through every strength.

## 8. Nudge ≠ banner ≠ toast; control-token tier [O]

Requirement: a reminder/recommendation that is not the user's current
task. Thought: "I came to do X — is this in my way, can I make it go
away permanently in one tap?" Decision [O, design-system repo]:
in-flow card under the nav that pushes content down (never overlay),
exactly one optional action + one dismiss, at most one per screen,
dismissal persisted by id — a nudge that reappears next launch is a
banner ad. Anatomy observed: radius 12dp, padding 16×12dp, 24dp icon
in 40dp brand-tint circle, strong message + accent-fact row (12dp icon
+ caption in brand colour carries the single decision fact — date,
count, saving; subtitle stays quiet, never two accents), action is a
*tinted* pill, never filled-primary — the nudge never outranks the
screen CTA. Swipe threshold 0.3 of width, 300ms settle; if swipe does
not complete the action it springs back and a visible button owns it
(dragging alternative). Animate the slot 250–300ms ease-out (or
reserve it) so content below does not jump; reduced-motion = instant
with slot reserved [S]. Flaws in source, do not copy: 40dp dismiss
target (<48), wrong semantics role on the close icon, no grouped/
announced semantics — ship ≥48dp target, Role.Button, announce once
politely, action+dismiss as their own stops.
Token architecture [O]: global (raw) → alias/semantic (theme-swapped)
→ per-control tokens whose resolver functions take a control-info
parameter (state/variant) and are individually overridable — override
one function, never fork the component. Components read control
tokens only, never aliases directly. State values are
rest/pressed/focused(/disabled) bundles resolved in one place.
Compose recipe: `Row` clip 12dp, `surfaceContainerLow`, padding
16×12, message `bodyMedium` semibold, accent `labelSmall` primary,
`FilledTonalButton` action, 48dp `IconButton` dismiss. Flutter:
same geometry, `FilledButton.tonal`, `IconButton` with tooltip.
Persist dismissal (DataStore/SharedPreferences); slot animation
`AnimatedVisibility`/`AnimatedSize`.

## 9. Verified: iOS notification actions ≤4 [V] (U02 retired)

Official HIG Notifications (opened): the detail view contains **up to
four buttons**; watchOS long look up to four custom actions plus
system Dismiss; double-tap runs the first nondestructive action.
Design rule [S]: register ≤4, order by frequency, first = most-used
nondestructive, destructive last with distinct appearance, short
title-case labels with icons, no action that merely opens the app;
keep the first two sufficient alone (banner surfaces may show fewer —
the archived "banner ≤2" figure is not current-verified, do not
quote). This relaxes the previous "design ≤2". Also on the page:
badge = unread count only, never other numbers, never the sole
channel for essential info; hidden-preview placeholder text required
for sensitive content. Still unverified: Reduce Transparency exact
behaviour, VoiceOver trait enumeration, iOS tab/nav bar height.

## Contradictions noted (frames vs skill — skill wins)

Caption duplicated another reel's topic while frames/voice were
leading-lines; another caption inverted the watched premise (same fix,
opposite claim) — caption-only learning records the wrong lesson,
again. One reel labelled a 24×24 hit target [W]: below the ≥44pt/48dp
minimums — principle (size the hit area, not the icon) agrees, number
rejected. Synthetic demo screens: principles stated, not proven; most
of the account restates covered ground (undo, competition budget,
squint test, peak-end, consequence naming) — value is the boundary
mechanisms above, not new fundamentals.
