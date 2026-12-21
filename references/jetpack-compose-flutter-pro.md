# Jetpack Compose + Flutter — pro designer implementation

First deep pass 2026-12-21 for an Android developer working in Jetpack Compose
and Flutter. Sources: official Material 3 / Android developer guidance,
official samples and design-system repositories (android/compose-samples,
android/nowinandroid, flutter/samples, material-components, primer/primitives,
Forui/Una/shad patterns). **[V]** verified official, **[O]** observed in repo,
**[S]** synthesis/reconstruction — never quote [S] durations as observed fact.
Version-sensitive APIs are flagged; pin guidance to the project's Compose
BOM / material3 / Flutter SDK before asserting stability.

## 0. Pro-designer operating rules (10-year standard)

1. **Tokens before values.** A raw hex, `16.dp`, `fontSize =`, or magic
   duration in feature code is a bug, not a shortcut. Add the token first.
2. **Think in states, not screens.** Every component ships default / pressed /
   focused / disabled / loading / empty / error / overflow, light + dark,
   fontScale 2.0, RTL, narrow width. Happy-state-only is unfinished.
3. **Background carries mood, text carries the answer.** Background 55–70%
   of pixels, ~10% of attention; text 5–10% of pixels, ~45% of attention
   (visual-weight budget, see light-dark reference). Emotion in
   background/imagery, clarity in text — never reverse.
4. **Fixed geometry, swapping content.** State changes never move fixed
   elements; reserve slots (fixed hero height, tabular number slots,
   placeholder aspect ratios) so nothing reflows while settling.
5. **Physics for settling, durations for choreography.** Interruptible motion
   uses springs and preserves release velocity; fixed-duration tween is for
   deterministic enter/exit. Restarting a tween at zero velocity on release
   is the #1 amateur-motion tell.
6. **One primary action per view**, filled, verb+object, sentence case;
   secondaries quiet. Design the exit ("Not now", two-tap cancel).
7. **Answer on the control.** What the backend knows (stock, price+date,
   balance, arrival) belongs on the decision control, never in grey fine
   print under it (answer-burial audit).

## 1. Token architecture (both stacks)

Three tiers converge everywhere [O]: **primitive** (raw palette
`md.ref.palette.primary40`, Primer `base-color-green-5`) → **semantic**
(`md.sys.color.primary`, `fgColor-default`) → **component**
(`md.comp.button.filled.container.color`, `button-primary-bgColor-hover`).
Dark/dynamic/brand swap only the semantic layer; components follow.
Feature code imports semantic/component tokens only, never primitives.

- Semantic colors are **pairs**: every container role has an `on*` content
  role with accessible contrast [V]. Review flag: `primary` background
  without `onPrimary` content; hardcoded black/white text on `surface`;
  `outline` (meaningful boundary) used where `outlineVariant` (decorative
  divider) belongs.
- Spacing, radius, elevation, motion are tokens too. M3 motion is tokenized
  (duration short/medium/long/extra-long 1–4, standard/emphasized curves)
  [O]; components use system motion roles, no component-local magic numbers.
- Governance [O]: token file is the single hand-edited source; lint gate
  bans raw Material components where a design-system wrapper exists
  (Now in Android `DesignSystemDetector`), bans hardcoded color/dp/sp.

### Compose tokens [V]
`MaterialTheme(colorScheme, typography, shapes)`; read via
`MaterialTheme.colorScheme.* / typography.* / shapes.*`. No built-in spacing
API — define your own:

```kotlin
object Spacing { val xs=4.dp; val sm=8.dp; val md=16.dp; val lg=24.dp; val xl=32.dp; val xxl=48.dp }
object Motion {
  val enter = tween<Float>(250, easing = FastOutSlowInEasing)
  val settle = spring<Float>(dampingRatio = 0.85f, stiffness = Spring.StiffnessMedium)
}
```
8pt grid for layout (8/16/24/32/40/48); 4dp half-step only inside
components. M3 spacing tokens run 0,2,4,6,8,10,12,14,16,20,24,32,36,40,48,
56,64,72dp [V]; prefer padding+gaps (`Arrangement.spacedBy`) over margins —
Compose has no margin; avoid margins on children.

