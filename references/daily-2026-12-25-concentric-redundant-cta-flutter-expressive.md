# Daily 2026-12-25 — concentric radius, redundant-CTA removal, Flutter Expressive verified

Evidence: [W] watched frames, [L] voiceover, [V] opened official page,
[O] observed repo/package docs, [S] synthesis. Guide only — no links/handles
in lessons. Instagram evidence is curation-account examples (reposts prove
what travels, not author reasoning).

## Coverage (watch+listen backlog)
- Redesign-studio account: video download retry 0/3 (login-wall, empty
  media response, not bypassed); reels watched stays 0/200. Carousel
  covers were frame-verified 100/100 in a separate pass today.
- Curation account: 48 new reels downloaded sequentially (no 429/wall),
  864 frames read (48×18), 16 usable voiceovers + 1 partial, 25
  music-only, 3 silent, 3 listen-gaps. Cumulative 159/275 watched,
  116 remain.

## 1. Concentric radius — equal nested radius is the error [W]
Requirement: nested rounded corners look settled. Thought: "why does the
inner card look like it fights the outer?" Decision: outer radius =
inner radius + padding between them (frames show 24+32=56). Equal
radius on both layers is the amateur tell. Tradeoff: outer radius grows
fast with padding — cap by reducing inner radius or padding, never by
breaking concentricity [S]. Same rule as nested-radius token, now
frame-proven with the failure named.

## 2. Whole-card link kills the redundant inner CTA [W]
Card already tappable → remove the inner button; affordance becomes
pressed state + accessibility label; keep price + rating as trust
anchors. Tradeoff: first-time discoverability drops, so pressed/hover
feedback is mandatory, not optional [S]. One action, one affordance —
a second button for the same verb is competition budget wasted.

## 3. Selection staging: peek-strip, ghost neighbours, offstage [W]
- Peek-strip selection: one expanded card owns all text; collapsed
  siblings remain as narrow identity/colour edge strips. Desktop-first;
  on mobile strips compete with thumb targets [S].
- Ghost-neighbour numeric picker: focal value full strength, adjacent
  values faded under gradient dissolve masks. Drag-only excludes
  motor-impaired users — always pair tap/type alternative [S]
  (same accessible-alternative rule as scroll fields, §8).
- Offstage staging: park incoming elements outside frame / 0% /
  peek-strip, then animate in; focus ratio centre 100% vs neighbours
  25% [W]. Settling order gains a staging rule: nothing pops in from
  nowhere; it was somewhere first.

## 4. Variant = whole-field colour swap; one accent, three jobs [W]
Flavour/product/project change recolours the entire background, not
just a chip; off-focus variants blurred in a queue, focus = unblur +
centre + background recolours. Showcase timing (~1500ms) must shrink
for commerce [S]; background colour alone encoding variant fails
colour-blind users — pair with a text label [S].
Accent job cap [W]: one accent hue, at most three jobs (e.g. price +
CTA + map zone). A fourth job means the accent no longer means
anything. Extends colour-budget removal with a countable cap.

## 5. Type ratio failure bound; glass legibility [W+L]
Golden-ratio steps (÷1.618 → 68/42/26) suit hero/poster/product cards;
too steep for dense app UI — cap ratio ~1.2 there [S]. A scale rule
without its failure bound gets applied everywhere.
Glass/blur cards only read over saturated shapes behind them; over
photos use blur + low-opacity panel, not scrim alone. Real data text
on glass loses legibility — panel, scrim, or keep data off glass [S].

## 6. Process lessons [L]
- Buy-in is a design budget line: ~30% designing, ~70% bringing
  stakeholders along; count handoff+QA as design cost.
- Three-concept presentation for contested screens: designer-best /
  stakeholder-literal / synthesis, strengths annotated on-mock,
  favourite declared. 3× mock cost — contested screens only [S].
- Silent-testing protocol: one task per flow, moderator silent until
  done/give-up, 5–10 min what/where/when/why debrief.
- File IA mirrors process; handoff = dated snapshot; design
  zero-data/long-name/corner states, not only the perfect state.
- Persona simulation needs backstory + memory + routine, else theatre;
  parasocial risk is a design constraint.
- Context-inheriting AI pipeline: chain artifacts (mail→summary→reply→
  brief) over blank prompt; design for verification + privacy.
  Extends AI trust = permission+visibility+undo with artifact chaining.
- Convention-inversion audit [W]: prominence, colour polarity and
  label wording must all point at the intended action; never
  "cancel the cancel".
- Metaphor needs a visible twin [W]: swipe-into-shoebox add-to-bag is
  memorable but undiscoverable; pair with a visible button.
- Configurator as physical-state sequence [W]: one attribute per
  step, object morphs with continuity, persistent CTA — high-price/
  low-SKU only, never catalogue browsing [S].
- Task-mode surface inversion [W]: light list for scanning, dark
  immersive detail for hero; inversion must be task-driven.
