# Daily 2026-12-24 — surface cost, colour-removal order, verified springs, expressive controls

Guide only, no source links/handles. Evidence: [W] frames watched,
[L] voiceover transcript listened, [V] verified official docs/source,
[O] observed in repo, [S] synthesis. Inferred dp/% from video are [S].

## 0. Coverage this run

- Backlog first: before/after redesign studio download retry still
  login-walled (empty media response, 0/200 watched) — stopped, no
  bypass, stays in backlog.
- Hour-1 curation account continued: 48 new reels downloaded
  sequentially (no 429/wall), 48 contact sheets = 864 frames read
  visually [W], 23 transcripts returned, 19 usable voiceovers [L]
  (+2 trivial, 1 unintelligible, 1 speech reel with no transcript —
  listen-gap flagged), rest music-only frames-only. Account total now
  111/275 watched; 164 remain in backlog. It is a repost/curation
  account: original-creator credit lives in captions, rarely in
  frames — curated examples, never author evidence, reposts ≠ consensus.
- GitHub/docs: 5 repos (androidx token/component source, compose-samples
  BOM 2026.12.00, nowinandroid on Navigation 3, flutter/samples lagging,
  material-components-android alive but Views-only) + Apple HIG tab bars,
  Android Navigation 3, Flutter CarouselView/SpringDescription [V/O].

## 1. Card surface cost multiplies in grids [W+L]

Requirement: scannable product/content grid. User thought: "compare
fast, don't pay visual tax per item." A card container (background +
border + internal padding) is paid **per cell**; in a dense grid the
surfaces, not the content, dominate. Decision: drop the container,
convert internal padding into inter-card whitespace, align on one
grid; restore surface only for hover/pressed/preview state (dynamic
hover card). Why: whitespace separates as well as borders at zero
per-cell cost; surface becomes a state signal instead of wallpaper.
When-not: single hero card, tappable affordance unclear without
surface, mixed media needing containment. Compose: `LazyVerticalGrid`
items with no `Card`, `Arrangement.spacedBy(16.dp)`, state surface via
`Modifier.background` on pressed/hover only. Flutter: `GridView` +
`InkWell` splash as the only surface, spacing in delegate.

## 2. Colour-budget removal sequence [W+L]

Requirement: calm a saturated screen without losing identity. Order
matters — remove colour in this sequence, checking hierarchy after
each step: (1) neutralise chrome first (top/bottom bars to one mode,
saturated nav "+" → neutral icon, saturated avatar → neutral);
(2) category chips saturated → neutral with non-hue selected state;
(3) saturated ground → neutral + one elevated surface; (4) card
backgrounds → single left keyline / whitespace; (5) heavy dark
summary block → light surface, colour only on the accessible primary
action/number. Same tokens then carry into dark mode. Tradeoff: lost
category hue-coding must be replaced (label, icon, position), never
silently dropped. This is demote-before-add applied to saturation:
chrome is the lightest layer, accent rationed to the worker element.

## 3. Spacing disconnect ceiling — ratio, not literal tokens [W]

Watched rule: inside a group, gaps that grow too large disconnect
elements perceptually (source: elements ≥6, groups ~8, never >10
inside a group; wrapper 16, screen 20–30). Do NOT encode 6/10 as
tokens — it breaks the 8pt grid. Encode the ratio test [S]: outer gap
≥2× inner gap at every nesting level (8 inside / 16 between /
24 section), and if inner gap approaches outer gap, grouping fails
the blur test regardless of absolute values.

## 4. Background identity needs a protected quiet zone [W]

Ground colour can carry chapter/state identity (whole saturated
background swaps per item/selection, label treatment fixed, text
quiet) and depth can come from occlusion (giant display word behind
subject/product, zero shadow). Failure mode watched in same batch:
parallax/glass heroes let background occlude the headline and swallow
the glass CTA. Rules: identity in background only with a protected
quiet zone for action text; information never lives in the occluded
word; hero must settle before image (hide the image — hierarchy must
survive on flat ground); fix the anchor, swap the field (lock frame +
headline baseline, animate colour/copy only in carousels/onboarding).

## 5. Waiting-state taxonomy [W+L+S]