Extra semantic tokens M3 doesn't model (success/warning/spacing/shadow):
`CompositionLocal` + accessor object (Jetsnack pattern [O]: palette class →
`compositionLocalOf` → `Provide…Colors` → `JetsnackTheme` accessor; still
reuses Material type/shape). Pick ONE strategy per project: extend M3, or
replace color keeping structure. Half-replacing (some components read
`colorScheme`, others custom palette) = drift.

### Flutter tokens [O]
Map what Material models onto `ColorScheme`/`TextTheme`/component themes so
native widgets style without per-instance overrides; rest in
`ThemeExtension<T>` (spacing, status colors, shadow, icon size), accessed
via `context.spacing`, `context.semanticColors`. Theme object must be
immutable, `copyWith` re-derives dependent component styles (not stale
copies), `lerp` implemented (animated theme switch), value equality
(no rebuild loops / restarted theme transitions). Missing `lerp`/equality
= theme switch snaps.

## 2. Color, light/dark, dynamic color

### Compose [V]
Roles: `primary/onPrimary(+Container)`, `secondary`, `tertiary`
(contrasting accent), `error`, `surface/onSurface`,
`surfaceVariant/onSurfaceVariant`, `outline/outlineVariant`,
`background/onBackground`, `inverseSurface/inverseOnSurface/inversePrimary`,
`scrim`, `surfaceTint`; newer surface-container family
`surfaceContainerLowest/Low/Container/High/Highest`, `surfaceDim/Bright`
(M3 1.3+): elevation +1→Low, +2→Container, +3→High, +4/+5→Highest.
Always pair as intended — mismatched pairs break contrast under dynamic
color. Generate full light+dark with Material Theme Builder; partial
`lightColorScheme()` overrides silently fill baseline palette.

Dynamic color (Android 12+, API 31): wallpaper-derived scheme.
```kotlin
val dynamicColor = Build.VERSION.SDK_INT >= Build.VERSION_CODES.S
val colors = when {
  dynamicColor && darkTheme -> dynamicDarkColorScheme(LocalContext.current)
  dynamicColor && !darkTheme -> dynamicLightColorScheme(LocalContext.current)
  darkTheme -> DarkColorScheme
  else -> LightColorScheme
} // darkTheme = isSystemInDarkTheme()
```
Policy decision, explicit per product: dynamic-first (personal, system-
native feel; Now in Android precedence Dynamic > Brand > Default [O]) vs
brand-fixed (commerce/fintech identity, screenshots, marketing parity).
Never half: if brand colors carry meaning (status, tiers, charts), keep
those semantic tokens fixed and let only surface/primary go dynamic, and
re-verify every pair — dynamic schemes are designed for contrast [V] but
your custom overlays are not.

### Flutter
`ColorScheme.fromSeed(seedColor, brightness)` derives a full M3 scheme;
`dynamic_color` package mirrors wallpaper scheme on Android 12+ with seed
fallback. Same policy choice as Compose. Theme = token swap, never
re-layout: identical skeleton/geometry/copy/nav light↔dark; accent
lightened/desaturated ~10–15% in dark; shadow → border + surface step;
gradient behind text ≤8–10% lightness travel, contrast tested on both
stops; decision text always ink, never muted. If dark mode moves
anything, it's a bug.

### Background/text weight in code
- Background layer: `surface`/`background` role or one tint zone; gradient
  only behind hero, never behind dense text. Blur test: screenshot blurred
  must show only hero + CTA + nav.
- Text hierarchy by role, not size hacks: one display/headline answer,
  title for sections, body for reading, label for components. Muted
  (`onSurfaceVariant`) for secondary only; the answer is `onSurface`.
- Cards ~15% attention: `surfaceContainerLow` (elevated) /
  `surfaceContainerHighest` (filled) / `surface`+`outlineVariant`
  (outlined) [V]; don't nest cards; spacing+headline often beats a card.

## 3. Typography [V]

15 baseline styles (Display/Headline/Title/Body/Label × L/M/S), Roboto
default: display 57/64, 45/52, 36/44; headline 32/40, 28/36, 24/32;
title 22/28, 16/24, 14/20 (Medium); body 16/24, 14/20, 12/16;
label 14/20, 12/16, 11/16 (Medium). Buttons use `labelLarge`.
Brand face for display/headline, plain for body/label. Don't change type
size when customizing (component reflow); adjust line-height/letter-spacing.
Contrast 4.5:1 small text, 3:1 large. `sp` for text/lineHeight, never
padding; survive 200% scaling (Android 14+ nonlinear).
Flutter: map same roles onto `TextTheme` (`displayLarge…labelSmall` names
match); tabular figures for numbers (`FontFeature.tabularFigures()` /
Compose `fontFeatureSettings = "tnum"`) in fixed slots so count-ups don't
jitter width.