- Input-state guard [W]: max-length check before append; delete =
  incremental backspace, never full reset (PIN/OTP fields).
- Loading construction [W]: angular-gradient dissolving tail; dual
  offset wave layers = liquid depth; never fake determinate progress.
- Generated light+dark palettes still need manual contrast
  verification; dark accent lightens/desaturates; scoped token flip
  at container scope [W].

## 7. Flutter material_ui Expressive — absence claims retired [V]
No releases since 2026-12-24 (Compose stable 1.13.1/material3 1.5.0,
alpha 1.14.0-alpha03; material_ui updated 2026-12-14). Verified on
opened official pages:
- `Springs` tokens exist (standard+expressive × spatial/effects ×
  fast/default/slow as ready SpringDescription constants). Stop
  hand-porting `SpringDescription.withDampingRatio(...)` constants —
  the token is the API. Token damping = ratio ζ; coefficient =
  ratio × 2 × sqrt(stiffness). Speed: most motion default, smaller
  fast, larger slow.
- `LoadingIndicator` + `.contained` in Flutter: 48×48 box, 38×38
  active, determinate value morphs first→last polygon, no size jump
  between determinate/indeterminate. Retires "Flutter: custom painter".
- Expressive is opt-in PER COMPONENT via `StyleVariant` theme variant
  (buttons/FAB/IconButton landed; fallback material3). Generated
  Flutter must set the variant in theme, never assume expressive
  defaults. Compose is scheme-level — cross-stack code must not
  mirror 1:1 [S].
- Sheet drag/fling dismissal respects `PopScope` (canPop:false →
  animates back open) — confirm-before-discard sheets use PopScope,
  not custom drag guards.
- Scrim default = `ColorScheme.scrim` 32% (was black54) — never
  hard-code black54.
- `Typography.material2025` populates emphasized styles; reading them
  under default typography yields null — opt in via ThemeData.
- `MaterialShapes`/`MaterialShapeBorder` morph first-party.
```dart
import 'package:material_ui/material_ui.dart';
final sim = SpringSimulation(Springs.expressiveDefaultSpatial, 0, 1, velocity);
const LoadingIndicator.contained(semanticsLabel: 'Loading')
ThemeData(typography: Typography.material2025(colorScheme: scheme))
```

## 8. Verified components + retired flags [V]
- Shape library = **35 shapes** (retires "shape count unverified").
  Decorative shape = identity/emphasis only; never morph dense rows [S].
- Expressive segmented lists: selection shape morph 4dp inner/16dp
  outer → 16dp all corners, primaryContainer selected; slot target
  ≥48dp, content slot largest. Shape+colour selection survives
  dynamic colour / colour-blindness — not colour alone.
- Scroll fields (new): scroll + input modes, finite/infinite, sizes
  S 1–2/M 3/L 4 digits; Compose `ScrollField` since material3 1.5.0.
  Bounded numeric/unit choice → scroll field over dropdown/slider,
  input mode always kept as accessible alternative [S].
- Connected text fields (date/OTP/code groups share one container,
  inner seams), expressive chips, time-picker scroll variant.
- FlexBox + Grid stable in Compose 1.13; FlexBox supersedes
  FlowRow/FlowColumn for new code (not lazy; Grid strict 2D spanning).
  Chip/tag/filter rows emit FlexBox (grow/shrink = preserve-priority
  reflow mechanism). Exact config DSL shape unverified — verify
  before quoting [S].
- Compose 1.14 alpha: `Modifier.backdropBlur` (API 31+ uniform, 33+
  varying) + grain — alpha-flagged, needs opaque fallback; critical
  text never over unblurred busy content.
- Flutter `CarouselView` infinite/onIndexChanged verified — retire
  flag. Infinite only for ambient/banner, never finite task lists [S].
- HIG Materials: clear Liquid Glass over bright content → 35% dimming
  layer [V]; "becomes opaque under Reduce Transparency" still
  unstated — keep unverified.
- WCAG: 2.4.12 AAA no part of focused component hidden; 3.2.6 A
  consistent help order; 3.3.9 AAA accessible auth enhanced
  (3.3.7 is redundant entry — hour5 label corrected). Sticky bar/FAB
  must not cover focused field: scroll padding = chrome height [S].
- flutter_animate pattern [O, library stale — pattern only]:
  effect-chain inherited timing, `then()` baseline, immutable effect
  lists as named motion tokens, scroll adapters. Motion recipes are
  tokens, same as colour/type.

## Still unverified — do not quote
iOS tab/nav 49/44pt; FAB-menu stagger defaults; Compose Style API
benchmarks; Flutter split-button/FAB-menu/button-scale absence
(re-check material_ui changelog weekly — absence logic disproved);
StyleVariant expressive member name; FlexBox config DSL; ScrollField
height dp value; Reduce Transparency full opacity claim.