Match the indicator to the wait the user perceives: determinate bar
(known progress), typing dots (human composing), pulse presence
(alive/available), spinner (short unknown), staggered waveform
(voice; synchronized bars = loading, staggered = voice; idle circle
↔ bars morph). Typing animation ~500ms/char is already slow — short
words only, reserve final width so layout never reflows. Literal
stretch-to-load (hand pulls sheet, new row settles, no spinner) is
delightful but needs reduced-motion + tap fallback [S]. AI generation
is a draft state [L]: narrate status during waits, regenerate in
place, lock liked parts (palette swatches) before regenerating,
human owns final details; generated secondary text often fails
contrast — verify, don't trust.

## 6. Auth + commit morphs [W]

- Email-first auth: merge login/signup, delete password field up
  front, one Continue, social outlined below "or" — branch deferred
  until identity is known (≤2 fields before task, trust order).
  Costs to fix: placeholder-as-label, hidden forgot-password.
- Swipe-to-send state morph: pill track → drag thumb → track
  collapses into success badge above amount confirmation +
  Track/Cancel. One element carries idle → committed → done; payoff
  in place, never navigate away to confirm. Irreversible only.
- Before/after slider integrity: object pixel-static, only clip
  boundary moves (ease-out 200–300ms), handle + labels mandatory;
  code as continuous clip fraction both stacks.
- Empty state keeps the same action geometry as filled state
  (Add/Edit row retained); titles capped (3 lines) in spec.

## 7. Responsive = preserve priority, reflow rest [W]

Responsive is not shrink: collapse menu, headline scales ~2/3, stat
row → horizontal scroll; CTA/nav rail pinned while columns grow;
crop diagonal/hero cards instead of shrinking them; pale artwork
behind text must lose contrast before text settles. Responsive card
recipe: two fill containers (image/content) + min/max width on card
**and** both containers + wrap on tags **and** card — missing any
level breaks reflow. Compose `BoxWithConstraints`/`widthIn`, Flutter
`LayoutBuilder` + `Wrap`. Real-scale audit [L]: approve at 100% with
anchor button 40/44/48 first; zoomed-out approval is invalid.
Contrast stepping in situ [W]: step the actual fg/bg pair
2.9 fail → 3.0 AA-large → 4.5 AA on the real ground; fix colour,
don't add scrims. Recessed field (fill darker than surface) + raised
darkest CTA, with before/after ratio proof (2.93 FAIL → 5.46 AA) —
copy that proof format into evals.

## 8. M3 spring tokens VERIFIED — retire "spring numbers unverified" [V]

Use the scheme, don't hand-pick springs:
`MaterialTheme(motionScheme = MotionScheme.expressive())`, custom
motion pulls `MaterialTheme.motionScheme.defaultSpatialSpec()` etc.
Damping ratio / stiffness (androidx motion tokens):

| spec | standard | expressive |
|---|---|---|
| default spatial | 0.9 / 700 | 0.8 / 380 |
| fast spatial | 0.9 / 1400 | 0.6 / 800 |
| slow spatial | 0.9 / 300 | 0.8 / 200 |
| default effects | 1.0 / 1600 | 1.0 / 1600 |
| fast effects | 1.0 / 3800 | 1.0 / 3800 |
| slow effects | 1.0 / 800 | 1.0 / 800 |

Effects identical in both schemes, always damping 1.0 (never
overshoot colour/alpha). Spatial overshoot is scheme+speed dependent:
expressive fast 0.6 bounciest, standard 0.9 barely overshoots —
"~0.8" is expressive default/slow only. Flutter exact port [V API +
S port]: `SpringDescription.withDampingRatio(mass: 1, stiffness: 380,
ratio: 0.8)` = expressive default spatial (damping coefficient ≈31.2);
keep mass = 1 (underdamped formula corrected in Flutter 3.32).
Toast spring damping ~20 / stiffness ~180 in older references is NOT
an M3 value and mixes units — retune to 0.8/380 if M3-expressive feel
is intended, else label [S] honestly.

## 9. Text-field 56dp = MinHeight floor, NOT a token [V]