## 4. Shapes [V]
Compose `Shapes(extraSmall, small, medium, large, extraLarge)`; official
example 4/8/12/16/24dp; M3 spec scale None 0, XS 4, S 8, M 12, L 16,
L-increased 20, XL 28, XL-increased 32, XXL 48, Full. ⚠️ extraLarge 24
(Compose example) vs 28 (spec) — installed material3 defaults are truth;
don't assert without version check. Nested radius: outer = inner + padding
(e.g. 24 = 8 + 16). No large/full corners on information-dense cards.
Flutter: `RoundedRectangleBorder` radii from same scale via component
themes (`cardTheme`, `filledButtonTheme` shape), not per-instance.

## 5. Modifier order & layout (Compose) [V]

Chain = nested wrappers, first = outermost; order is significant.
- `clickable{}.padding(16.dp)`: whole area incl. padding tappable.
  `padding().clickable{}`: padding dead. Clickable before padding that
  belongs to tap target; after padding that separates neighbours.
- `background().padding()` paints behind padding; `padding().background()`
  padding unpainted (= margin).
- `clip(shape)` before `background/clickable` (rounded paint + ripple);
  `shadow()` before `background()`; shadow after clip clips elevation.
- `size(48.dp).padding(12.dp)` = 48 box/24 content;
  `padding(12.dp).size(48.dp)` = 72 total.
- `minimumInteractiveComponentSize()` before `size()`.
- `clearAndSetSemantics` clears semantics after its position — order vs
  `clickable/toggleable` matters.
- Shared element: size-affecting modifiers must match on both ends.

Layout: `Scaffold` (topBar/bottomBar/fab/snackbarHost, consume
`PaddingValues`), edge-to-edge + `WindowInsets` (`statusBarsPadding`,
`navigationBarsPadding`, `imePadding` on form screens), window size
classes (compact <600dp NavigationBar 3–5 destinations; medium →
NavigationRail; expanded → drawer) [V/O]. `LazyColumn` stable keys +
`Modifier.animateItem()` for item move/appear; placeholder sizing so
loading→content doesn't jump; avoid `animateContentSize` where it
reflows neighbours — reserve the slot instead [S].

Flutter layout equivalents: constraints go down, sizes go up;
`Expanded/Flexible` for share-of-space, `LayoutBuilder` breakpoints
(<600 / 600–840 / >840 mirroring window classes), slivers for collapsing
headers, `SafeArea` + `MediaQuery.viewInsets` for keyboard,
`NavigationBar`↔`NavigationRail` adaptive switch (material_3_demo [O]).

## 6. Component anatomy & states [V unless noted]

State layers: hover 8%, focus 10%, press 10%, drag 16%, color = content
color. States designed for every interactive component: enabled, disabled,
hovered, focused, pressed, dragged, loading, error, empty.

- **Button**: filled > tonal/elevated/outlined > text emphasis; one filled
  per area; default 40dp height, full radius, icon 20dp, `labelLarge`,
  sentence-case verb+object. Compose `Button/FilledTonalButton/
  ElevatedButton/OutlinedButton/TextButton`; Flutter `FilledButton/
  FilledButton.tonal/ElevatedButton/OutlinedButton/TextButton` styled via
  `ButtonStyle`/`WidgetStateProperty`, never per-instance colors.
  Press feedback: scale 0.96–0.97, 80–120ms down, spring release [S];
  payoff morphs in place (Reserve→Reserved ✓), never navigate to confirm.
- **Card**: shape 12dp, L/R padding 16dp, gap between cards ≤8dp,
  start-aligned; whole card one target OR explicit actions, not both.
- **TextField**: filled vs outlined — one style per app. Slots label,
  placeholder (≠ label), leading/trailing icon, prefix/suffix,
  supportingText, isError (error text in supportingText, label stays,
  announced). Height ≥56dp, focus ring 2px + halo [S from skill forms
  contract]. ⚠️ Version-sensitive: newer material3 deprecates
  `value/onValueChange` for `TextFieldState`; verify pinned version.
  Flutter: `InputDecorationTheme` once, `TextFormField` validator +
  `errorText`, focus-to-first-error on submit, autocomplete hints.
