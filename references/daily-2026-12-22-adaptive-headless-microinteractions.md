# Daily learning 2026-12-22 — adaptive layouts, headless components, micro-interactions

Evidence: 3 NEW Instagram accounts deep-read (9 media-understanding; no 429, no
frame strips — CLI has no video surface), 3 GitHub repos actually opened
(composablehorizons/compose-unstyled, nank1ro/flutter-shadcn-ui,
skydoves/compose-animations; chrisbanes/tivi archived 2024 and flutter/gallery
deprecated — historical only, not cited as current practice), and official
pages opened on developer.android.com, m3.material.io, docs.flutter.dev.
[O]=observed in source, [V]=verified on opened official page,
[S]=synthesis/reconstruction (values are recipes, not observed).

## 1. Adaptive layout is a window rule, not a device rule [V]

- Width classes: Compact <600dp, Medium 600–<840dp, Expanded 840–<1200dp,
  Large 1200–<1600dp, Extra-large ≥1600dp. Height: Compact <480dp,
  Medium 480–<900dp, Expanded ≥900dp. Width usually matters more.
- Classes describe the app window (split-screen, fold/unfold, ChromeOS
  resize change them live) — never branch on `isTablet`/orientation/hardware.
- Compose: `currentWindowAdaptiveInfo().windowSizeClass`
  (`androidx.compose.material3.adaptive`); pass
  `supportLargeAndXLargeWidth = true` for large/XL. Derive policy booleans
  once near root, pass down as state.
- Flutter: `MediaQuery.sizeOf(context)` = whole window (rebuilds on resize,
  cheaper than `MediaQuery.of` when only size matters); `LayoutBuilder`
  constraints = local decisions. Same 600/840/1200 thresholds as shared
  tokens so both stacks behave identically. Nav bar <600, rail ≥600 [V].
- Height class is a chrome rule: compact height (<480dp, landscape phone)
  → drop/shrink top app bar + bottom bar first, content stays scrollable.
- Migration order: compact → Expanded first (most added content), then
  decide Medium. Test at exactly 600/840dp and across the boundary.

### Canonical layouts [V]
- **List-detail**: ≥840dp list+detail side-by-side, selection updates detail,
  placeholder detail when nothing selected. <840dp one pane, select replaces
  list, back redisplays list. Resize preserves state both ways (selection
  hoisted above the breakpoint; narrow-detail→expanded shows both with
  selection marked). Compose: `ListDetailPaneScaffold` +
  `rememberListDetailPaneScaffoldNavigator` (experimental adaptive API —
  pin version). Flutter: hoist `selectedId` above the branch,
  `PageStorageKey` on the list; never duplicate phone/tablet screens with
  separate state.
- **Supporting pane**: secondary meaningless alone (comments, playlist,
  palette). Expanded 70/30, Medium 50/50, Compact below content or
  bottom/side sheet behind a control. Compose `SupportingPaneScaffold`;
  Flutter `Row` flex 7:3 / 1:1, compact `showModalBottomSheet`.
- **Feed**: min-item-width grid, not column count. Page example
  `GridCells.Adaptive(minSize = 180.dp)` (example, not a mandated token);
  full-span headers (`maxLineSpan` / Flutter sliver header), featured via
  span, not bigger fixed sizes.

### Android 16 makes adaptive non-optional [V]
- Targeting API 36: orientation/resizability/aspect locks ignored at
  smallest-width ≥600dp; predictive back system animations on by default,
  `onBackPressed` not called, `KEYCODE_BACK` not dispatched. Opt-outs
  (`PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY`,
  `enableOnBackInvokedCallback=false`) are temporary debt with an expiry.
- Predictive back is progress-driven: `PredictiveBackHandler`
  (activity ≥1.6.0 per page) exposes `progress` 0–1 + touch coords; drive
  scale/translation from progress, navigate on completion, on
  `CancellationException` restore UI to rest and rethrow; settle drawers
  with gesture velocity. Flutter: no opened-page equivalent — at minimum
  don't block the system gesture with custom back handling on Android.
- State survives resize/fold/rotate or the layout is wrong: selection,
  scroll, form input persist across breakpoint crossings in both stacks.

## 2. M3 Expressive motion + shape [V, gaps flagged]

- Motion physics (May 2025) replaces easing+duration as the primary system;
  legacy tokens remain fallback/for transitions. Two schemes: **expressive**
  (default, hero/key interactions, overshoots) vs **standard** (functional,
  minimal bounce). One scheme per product; per-element override only for
  emphasis (Compose CompositionLocal / custom `MotionScheme`).