`TextFieldDefaults.MinHeight = 56.dp` is a public default, overridable
via `Modifier.heightIn`; neither outlined nor filled token files
contain any height — height emerges from content + padding, floored
at 56. Treating 56 as a token hard-fixes height and breaks 200% text
/ multi-line growth: floor, fields must grow. Real tokens [V]:
outlined outline 1dp, hover 1dp, focus 3dp, disabled outline opacity
0.12, disabled content 0.38, icons 24dp, shape CornerExtraSmall 4dp;
filled indicator 1dp, focus 2dp, disabled container opacity 0.04.
Focus outline tripling 1→3dp is the focus signal — don't flatten it.
Flutter: no 56 token either; `BoxConstraints(minHeight: 56)` as floor
only [S]. Retires the old "56dp token unverified" flag — wording
changes, not just the flag.

## 10. Expressive controls [V]

- **Button five-size scale**: container/icon XS 32/20, S 40/20
  (default), M 56/24, L 96/32, XL 136/40dp; label style scales
  (LabelLarge → TitleMedium → HeadlineSmall → HeadlineLarge); shape
  tightens on press, relaxes on select — shape is a state signal,
  tactile squash without scale tricks. XS/S visual height < 48:
  hit area stays ≥48 via `minimumInteractiveComponentSize()`. 48 is
  the touch-target floor, not the visual height — older "button
  height 48" wording conflated them. Flutter: encode heights as
  `ButtonStyle` minimumSize tokens, `MaterialTapTargetSize.padded` [S].
- **Split button**: one dominant action + close variant (Save / Save
  as…) = `SplitButtonLayout`, S height 40dp, seam 2dp, trailing icon
  22dp, inner corners tightened so pair reads as one object; one 48dp
  target envelope, two actions. Flutter: two filled buttons, 2dp gap,
  outer radius full, inner small [S].
- **FAB menu**: 2–5 related create actions →
  `FloatingActionButtonMenu` + toggle FAB, staggered labelled items
  (labels beat icon-only speed-dial guessing); single create stays
  plain FAB. Flutter: FAB + staggered labelled mini-FAB column,
  reverse stagger on close [S].
- **Loading indicator**: shape-morphing `LoadingIndicator()`
  (active 38dp, contained 48×48 CornerFull) replaces spinner for
  short waits in expressive apps; determinate variant morphs by
  progress. Still pair text status for long waits. Flutter: keep
  progress indicator / custom painter, don't fake with rotating icon [S].
- **Carousel keylines**: Compose item spacing 0, peek items compress
  40–56dp, single-advance fling (≤1 item); Flutter
  `CarouselView.weighted(flexWeights: [3,2,1])` + `shrinkExtent`.
  Peek/compressed neighbour is the scroll affordance — never
  full-bleed single item with no peek outside full-screen layout.
- **Navigation 3** [V/O]: stable 2025-11-19; own the back stack
  (`SnapshotStateList<NavKey>` + `NavDisplay`), per-tab stacks,
  list-detail scene strategy per window class, serializable keys
  survive process death. Design destinations as keys, scenes per
  window class — canonical layouts now have a first-party mechanism.
- **iOS tab bar** [V]: current HIG publishes NO iOS tab/nav height
  (only tvOS 68pt) — 49/44pt remain convention, do not quote as
  official. New model: bar floats on Liquid Glass over content
  (design content to scroll under chrome, critical text out of glass
  zone), minimize-on-scroll with accessory, trailing Search tab,
  iPad top-floating/sidebar-convertible. Never hard-code 49/44;
  read safe-area insets [S].

## 11. Corrections applied to SKILL.md

1. Spring numbers quotable (§8); "~0.8 overshoot" refined per scheme.
2. Text-field 56dp = MinHeight floor, not token (§9).
3. Button 48 = target floor; M3 default container 40dp, five sizes (§10).
4. Toast spring labelled non-M3 [S] with retune path (§8).
5. iOS height flag stays, reason strengthened: HIG silent (§10).

Still unverified — do not quote: iOS 49/44pt as official; Flutter
CarouselView infinite/onIndexChanged (blog claim); Flutter absence
claims for split button/FAB menu/loading indicator/button scale
(not found in docs checked ≠ non-existent); FAB-menu numeric
stagger defaults; Compose Style API benchmarks.