- **NavigationBar**: 3–5 destinations, icon+label required (1–2 words),
  active = filled icon + bold label + pill indicator, inactive outlined;
  fixed positions, one always active; label visible at 2× text.
  (Container/indicator exact dp unverified from official text — don't
  quote.) Flutter `NavigationBar/NavigationDestination`, badge counts.
- **ModalBottomSheet**: scrim, drag handle, `surfaceContainerLow`, max
  width 640dp, top margin 72dp, handle padding 22dp, initial ≤50% height
  guideline; dismiss = scrim/swipe/close/action. ⚠️
  `rememberModalBottomSheetState(skipPartiallyExpanded)` deprecated in
  newer versions → `rememberBottomSheetState(...)`; predictive back.
  Flutter `showModalBottomSheet` / `DraggableScrollableSheet(snap: true,
  snapSizes: [0.55, 0.95])` [O]; sheet detents peek/half/full, map/content
  padding follows extent.
- **Switch**: track 52×32dp, outline 2dp, handle 16 unselected / 24
  selected / 28 pressed, icon 16, target 48. Binary standalone, immediate
  effect, always inline label. Parent row `toggleable` owns interaction;
  switch callback null then (no double target).
- **Chip**: assist/filter/input/suggestion; 8dp gaps, 48dp targets,
  leading icon 18dp, avatar 24dp; single-select role RadioButton.
  Selected never color-only (check icon + border + tint).
- **FAB**: one per screen, primary constructive action, 16dp margins;
  extended 56dp height, min width 80dp, shape 16dp, icon 24dp.
- **TopAppBar**: small titleLarge; medium/large collapse on scroll
  (`TopAppBarDefaults.*ScrollBehavior()` + `Modifier.nestedScroll`);
  don't shrink container; headline answers "where am I", actions ≤3.
- **List row**: leading 40–48, title bodyLarge/titleMedium, supporting
  bodyMedium muted, trailing value/action; row min 56dp (two-line 72dp)
  [S]; dividers `outlineVariant` inset to text start, or spacing only.

Component API design [O]: stateless + state hoisting (value + onChange,
parent owns; `rememberSaveable` for loseable input, ViewModel at screen
wrapper, stateless content composable previewable); slots over boolean
explosion (`title: @Composable () -> Unit`, optional slot `null` collapses
spacing, `RowScope/ColumnScope` receivers, content trailing lambda);
variant/size as enums, never boolean pairs; `modifier: Modifier = Modifier`
first optional param applied to outermost node, no default fighting caller.
Flutter: controlled widget (`value + onChanged`), `Widget? leading`,
`List<Widget> actions`, builder slots; `style` object over 15 nullable
visual params; precedence instance style > component theme > token.

## 7. Animation APIs — decision tree

### Compose [V]
| Need | API |
|---|---|
| Single value | `animateFloatAsState` / `animateDpAsState` / `animateColorAsState` (~70%) |
| Appear/disappear | `AnimatedVisibility(visible, enter, exit)` (+ `Modifier.animateEnterExit()`) |
| Swap content | `AnimatedContent(targetState, transitionSpec)` `enter togetherWith exit`, `SizeTransform`; `Crossfade` simple |
| Coordinated multi-value | `updateTransition` + child `animate*` with per-direction specs; `createChildTransition` |
| Interrupt/chain/velocity/decay | `Animatable` + `animateTo/animateDecay/snapTo/stop` |
| Infinite/ambient | `rememberInfiniteTransition` (hero/voice/success only) |
| Size change | `animateContentSize` (only when reflow is intended) |
| Shared element | `SharedTransitionLayout` + `Modifier.sharedElement(rememberSharedContentState(key), scope)` same content; `sharedBounds` different content/container; `boundsTransform`, `resizeMode` |
| Drag/snap | `Modifier.draggable`, `Modifier.anchoredDraggable` + `AnchoredDraggableDefaults.flingBehavior` (replaces deprecated `swipeable`) |

Always pass `label` to animate*AsState (Layout Inspector/Animation
Preview). Shared element added animation 1.7.0 experimental
(`ExperimentalSharedTransitionApi`); ⚠️ current stable status unverified —
check pinned Compose version before asserting.