- Token model: spatial (position/rotation/size/corner — may overshoot) vs
  effects (color/opacity — never overshoot) × fast (small: switch/button) /
  default (partial-screen: sheet, expanded rail — most motion) / slow
  (full-screen). Springs = stiffness + damping (1 = no bounce) + velocity;
  they handle gesture interruption/retargeting.
- Availability [V]: Compose available (built-in components + spring tokens;
  21 components use physics by default, driven by expressive fast
  spatial+effects); **Flutter officially Unavailable** for motion physics.
- Flutter approximation (web curve conversions, non-interruptible only —
  label as approximation in code): expressive fast spatial
  cubic-bezier(.42,1.67,.21,.90) 350ms; default spatial (.38,1.21,.22,1)
  500ms; slow spatial (.39,1.29,.35,.98) 650ms; fast effects
  (.31,.94,.34,1) 150ms; default effects (.34,.80,.34,1) 200ms; slow
  effects (.34,.88,.34,1) 300ms. Gesture-driven motion needs springs
  (`SpringSimulation`), curves cannot retarget.
- Shape: ten-step radius scale 0/4/8/12/16/20/28/32/48/full dp. Optical
  roundness: inner = outer − padding. Large/full corners banned on
  information-dense cards; library shapes only on mostly-visual low-text
  containers, sparingly. Shape morph rides expressive scheme by default.
- **Unverified — do not quote:** spring damping/stiffness token values
  (not on opened m3 pages; third-party values conflict), shape-library
  count. Verify from Compose source/release notes before use.

## 3. Headless components + detent sheets (GitHub [O])

- Decision rule [S]: brand look ≠ Material, or you override >3 visual
  params, or need a detent M3 lacks → Foundation/headless primitives
  (compose-unstyled pattern), own visuals in modifiers. Keep M3 for
  standard surfaces. Don't fight M3 internals.
- Slot anatomy: `Container(state) { Panel { Handle(); Content() } }` +
  `overlay = { Scrim() }` slot. Scrim alpha is a token (default [S] black
  32–40% light / 50–60% dark, fade 200–300ms), not baked in. Controlled
  state everywhere (`visible`, `expanded/onExpandedChange`).
- Detents are fractions, not fixed dp: peek = 0.6×container [O], clamped
  0..min(container, content), O(1) math (runs in measurement),
  `invalidateDetents()` when a measured input (e.g. 96dp header) changes.
  Three verbs: `targetDetent` fire-and-forget (taps), `animateTo()`
  suspend (navigate after close), `jumpTo()` instant (restore/deep-link/
  reduced-motion). Never fake sequencing with `delay()`. Flutter:
  `DraggableScrollableSheet` snapSizes [0.6, 1.0], snap:true [S].
- Drag handle is an accessibility control: semantic expand/collapse/dismiss
  actions (no drag required) + ≥48dp target; visual [S] 32×4dp, radius
  2dp, onSurfaceVariant 40%, 8dp top padding. Same in Flutter.
- Dialog contract: controlled `visible`, modal focus trap, Back/Escape/
  outside dismiss each individually disable-able (destructive/forced
  flows), `paneTitle`/Semantics label, enter/exit on panel only
  (fade+scale .95→1, 200ms [S]), scrim separate. Flutter:
  `showDialog(barrierDismissible:, useSafeArea:)` + explicit Semantics.
- Version flags [O]: compose-unstyled 2.0 breaking (per-component
  artifacts, no visual params — caller supplies
  `Modifier.clip(shape).background(color).border(1.dp, border, shape)`);
  its BottomSheet deprecated → Drawer `InPlace`, removed in 3.0. 1.x
  citations are stale.
- Runtime vs typed tokens: compile-time design system → strongly-typed
  token classes; server/design-tool theme → named property/token map with
  partial dark overrides inheriting unset tokens; missing token throws in
  debug, falls back in prod [S].

## 4. Semantic roles + contrast traps (flutter-shadcn-ui [O], ratios recomputed)

- Role set beyond M3: `card/cardForeground, popover/popoverForeground,
  muted/mutedForeground, accent/accentForeground, border, input, ring,
  selection`. `ring` = focus ring ≠ primary; `input` = field border ≠
  generic border; `selection` = text-selection highlight. M3 mapping [S]:
  card≈surfaceContainerLow, popover≈surfaceContainer,
  muted≈surfaceContainerHighest, ring≈primary, border≈outlineVariant,
  input≈outline.
