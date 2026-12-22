# Hour 5 authoritative evidence — accessibility, WCAG, skill evals (detail)

Verified fact-groups V20–V32, researched 2026-12-21 from official pages actually opened. The main reference `hour5-authoritative-notifications-widgets-accessibility.md` carries the distilled rules; open this file for full evidence, WCAG measurement detail and formulas, platform tables, and source URLs. Paraphrased unless marked **Exact:**.

## Accessibility — iOS

Source for V20–V23: Apple HIG, "Accessibility" —
https://developer.apple.com/design/human-interface-guidelines/accessibility

- **V20 — Apple contrast table.** The
  Accessibility Inspector applies WCAG AA thresholds by type size and weight:
  text **up to 17pt at any weight needs 4.5:1**; text at **18pt at any weight
  needs 3:1**; **bold text at all sizes needs 3:1**. If the default scheme
  misses these, provide a higher-contrast scheme for the Increase Contrast
  setting, and check both light and dark appearances. Prefer system colors,
  which have accessible variants. Never convey meaning by color alone (the page
  calls out red–green and blue–orange); add shapes or icons, and let users
  customize chart colors.
- **V21 — Control size and padding numbers.** iOS/iPadOS default control size
  44×44pt, minimum 28×28pt; the same table gives macOS 28/20, tvOS 66/56,
  visionOS 60/28, watchOS 44/28 (default/minimum). Allow about **12pt of padding around bezeled elements** and about
  **24pt of padding around the visible edges of non-bezeled elements**.
- **V22 — Text enlargement target.** Let people enlarge text to **at least
  200%** (140% on watchOS), via Dynamic Type or a custom UI. Default/minimum
  type sizes from the same page: iOS/iPadOS 17/11pt, macOS
  13/10, tvOS 29/23, visionOS 17/12, watchOS 16/12. Thin font weights need
  larger sizes to stay legible.
- **V23 — Motion, gestures, timing, Assistive Access.** Reduce Motion means:
  reduce automatic and repetitive animations (including zooming, scaling, and
  peripheral motion), tighten springs with less bounce, track gestures
  directly, avoid z-axis depth animation, replace x/y/z transitions with fades,
  and avoid animating into or out of blurs. Keep gestures simple and always
  provide a non-gesture alternative (e.g. swipe-to-delete plus a Delete
  button); label controls for Voice Control and support Siri/Shortcuts.
  Minimize time-boxed auto-dismissal; prefer explicit dismissal. For Assistive
  Access: expose core functionality only, one interaction per screen, and
  **confirm twice** before hard-to-recover actions. Pair audio with haptics and
  visual cues; provide captions/subtitles, audio descriptions, and transcripts.

Source for V24: Apple HIG, "VoiceOver" (page dated March 7, 2025) —
https://developer.apple.com/design/human-interface-guidelines/voiceover

- **V24 — VoiceOver labeling rules.** Give every key element an alternative
  label (not visible onscreen); system controls have generic labels, so supply
  more descriptive ones, label custom elements, and keep labels updated as the
  UI changes. Describe a meaningful image only for the information the image
  itself conveys, not nearby captions; give charts and infographics a concise
  description plus accessible interactions; exclude purely decorative images
  from the accessibility tree. Use unique screen titles (the first thing
  assistive tech receives) and accurate section headings; specify grouping,
  order, and links where relationships are visual-only — reading order follows
  language/locale (top-to-bottom, left-to-right for US English), e.g. group an
  image with its caption. Notify VoiceOver of visible content/layout changes
  (`AccessibilityNotification`) and support rotor navigation by headings and
  links (`AccessibilityRotorEntry` and related APIs). The page references
  trait APIs but does **not enumerate trait names or values** (see U08).

## Accessibility — Android

Source for V25–V26: Android Developers, "Make apps more accessible" —
https://developer.android.com/guide/topics/ui/accessibility/apps.html

- **V25 — Android contrast thresholds in sp.** Text smaller than **18sp**, or
  bold text smaller than **14sp**, needs at least **4.5:1** contrast against
  its background; all other text needs at least **3:1**.
- **V26 — Touch targets and contentDescription rules.** Interactive elements
  need a touch target of at least **48dp × 48dp** (larger is better); Compose
  Material `Button`, `IconButton`, and `ListItem` enforce this, and custom
  elements should set `sizeIn(minWidth = 48.dp, minHeight = 48.dp)` — the
  visible element may be smaller than its target. A `contentDescription`
  describes purpose or result, not visual details; convey the control type
  with `Role` semantics (e.g. `Role.Button`, `Role.Switch`) instead of baking
  it into the text, and avoid redundancy ("Submit", not "Submit button"). Every
  description must be unique — list items must reflect their unique content.
  Decorative elements get `hideFromAccessibility` or
  `contentDescription = null`. Plain `Text` needs no contentDescription;
  TalkBack announces the text itself.

Source for V27: Android Developers, "Features and APIs Overview" (Android 14) —
https://developer.android.com/about/versions/14/features

- **V27 — Font scaling to 200%, nonlinear.** From Android 14 the system supports font scaling **up to
  200%** with a nonlinear curve: large text scales more slowly than small text,
  preserving hierarchy and avoiding cut-off text. Always specify text sizes in
  sp and test at the maximum font size. Do **not** use sp for padding or assume
  implicit padding in view heights — with nonlinear scaling, 4sp + 20sp may not
  equal 24sp. Define `lineHeight` in sp so it scales with the text. Convert
  with `TypedValue.applyDimension()` / `deriveDimension()`; do not hardcode
  equations from `Configuration.fontScale` or `DisplayMetrics.scaledDensity`
  (the latter is no longer accurate; `fontScale` is informational only).