Specs [V]: `spring(dampingRatio, stiffness, visibilityThreshold)` physics,
no duration, velocity-continuous. Constants: damping HighBouncy 0.2 /
MediumBouncy 0.5 / LowBouncy 0.75 / NoBouncy 1.0 (default); stiffness
VeryLow 50 / Low 200 / MediumLow 400 / Medium 1500 (default) / High 10000.
`tween(durationMillis, delayMillis, easing)` easings FastOutSlowIn /
LinearOutSlowIn / Linear; also `keyframes, repeatable, snap`.

Opinionated defaults [S, community-observed]:
- Modal/drawer/tab snap: `spring(StiffnessMediumLow, DampingRatioNoBouncy)`
- Button/toggle tactile: `spring(StiffnessMedium, dampingRatio = 0.85f)`
- Bouncy reveal (toast/FAB/success): `spring(StiffnessLow, MediumBouncy)`
- Drag follow 1:1: `spring(StiffnessHigh, dampingRatio = 1f)`
- **Spatial may overshoot (damping ~0.8, stiffness ~380), non-spatial
  (alpha/color) must not (damping 1.0, stiffness ~1600)** [O Jetsnack
  shared-element split] — overshooting alpha/color clamps and looks broken.

`graphicsLayer {}` [V]: alpha/scale/translation/rotation/shadowElevation
(px!)/shape+clip/transformOrigin/cameraDistance. Prefer lambda overload
backed by State: read inside block = draw-phase only, skips composition+
layout. `Modifier.alpha()/scale()` reading state in composition recomposes.
Transforms don't affect layout/touch bounds; alpha-animated content stays
in composition (use AnimatedVisibility to remove).

### Flutter equivalents
Implicit first: `AnimatedContainer` (re-skin), `AnimatedSwitcher` keyed
morphs (payoff CTA), `AnimatedOpacity/Positioned/Padding`,
`TweenAnimationBuilder` (count-up, ring). Explicit: one
`AnimationController` + `Interval` stagger, `CurvedAnimation`,
`Hero` shared element, `PageRouteBuilder` transitions, `AnimatedList`.
Physics: `SpringSimulation(SpringDescription(mass, stiffness, damping),
from, to, velocity)` via `controller.animateWith`; critically-damped
sheet springs from duration stiffness `4π²/duration²` [O]. Dispose
controllers; `RepaintBoundary` around `CustomPainter` heroes/maps.

### Settling & entrance choreography [S, ported from Flutter settling study]
Layer order: background instant → header 150ms → hero rise 8px/250ms
ease-out → metrics stagger 40ms → list rows stagger 30–40ms (cap ~8 rows,
rest instant) → nav/CTA present frame 1 (never animate in primary action
late). Theme switch cross-fades tokens 200–300ms, geometry frozen.
Selection re-skins hero (color/face/score interpolate 250ms), not just a
checkmark. Count-up 300–500ms tabular fixed slots. Celebration particles
only at commit, once. Exit faster than enter (~200ms), critically damped
even if enter overshoots. Reduced motion: collapse durations to ~1ms /
instant state swap, keep state change legible (Compose: check animator
duration scale / `LocalAccessibilityManager` where available [S];
Flutter `MediaQuery.disableAnimations`).

Drag→settle sequence [O]:
```
onDrag:    snapTo(current + delta)                    // 1:1 tracking
onDragEnd: fast -> animateDecay(velocity, splineBasedDecay(density))
           else -> animateTo(nearestAnchor, spring()) // velocity preserved
```
`AnchoredDraggableState.currentValue/settledValue/targetValue/progress`
drive UI off drag; thresholds on `flingBehavior`
(`positionalThreshold = { it * 0.5f }`).

## 8. Accessibility semantics

### Compose [V]
- Touch target ≥48×48dp. Material components reserve it only when
  actionable (callback non-null); null callback = parent owns interaction.
  Small clickable auto-expands → overlap risk; fix
  `sizeIn(minWidth=48.dp, minHeight=48.dp)` or
  `minimumInteractiveComponentSize()` before `size()`.
- `contentDescription`: meaningful Icon/Image, localized; `null` =
  decorative (icon inside labelled button). Buttons/text already semantic.