- Slate light: bg #FFFFFF, fg #020817, primary #0F172A/primaryFg #F8FAFC,
  muted #F1F5F9, mutedFg #64748B, destructive #EF4444, border/input
  #E2E8F0. Dark: bg #020817, primary #F8FAFC/primaryFg #0F172A (inverted
  near-white primary, 17.06:1), muted/border #1E293B, mutedFg #94A3B8.
- **Muted-on-muted trap (verified with scripts/contrast.py):**
  #64748B on #F1F5F9 = 4.34:1 FAILS AA body text (passes on white,
  4.76:1). Rule: contrast-check the pair actually stacked, never on white
  alone; secondary text on tinted bg goes one step darker
  (#475569 on #F1F5F9 = 6.92:1 PASS) or bg one step lighter.
- Destructive #EF4444 on white = 3.76:1 — large/icon only, not error body
  text; use darker red (#DC2626 ≈4.83:1, our danger token).
- Hairline borders #E2E8F0 on white = 1.23:1 — decoration/grouping only,
  never the sole affordance; interactive boundaries (input, outline
  button, checkbox) need ≥3:1 vs adjacent (WCAG non-text). That is why
  separate `input`/`ring` tokens exist.
- Inverted dark primary [S]: near-white fill + near-black label for max
  contrast; reserve saturated color for accents/links — verify brand
  doesn't require a colored CTA first.
- Per-variant component themes with field-wise merge (primary/secondary/
  destructive/outline/ghost/link buttons; screen overrides merge, never
  replace whole theme). Compose: one `AppButton(variant)` wrapper over
  token-driven `buttonColors()`; never raw M3 Button with ad-hoc colors.
  One radius system (shadcn default 6dp vs M3 medium 12dp — pick, don't mix).
- Coverage honesty: check the library's component checklist before
  recommending (flutter-shadcn-ui: Carousel/Drawer/Skeleton/DataTable
  unchecked at read time).

## 5. Motion tuning loop + directional content (skydoves [O])

- Animation numbers cannot be read, only felt on device. Every animated
  composable/widget declares named tunables at top with feel comments
  (`val slideMs = 650 // 120 snappy / 800 luxurious`); review by changing
  numbers on device at 60/120Hz, not by reading code. Add to rubric:
  "were durations/springs tuned on device?"
- Directional `AnimatedContent`: direction from `targetState >
  initialState`, mirrored slide+fade via `togetherWith`, always `label=`.
  Observed playground values: slide 650ms, fade 450ms (~0.7× slide),
  offset divisor 1=full-height (2 half, 4 subtle — use 4 for list/counter,
  1 only for hero numerals); add `SizeTransform` when width must animate.
  Flutter: `AnimatedSwitcher` transitionBuilder keyed on old/new child.
- Playground numbers are deliberately luxurious, not defaults — extract
  the method, not the values blindly.

## 6. Micro-interactions + nav species (Instagram [O]/[S])

Three new accounts (Compose-implementation, pure-Flutter micro-interactions,
live-token-tuning tool). No frame strips; sequences below are caption/
narrative-named phases, durations [S] reconstruction.

- **Nav indicator species — pick one, define its physics, never stack two:**
  liquid blob (Compose `animateFloatAsState` + `graphicsLayer` RenderEffect
  blur+color-filter gooey merge [O]); bubble (Flutter `Curves.easeOutBack`
  spring overshoot [O]); expanding pill (selected icon expands revealing
  label, inactive icon-only [O]); neon underline (glow line slides, icon
  lights [O]). [S] 250–400ms; fixed bar height, expansion horizontal-only.
- Label width spent only on active tab = width is the selection indicator.
  Giant faded active-tab name behind the bar = background text at near-zero
  weight (≤8% opacity equivalent, blur-test invisible) reinforcing state.
- **Like grammar, four named phases:** tap → shrink (~0.85 [S]) →
  pop/fill (overshoot ~1.15 [S]) → particle burst (fade+rise) → settle.
  Total ≤600ms [S]; counter text static/quiet, motion owns the moment.
  Name phases in order before coding — unnamed motion becomes mush.
- **Theme toggle as scene preview:** control interior previews target theme
  (sky/sun/cloud ↔ navy/moon/stars [O]); page background + settings state
  colors swap in the same tap; layout geometry identical across themes
  (token swap rule holds). Plain gray switch wastes the preview chance.
- **Swipe-to-confirm** for irreversible actions only: thumb position =
  commit progress, ">>" direction cue in label [O],
  `detectHorizontalDragGestures` + launched snap-back on early release;
  threshold ~75–85% [S], haptic + fill ramp with progress. Gesture cost
  must match irreversibility; reversible actions keep tap+undo.
- **Live token tuning worked example [O]:** product card faults fixed one
  variable at a time against live preview — radius 28dp→12dp (28 reads
  toy-like, 12 reads product), title 14sp→22sp (14 under-weights vs
  price/CTA), loud red→calm teal accent (saturation below headline weight).
  Rule: card radius 12–16dp, card title ≥20sp when price/CTA present.
  Never batch-change radius+type+color blind (Compose @Preview / Flutter
  hot reload equally).
- Settling/build order mirrors hierarchy: title → cover/media →
  affordance → progress/state [O]. Use as entrance stagger order
  (30–60ms offsets [S]) and component-anatomy checklist order. Each
  component has exactly one settle axis (width, blob merge, shrink-pop).
- Stage discipline: one component, one saturated accent, everything else
  neutral; background weight ~0, motion = message. Liquid/gooey effects
  on indicator only — blur destroys text legibility.
- **Inspect traceability [S]:** every visual element traceable to exactly
  one token/source line (tap shape ↔ highlight its draw call [O]); if you
  can't land on its definition, fix naming/tokens, not the screen.
- **Unverified claim — do not quote:** a post's Compose Style API
  benchmarks (~77% fewer allocations / ~59% faster) and availability
  (foundation 1.12.0-alpha03+ per post). Direction (stateful styling
  separated from layout modifiers, last-write-wins, built-in animate) is
  worth watching; verify in official docs before adopting.

## 7. Flutter explicit-animation hygiene [V]

- `AnimationController` needs `vsync` (`SingleTickerProviderStateMixin`),
  create in `initState`, `dispose()` in `dispose()` before
  `super.dispose()`. Never `addListener`+`setState` on a large subtree —
  `AnimatedBuilder` with cached `child`, or `*Transition` widgets.
  `addStatusListener` for chaining; `repeat(reverse: true)` loops;
  `stop()` does not notify status listeners. One controller per
  choreography (extends the one-controller + Interval stagger rule).

## Anti-patterns added today
- `isTablet`/orientation branching; portrait-lock surviving to API 36;
  duplicated phone/tablet screens with split state.
- Muted text checked on white but shipped on tinted/muted bg (4.34:1);
  hairline border as the only input/button affordance; #EF4444 error body text.
- Fixed-dp sheet detents; `delay()`-faked sheet sequencing; drag handle
  with no semantic action; fighting M3 internals for a non-Material look.
- Two nav-indicator motions stacked; icon+label on every tab crowding the
  bar; like button fill-only with no anticipation/settle; swipe-to-confirm
  for reversible actions; gooey blur on text-bearing elements.
- Quoting creator benchmark claims or unverified spring token values as
  official fact; citing archived/deprecated repos as current practice.

## Code recipes (small, idiomatic — write your own, patterns cited above)

```kotlin
// Adaptive policy once near root; pass booleans down, never isTablet.
val info = currentWindowAdaptiveInfo(supportLargeAndXLargeWidth = true)
val twoPane = info.windowSizeClass.isWidthAtLeastBreakpoint(840) // Expanded
// List-detail: hoist selectedId above the breakpoint branch so resize
// restores both panes with selection marked; placeholder when null.
```

```kotlin
// Predictive back: progress drives UI, cancel restores and rethrows.
PredictiveBackHandler { progress ->
    try { progress.collect { scale = 1f - 0.1f * it.progress } }
    catch (e: CancellationException) { scale = 1f; throw e }
    onBack() // completion only
}
```

```dart
// Flutter: same thresholds, local vs window measurement.
LayoutBuilder(builder: (context, c) => c.maxWidth >= 840
    ? Row(children: [Expanded(flex: 7, child: main),
                     Expanded(flex: 3, child: supporting)])
    : main); // compact: supporting -> showModalBottomSheet
// MediaQuery.sizeOf(context) only for whole-window decisions (nav rail).
```

```dart
// M3 Expressive approximation in Flutter (physics unavailable [V]):
// expressive default spatial ≈ Curve(0.38, 1.21, 0.22, 1.00), 500ms,
// non-interruptible only; gesture motion -> SpringSimulation.
```

## Watched-evidence correction (2026-12-23)
All 83 reels of the three accounts watched. Liquid gooey merge, bubble
easing curve, neon species, swipe fill-ramp: NOT in frames (caption
language). Like = fill+burst→overshoot→settle, counter increments at
burst, no shrink. Pill labels clip mid-transition (fade after width).
Token values 28→12dp/22sp/red→teal confirmed in frames. See
designer-mindset-requirements-user-thought.md §2.10/§3.