## WCAG 2.2 additions

Operative detail behind the headline numbers (24×24 target floor, focus
indicator ≥2px perimeter at ≥3:1):

- **V28 — 2.4.11 Focus Not Obscured (Minimum), AA.** Source: W3C Understanding
  document — https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-minimum.html
  When a component receives keyboard focus, author-created content must not
  hide it **entirely**; partial obscuring is allowed at AA and prohibited at
  AAA (2.4.12). Typical culprits: sticky headers/footers and non-modal dialogs;
  a cookie banner that entirely covers the focused component fails. Fixes:
  scroll padding, making the overlay modal, or closing it when focus leaves.
  The criterion evaluates the component, not the focus indicator. For
  user-movable content only the initial position counts, and content the user
  opened is excepted if it can be revealed without advancing focus (Esc key or
  scrolling).
- **V29 — 2.5.7 Dragging Movements, AA.** Source: W3C Understanding document —
  https://w3c.github.io/wcag/understanding/dragging-movements.html
  All functionality that uses dragging must also be achievable with a single
  pointer **without dragging**, unless dragging is essential or determined by
  the user agent. Keyboard equivalence alone does **not** satisfy it — the
  alternative controls must be clickable/tappable. Passing patterns: tapping a
  slider track to set the value, a text input beside the slider, up/down
  buttons for a sortable list, pan buttons on a map, previous/next buttons on
  a carousel, tap-to-start/tap-to-end selection. User-agent scrolling is exempt
  unless the author suppresses it or implements their own; a path-based
  swipe/flick alone is not a valid single-pointer alternative.
- **V30 — 2.5.8 Target Size (Minimum), AA — exceptions and measurement.**
  Source: W3C Understanding document —
  https://w3c.github.io/wcag/understanding/target-size-minimum.html
  Pointer targets are at least **24×24 CSS pixels**, with five exceptions:
  **Spacing** (a 24px-diameter circle centered on each undersized target's
  bounding box must not intersect another target or another undersized
  target's circle), **Equivalent** (another control on the same page meets the
  criterion), **Inline** (target in a sentence or constrained by non-target
  line-height), **User Agent Control** (size set by the user agent, unmodified
  by the author), and **Essential** (presentation essential or legally
  required, e.g. map pins). Measurement: a target passes the size test only if
  a solid 24×24 square fits completely inside it — a 24px-diameter circle does
  not. The requirement is zoom-independent (zooming in cannot be claimed as
  compliance), does not apply to targets obscured by user-triggered content
  (dropdowns, modals, cookie banners), but does apply to targets inside that
  new content. Worked examples: 20×20 buttons with 4px gaps pass via spacing;
  the same buttons with no gap fail; 16px-tall wide buttons pass in a single
  row but fail stacked with 1px gaps; menu items need 24px height including
  padding (18px fails). The stricter 2.5.5 (Enhanced) threshold is 44×44.
- **V31 — 2.4.13 Focus Appearance, AAA — exact test.** Source: W3C
  Understanding document —
  https://w3c.github.io/wcag/understanding/focus-appearance.html
  The visible focus indicator must have an area at least as large as a **2 CSS
  pixel thick perimeter** of the unfocused component (or sub-component), **and**
  at least **3:1 contrast between the same pixels** in the focused vs
  unfocused states (a change-of-contrast test, unlike the adjacent-pixel tests
  in Text/Non-text Contrast). Exceptions: user-agent-determined indicators the
  author cannot adjust, and indicators whose color and background the author
  did not modify. The simplest pass is a solid outline at least 2px thick;
  an indicator inset inside the component must be thicker (the document's
  example: a 2px inset fails, 3px passes). Perimeter area formulas: rectangle
  4h + 4w; circle 4πr; rounded rectangle 4h + 4w − (16 − 4π)r. Example: a
  90×30px button needs a 480px² indicator area. Changing the whole component's
  color can pass if it contrasts ≥3:1 with the original, but is not best
  practice. Shadow/glow outside the component does not count toward the
  perimeter.

## Agent-skill evaluation guidance

Source for V32: agentskills.io, "Evaluating skill output quality" (page marked
updated 2026-03-16) — https://agentskills.io/skill-creation/evaluating-skills

Most of this page is covered in `hour2-skill-engineering.md` and
`hour4-authoritative-commerce-ai-maps-skills.md` §E (2–3 cases, with/without-skill or old-version baselines, clean
context, iteration-N run folders, timing/token capture, assertions written
after seeing first outputs, PASS/FAIL with evidence, blind comparison,
benchmark deltas, pruning always-pass assertions, investigating always-fail
ones, studying pass-with/fail-without cases, tightening high-variance
assertions, generalizing instead of overfitting, keeping the skill lean,
explaining why, bundling repeated work into scripts). Description-triggering
guidance (imperative phrasing, user intent, err on the pushy side, 1024-char
limit, ~20 trigger queries) and progressive-disclosure tiers (~100-token
metadata, <5k-token body, <500 lines, table of contents for references over
100 lines, one level deep) likewise match those references.

- **V32 — Nuances from the evaluating-skills page.** (a) Include
  at least one edge-case/boundary prompt in the eval set. (b) Prompts should
  carry realistic context (real file paths, column names), not vague requests.
  (c) Keep a human-review feedback file (e.g. `feedback.json`) alongside the
  assertions. (d) Subjective qualities (style, whether output "feels right")
  belong to human review, not assertions. (e) Standard deviation is only
  meaningful across multiple runs; with the first 2–3 cases, judge raw counts
  and the with/without delta. (f) Stop iterating when feedback is consistently
  empty or improvements stop being meaningful. (g) The `skill-creator` skill
  automates this workflow.