- Merge: `clickable/toggleable` merge children; explicit
  `semantics(mergeDescendants=true)` for avatar+name+date group; nested
  clickable stays separate node (correct).
- Clear: `clearAndSetSemantics{}` removes for ALL consumers (a11y,
  autofill, tests) — sparingly; with content, re-supply role/
  stateDescription/toggleableState. Hide only:
  `semantics { hideFromAccessibility() }`.
- `clickable(onClickLabel = "Open this article")`, `semantics { heading() }`,
  `Role.RadioButton/Checkbox/Switch/Tab`, `stateDescription`,
  `liveRegion = LiveRegionMode.Polite` for ETA/score updates (throttled).
- Focus order = visual order; focus never obscured by sticky UI;
  every drag has single-pointer alternative.

### Flutter
`Semantics(label, button, selected, inMutuallyExclusiveGroup, liveRegion)`,
`MergeSemantics`/`ExcludeSemantics`, `Icon(semanticLabel:)`,
decorative `ExcludeSemantics`, custom actions via `Semantics(customSemanticsActions:)`,
focus traversal order, `textScaler` clamp only with design sign-off
(never silently cap below 2.0), all critical info also in text
(never map/color-only).

## 9. Performance & correctness hygiene [O]
Compose: stable keys in lazy lists; `ImmutableList`/`@Stable` only after
Layout Inspector confirms (premature = missed recomposition);
`derivedStateOf` for fast-changing derived values;
`collectAsStateWithLifecycle()` over `collectAsState()`; read animated
state in `graphicsLayer`/draw lambda, defer reads to lowest phase;
`remember` expensive objects, keys for identity. Previews: leaf/mid
composables not screens, theme-wrapped (`@PreviewWrapper`), `@Preview
(widthDp=360)`, `@PreviewParameter` for loading/content/empty/error,
custom multipreview (light/dark, fontScale, RTL, device), deterministic
sample data, `LocalInspectionMode` image placeholders.
Flutter: `const` constructors, rebuild isolation (`RepaintBoundary`,
`ValueListenableBuilder`/selectors), example/showcase app + golden tests
as preview equivalent, light+dark+large-text+RTL matrix.

Catalog discipline [O]: design-system module (`core:designsystem`:
`NiaButton/NiaTheme/NiaIcons`) + catalog app; Flutter showcase gallery.
Every component ships example page with all variants/states.

## 10. Code recipes

### Compose: themed screen skeleton
```kotlin
@Composable fun AppTheme(dark: Boolean = isSystemInDarkTheme(), content: @Composable () -> Unit) {
  val ctx = LocalContext.current
  val colors = when {
    Build.VERSION.SDK_INT >= Build.VERSION_CODES.S && dark -> dynamicDarkColorScheme(ctx)
    Build.VERSION.SDK_INT >= Build.VERSION_CODES.S -> dynamicLightColorScheme(ctx)
    dark -> DarkColors; else -> LightColors
  }
  MaterialTheme(colorScheme = colors, typography = AppType, shapes = AppShapes, content = content)
}

@Composable fun HomeScreen(state: HomeState, onAction: (HomeAction) -> Unit) {
  Scaffold(
    topBar = { TopAppBar(title = { Text("Today") }) },
    bottomBar = { AppNavBar(state.tab, onAction) },
  ) { pad ->
    LazyColumn(Modifier.padding(pad).padding(horizontal = Spacing.md),
        verticalArrangement = Arrangement.spacedBy(Spacing.sm)) {
      item { HeroCard(state.score) }                       // fixed height slot
      items(state.rows, key = { it.id }) { row ->
        MetricRow(row, Modifier.animateItem())             // settle, don't jump
      }
    }
  }
}
```

### Compose: press scale + payoff morph
```kotlin
val pressed = remember { MutableInteractionSource() }
val isPressed by pressed.collectIsPressedAsState()
val scale by animateFloatAsState(if (isPressed) 0.96f else 1f,
    spring(dampingRatio = 0.85f, stiffness = Spring.StiffnessMedium), label = "press")
Button(onClick = onConfirm, interactionSource = pressed,
    modifier = Modifier.fillMaxWidth().heightIn(min = 52.dp)
        .graphicsLayer { scaleX = scale; scaleY = scale }) {
  AnimatedContent(done, label = "payoff") { d ->
    Text(if (d) "Reserved ✓" else "Reserve")
  }
}
```

### Compose: entrance stagger
```kotlin
@Composable fun RiseIn(index: Int, content: @Composable () -> Unit) {
  var shown by remember { mutableStateOf(false) }
  LaunchedEffect(Unit) { delay(index * 40L); shown = true }
  val alpha by animateFloatAsState(if (shown) 1f else 0f, tween(250), label = "a")
  val dy by animateFloatAsState(if (shown) 0f else 8f, tween(250, easing = FastOutSlowInEasing), label = "y")
  Box(Modifier.graphicsLayer { this.alpha = alpha; translationY = dy.dp.toPx() }) { content() }
}
```

### Flutter: same payoff + theme tokens
```dart
class AppTokens extends ThemeExtension<AppTokens> {
  final Color success; final double gapMd; // + copyWith + lerp (required)
  const AppTokens({required this.success, this.gapMd = 16});
  @override AppTokens copyWith({Color? success, double? gapMd}) =>
      AppTokens(success: success ?? this.success, gapMd: gapMd ?? this.gapMd);
  @override AppTokens lerp(AppTokens? o, double t) => o == null ? this :
      AppTokens(success: Color.lerp(success, o.success, t)!, gapMd: lerpDouble(gapMd, o.gapMd, t)!);
}
extension TokensX on BuildContext {
  AppTokens get tokens => Theme.of(this).extension<AppTokens>()!;
}
// Payoff morph in place:
AnimatedSwitcher(duration: const Duration(milliseconds: 250),
  child: Text(done ? 'Reserved ✓' : 'Reserve', key: ValueKey(done)));
```

## 11. Anti-patterns (ban list)
Hardcoded hex/dp/sp/duration in features · boolean-explosion component APIs ·
stateful reusable component hiding selection/query · missing/fighting
`Modifier` · ViewModel/repository in composable signature · unwrapped-theme
or happy-state-only previews · tween settling ignoring velocity · spring
with duration expectation · bouncy alpha/color · deprecated `swipeable` ·
premature `@Stable`, unstable `List`, missing lazy keys,
`collectAsState()` · half-custom theme mixing palettes · Flutter theme
without `lerp`/equality · per-instance visual overrides instead of
component theme · placeholder ≠ label · color-only state · identical
options + footnote hiding state · dark mode that re-layouts · animating
layout properties when `graphicsLayer`/transform suffices · sample rot:
pin versions, date numeric claims, prefer nowinandroid/Material Catalog
over stale samples [O].

## 12. Review checklist (Compose + Flutter)
- [ ] Tokens only: grep feature code for `Color(0x`, raw `.dp` outside
      token file, `fontSize =`, `Color.` literals in Dart features
- [ ] Role pairs correct; dynamic-color policy explicit; dark = token swap
- [ ] Modifier order: clickable/padding, clip/background, size/padding
- [ ] 48dp targets; semantics merge/clear correct; labels purpose-only;
      live regions throttled; focus order = visual order
- [ ] States: pressed/focused/disabled/loading/empty/error/overflow,
      fontScale 2.0, RTL, narrow, long text
- [ ] Motion: spring settling w/ velocity, spatial overshoot only,
      entrance stagger capped, CTA frame 1, reduced-motion path
- [ ] Fixed geometry: no reflow on state/loading/theme change
- [ ] State hoisted, slots/enums, preview/catalog covers matrix
- [ ] Versions pinned; deprecated APIs checked against BOM/SDK
- [ ] Contrast script + token lint pass; evals updated if new rule added

## Sources
Official: developer.android.com Material 3 in Compose, modifiers,
accessibility (api-defaults/merging-clearing/semantics), animation
(choose-api/value-based/customize/shared-elements), Spring API ref;
m3.material.io color roles, typography, shape, spacing, state layers,
buttons/cards/chips/switch/FAB/app-bars/navigation-bar/bottom-sheets.
Repos: android/compose-samples (Jetsnack), android/nowinandroid,
flutter/samples (material_3_demo), material-components/material-web,
primer/primitives, duobaseio/forui, serverpod/una.
Unverified flagged inline: role count, letter-spacing table, extraLarge
24 vs 28, NavigationBar/chip/FAB/TopAppBar exact dp, shared-element
stable status, TextField/sheet deprecation by version.
