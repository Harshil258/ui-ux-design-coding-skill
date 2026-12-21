# Hour 5 — Authoritative verification: notifications, widgets, accessibility

Researched 2026-12-21. Official sources only: Apple Human Interface Guidelines /
Apple Developer Documentation (developer.apple.com), Android Developers
(developer.android.com), Material Design 3 (m3.material.io), W3C WCAG
Understanding documents (w3.org / w3c.github.io), and agentskills.io.

How to read this file:

- **Verified** = the fact was read on an official page that was actually opened
  in this session. Each verified item carries its source name and URL.
- **Unverified** = no opened official page stated it. It stays flagged; do not
  promote it into SKILL.md as a fact.
- Everything is paraphrased unless marked **Exact:**, which is a short verbatim
  fragment (kept under a few words) where the precise wording matters.
- Numbers already verified in SKILL.md / hour2 / hour4 references are not
  repeated, except where this hour upgrades a previously unverified item.
- Counting unit: one numbered fact-group (V## / U##), which may contain several
  related values from the same page.

Totals: **35 verified fact-groups, 13 unverified items.** All four
flagged-unverified specs from earlier hours remain unverified (U09–U12).

## Contents

- [1. Verified — iOS notifications](#1-verified--ios-notifications)
- [2. Verified — Android notifications](#2-verified--android-notifications)
- [3. Verified — iOS widgets and Live Activities](#3-verified--ios-widgets-and-live-activities)
- [4. Verified — Android app widgets](#4-verified--android-app-widgets)
- [5. Verified — accessibility, iOS](#5-verified--accessibility-ios)
- [6. Verified — accessibility, Android](#6-verified--accessibility-android)
- [7. Verified — WCAG 2.2 additions](#7-verified--wcag-22-additions)
- [8. Verified — agent-skill guidance, what is new](#8-verified--agent-skill-guidance-what-is-new)
- [9. Flagged-spec retry: adjacent verified facts](#9-flagged-spec-retry-adjacent-verified-facts)
- [10. Unverified — do not state as fact](#10-unverified--do-not-state-as-fact)
- [11. Skill-ready rules (paste-ready, no URLs)](#11-skill-ready-rules-paste-ready-no-urls)

## 1. Verified — iOS notifications

Source for V01–V03: Apple HIG, "Managing notifications" —
https://developer.apple.com/design/human-interface-guidelines/managing-notifications

- **V01 — Four interruption levels, with a behavior matrix.** Noncommunication
  notifications must declare an interruption level: Passive (view at leisure),
  Active (the default), Time Sensitive (needs immediate attention, e.g. account
  security, package arrival), Critical (health/safety; extremely rare, aimed at
  government, health, and home-security apps). Behavior, in order
  (overrides scheduled delivery / breaks through Focus / overrides Ring-Silent):
  Passive No/No/No; Active No/No/No; Time Sensitive Yes/Yes/No;
  Critical Yes/Yes/Yes. Permission is required before sending any notification,
  and the user can silence all notifications (government alerts excepted in
  some locales). Communication notifications are a separate class from
  noncommunication ones.
- **V02 — Time Sensitive has a one-hour window.** Use it only when the event is
  happening now or within an hour. The system explains the level the first time
  such a notification arrives and periodically prompts the user to re-evaluate
  whether the app may keep using it. On Apple Watch, a swipe can mute the app
  for 1 hour or turn off Time Sensitive delivery.
- **V03 — Marketing rules.** Promotional notifications require explicit user
  permission, must never use the Time Sensitive level, and the app must provide
  an in-app notification settings screen.

Source for V04: Apple Developer Documentation, "Declaring your actionable
notification types" —
https://developer.apple.com/documentation/usernotifications/declaring-your-actionable-notification-types

- **V04 — Actionable notifications are category + actions, handled in the
  background.** The system shows one or more action buttons; tapping one sends
  the action to the app, which processes it without launching. Categories
  (`UNNotificationCategory`) and their actions (`UNNotificationAction`, each a
  localized title plus options) must be registered at launch, every registered
  action must be handled, and payloads carry the category identifier
  (`aps.category`, with `aps.alert.title` / `aps.alert.body`). A destructive
  action option gets a different highlight. Text-input actions
  (`UNTextInputNotificationAction`) show an editable field in the notification.
  The documented example uses two actions (Accept / Decline). The page states
  **no maximum action count and no title/body length limits** (see U01, U02).

## 2. Verified — Android notifications

Source for V05–V06: Android Developers, "Create and manage notification
channels" — https://developer.android.com/develop/ui/compose/notifications/channels

- **V05 — Channels are mandatory and user-owned after creation.** Targeting
  Android 8.0 (API 26) or higher requires notification channels. A channel is a
  unique ID plus a user-visible name plus an importance level. Create one
  channel per notification type (e.g. one per conversation group). After a
  channel is created the app cannot change its behaviors or importance — the
  user has complete control; only the name and description can be updated.
  Channel groups organize the settings UI (e.g. personal vs work accounts) and
  a channel's group association is immutable once submitted.
- **V06 — Five importance levels, 0–4, with fixed behavior.** Exact mapping
  from the page's table: Urgent = `IMPORTANCE_HIGH` (4), makes a sound and
  appears as a heads-up notification; High = `IMPORTANCE_DEFAULT` (3), makes a
  sound; Medium = `IMPORTANCE_LOW` (2), no sound; Low = `IMPORTANCE_MIN` (1),
  no sound and not shown in the status bar; None = `IMPORTANCE_NONE` (0), no
  sound and not shown in the status bar or shade. Before API 26, the equivalent
  is `setPriority()` with the `PRIORITY_*` constants. Note: the same page also
  says all notifications appear in the drawer and on the launcher badge
  regardless of importance (badge appearance is modifiable) — both statements
  are recorded as the page gives them; treat the None row as controlling for
  status-bar/shade visibility.

Source for V07–V11: Android Developers design guide, "Notifications" —
https://developer.android.com/design/ui/mobile/guides/home-screen/notifications

- **V07 — Action counts by template.** An expanded notification shows **up to
  three actions** of any kind (suggested replies, emphasized pill actions, or
  standard text actions); text actions must not duplicate what tapping the body
  does. Media template: up to 3 actions collapsed, up to 5 expanded with a
  larger image, up to 6 expanded with no image. A reply action suits short
  text; longer typing should open the app, and messaging notifications should
  stay posted after a reply until the conversation pauses.
- **V08 — Text length guidance (the only official character numbers found).**
  Android truncates the content title to a single line even when expanded.
  **Exact:** a good title "doesn't exceed 30 characters" — put the most
  important information first, avoid variables unless they are a number or
  short, and exclude the app name. Good content text avoids exceeding a
  **40-character** limit and must not repeat the title.
- **V09 — Heads-up snooze and grouping behavior.** Swiping up on a heads-up
  notification snoozes it: no further pulses from that event for **one
  minute**. Grouped notifications use a parent summary with expandable
  children; children drop the duplicate header, and each child must still be
  understandable on its own. The drawer orders notifications
  reverse-chronologically, adjusted by importance, recent alerts, starred
  people, and ongoing activity; stale notifications should be dismissed.
  Notification dots appear on the launcher from Android 8.
- **V10 — Lock-screen visibility and categories.** Visibility is public,
  private, or secret; private shows only the app name and icon plus optional
  non-personal text (the guide's example: "2 new messages"). Assign each
  notification a predefined category (call, message, email, event, promo,
  alarm, progress, social, error, transport, system, service, recommendation,
  status).
- **V11 — Permission, foreground service, and anti-patterns.** Most apps need
  user consent to notify; Android 13 (API 33) exempts media-session and call
  apps. Pre-prompt with the benefits in dismissible contextual UI, do not show
  the system dialog if the user dismissed that UI, and Android 13+ allows
  re-prompting. A foreground service must post a non-dismissible status-bar
  notification with a stop action. Progress notifications must include a cancel
  action, and non-cancelable activities do not warrant a notification at all.
  Never notify for cross-promotion/ads (prohibited on Google Play), users who
  never opened the app, return-to-app nudges with no user value, rating
  requests, sync status, recoverable errors, or holiday/birthday greetings.
  Anatomy: primary content most prominent, timestamp smaller above it, avatar
  for people, text-labeled actions on a separate background; a large icon is
  circular for a person, square otherwise, and never for branding.

## 3. Verified — iOS widgets and Live Activities

Source for V12–V15: Apple HIG, "Widgets" —
https://developer.apple.com/design/human-interface-guidelines/widgets

- **V12 — Families and where each size exists.** System family: small, medium,
  large, extra large, extra large portrait. On iPhone: small appears on Home
  Screen, Today View, StandBy, CarPlay, and HomeView; medium and large on Home
  Screen and Today View; extra large is **not** supported on iPhone (iPad, Mac,
  Vision Pro); extra large portrait is Vision Pro only. Accessory family:
  circular, inline, rectangular (iPhone/iPad Lock Screen; Watch complications
  and Smart Stack), plus corner on Watch only. On the Lock Screen the inline
  widget sits above the clock and circular + rectangular below it. StandBy and
  CarPlay reuse the small widget scaled up with its background removed; StandBy
  shows two small widgets side by side. visionOS widgets scale 75–125%.
- **V13 — Layout numbers.** Standard content margin **16pt** for most widgets;
  a tighter **11pt** can work for grouped content; margins are smaller on Mac
  desktop, Lock Screen, and StandBy. Coordinate the corner radius with
  `ContainerRelativeShape`. Type should be **11pt or larger**, using the system
  font, text styles, and SF Symbols; never rasterize text (VoiceOver needs
  real text). Animated transitions for data updates run **up to two seconds**.
  The inline accessory widget offers **only one tap target**. Buttons and
  toggles act without launching the app; tapping elsewhere must deep-link to
  the exact location the widget shows.
- **V14 — iPhone widget dimensions (pt), by screen size.** From the HIG
  dimensions table (small / medium / large / circular / rectangular / inline):
  - 430×932 screen: 170×170 / 364×170 / 364×382 / 76×76 / 172×76 / 257×26
  - 393×852 and 390×844 screens: 158×158 / 338×158 / 338×354 / 72×72 /
    160×72 / 234×26
  - 375×667 screen: 148×148 / 321×148 / 321×324 / 68×68 / 153×68 / 225×26
  - 320×568 screen: 141×141 / 292×141 / 292×311 / accessory sizes N/A

  The opened page's full table also covers 428×926, 414×896, 414×736, 375×812,
  and 360×780 iPhone screens plus iPad, visionOS, and watchOS; only the rows
  above are transcribed here.
- **V15 — Widget content rules.** Small is typically a single piece of
  information; larger sizes add layers and actions — do not just stretch the
  small layout to fill a large widget, and one best size beats offering every
  size. Content must be dynamic and fresh, but widgets do not update
  minute-to-minute and cannot show continuous real-time data; show a
  last-updated time when freshness matters. Meaning must never rely on color
  alone across the full-color, accented, and vibrant rendering modes; support
  light/dark, tinted/clear, Always-On reduced luminance, and StandBy's red
  low-light tint. In the gallery: realistic preview, placeholder shapes for
  loading, a description starting with an action verb (never "This widget
  shows…"), and sizes grouped under a single description.

Source for V16: Apple Developer Documentation, "Displaying live data with Live
Activities" —
https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities

- **V16 — Live Activity lifetime and presentation contract.** A Live Activity
  stays active for **up to eight hours**; the system then ends it and removes
  it from the Dynamic Island immediately. It remains on the Lock Screen until
  removed or for **up to four additional hours** — a **maximum of 12 hours** on
  the Lock Screen. The app must support every presentation: Lock Screen/banner,
  Dynamic Island compact (leading + trailing around the TrueDepth camera),
  minimal (when several activities run; attached or detached), expanded
  (touch-and-hold), and StandBy scaled/fullscreen. Tapping compact or minimal
  opens the app. A Live Activity runs in its own sandbox with **no network or
  location access**; updates come from ActivityKit in the app or APNs push. It
  is not a widget and has no timeline. Image assets must not exceed the
  presentation size or starting the activity may fail. If an app starts several
  activities, give each a relevance score.

## 4. Verified — Android app widgets

Source for V17–V19: Android Developers, "Provide flexible widget layouts" —
https://developer.android.com/develop/ui/views/appwidgets/layouts

- **V17 — Sizing attributes (Android 12 / API 31+).** `targetCellWidth` /
  `targetCellHeight` size the widget in grid cells and take precedence;
  `maxResizeWidth` / `maxResizeHeight` cap resizing; `minWidth` / `minHeight`
  and `minResizeWidth` / `minResizeHeight` set the floors. Prefer responsive
  layouts (or exact layouts: typically 2 sizes for phones — portrait and
  landscape — and 4 for foldables). Many handsets use a 5×4 grid; tablets are
  larger. The widget is stretched to the minimum number of cells satisfying
  its constraints, and cell dimensions and margins vary by device.
- **V18 — Cell-to-dp estimate table and formulas (typical 5×4 handset).**
  Portrait (width×height dp): 1×1 = 57×102, 2×1 = 130×102, 3×1 = 203×102,
  4×1 = 276×102, 5×1 = 349×102, 5×2 = 349×220, 5×3 = 349×337, 5×4 = 349×455.
  Landscape: 1×1 = 127×51, 2×1 = 269×51, 3×1 = 412×51, 4×1 = 554×51,
  5×1 = 697×51, 5×2 = 697×117, 5×3 = 697×184, 5×4 = 697×250.
  Formulas: portrait **(73n − 16) × (118m − 16) dp**; landscape
  **(142n − 15) × (66m − 15) dp**, for n columns × m rows. Use portrait widths
  for the width attributes and landscape heights for the height attributes,
  because width is smallest in portrait and height is smallest in landscape.
- **V19 — Worked examples from the page.** Default size example: 3×2 cells, or
  180×110dp before Android 12. Resizable-range example: 180–530dp wide,
  110–450dp high (3×2 to 5×2 on a 5×4 grid) — and the layout must work across
  the full min-to-max resize range. Responsive-layout cutoff example: small
  160×110 → 160×199, tall 160×200 → 214×200, wide 215×110 → 250×200. Pixel 4
  example: to resize down to 1 cell wide, `minResizeWidth` must be at most
  56dp (a portrait cell is at least 57dp); to resize to 1 cell high,
  `minResizeHeight` at most 50dp (a landscape cell is at least 51dp).

## 5. Verified — accessibility, iOS

Source for V20–V23: Apple HIG, "Accessibility" —
https://developer.apple.com/design/human-interface-guidelines/accessibility

- **V20 — Apple contrast table (upgrades an hour2 unverified item).** The
  Accessibility Inspector applies WCAG AA thresholds by type size and weight:
  text **up to 17pt at any weight needs 4.5:1**; text at **18pt at any weight
  needs 3:1**; **bold text at all sizes needs 3:1**. If the default scheme
  misses these, provide a higher-contrast scheme for the Increase Contrast
  setting, and check both light and dark appearances. Prefer system colors,
  which have accessible variants. Never convey meaning by color alone (the page
  calls out red–green and blue–orange); add shapes or icons, and let users
  customize chart colors.
- **V21 — Control size and padding numbers.** iOS/iPadOS default control size
  44×44pt, minimum 28×28pt (already in SKILL.md); the same table gives macOS
  28/20, tvOS 66/56, visionOS 60/28, watchOS 44/28 (default/minimum). New this
  hour: allow about **12pt of padding around bezeled elements** and about
  **24pt of padding around the visible edges of non-bezeled elements**.
- **V22 — Text enlargement target.** Let people enlarge text to **at least
  200%** (140% on watchOS), via Dynamic Type or a custom UI. Default/minimum
  type sizes from the same page: iOS/iPadOS 17/11pt (already known), macOS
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

## 6. Verified — accessibility, Android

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

- **V27 — Font scaling to 200%, nonlinear (resolves hour2's unverified "200%
  Android" item).** From Android 14 the system supports font scaling **up to
  200%** with a nonlinear curve: large text scales more slowly than small text,
  preserving hierarchy and avoiding cut-off text. Always specify text sizes in
  sp and test at the maximum font size. Do **not** use sp for padding or assume
  implicit padding in view heights — with nonlinear scaling, 4sp + 20sp may not
  equal 24sp. Define `lineHeight` in sp so it scales with the text. Convert
  with `TypedValue.applyDimension()` / `deriveDimension()`; do not hardcode
  equations from `Configuration.fontScale` or `DisplayMetrics.scaledDensity`
  (the latter is no longer accurate; `fontScale` is informational only).

## 7. Verified — WCAG 2.2 additions

These deepen the one-line WCAG 2.2 summary already in SKILL.md; the headline
numbers there (24×24 floor, focus ≥2px/3:1) are confirmed, and the operative
detail below is new.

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

## 8. Verified — agent-skill guidance, what is new

Source for V32: agentskills.io, "Evaluating skill output quality" (page marked
updated 2026-03-16) — https://agentskills.io/skill-creation/evaluating-skills

Most of this page is **already covered** by hour2-skill-engineering.md and
hour4 §E (2–3 cases, with/without-skill or old-version baselines, clean
context, iteration-N run folders, timing/token capture, assertions written
after seeing first outputs, PASS/FAIL with evidence, blind comparison,
benchmark deltas, pruning always-pass assertions, investigating always-fail
ones, studying pass-with/fail-without cases, tightening high-variance
assertions, generalizing instead of overfitting, keeping the skill lean,
explaining why, bundling repeated work into scripts). Description-triggering
guidance (imperative phrasing, user intent, err on the pushy side, 1024-char
limit, ~20 trigger queries) and progressive-disclosure tiers (~100-token
metadata, <5k-token body, <500 lines, table of contents for references over
100 lines, one level deep) likewise match hour2/hour4 — **nothing new found
there this hour.**

- **V32 — Genuinely new nuances from the evaluating-skills page.** (a) Include
  at least one edge-case/boundary prompt in the eval set. (b) Prompts should
  carry realistic context (real file paths, column names), not vague requests.
  (c) Keep a human-review feedback file (e.g. `feedback.json`) alongside the
  assertions. (d) Subjective qualities (style, whether output "feels right")
  belong to human review, not assertions. (e) Standard deviation is only
  meaningful across multiple runs; with the first 2–3 cases, judge raw counts
  and the with/without delta. (f) Stop iterating when feedback is consistently
  empty or improvements stop being meaningful. (g) The `skill-creator` skill
  automates this workflow.

## 9. Flagged-spec retry: adjacent verified facts

The four flagged specs themselves are still unverified (U09–U12). These
neighboring facts from the same official pages **are** verified:

- **V33 — Tab bars (iOS height not stated; tvOS is).** Source: Apple HIG,
  "Tab bars" — https://developer.apple.com/design/human-interface-guidelines/tab-bars
  The page gives **no iOS tab-bar height**. It does state the tvOS tab bar is
  **68pt tall** with its top edge **46pt from the top** of the screen, and
  that neither value can be changed. Qualitatively: the current tab bar is a
  floating Liquid Glass element that can minimize on scroll with an accessory
  view; a dedicated search tab sits at the trailing end; on iPadOS the top tab
  bar can convert to a sidebar; keep the default set to **5 or fewer tabs** so
  customization stays continuous across devices; badges are a red oval with a
  white number or exclamation mark; labels are single words; use filled SF
  Symbols.
- **V34 — M3 navigation bar behavior and state layers (height not stated).**
  Sources: Material Design 3, "Navigation bar" guidelines —
  https://m3.material.io/components/navigation-bar/guidelines — and specs —
  https://m3.material.io/components/navigation-bar/specs
  Use 3–5 destinations; vertical layout below 600dp width, horizontal at
  600–839dp; labels are required and run 1–2 words; icon contrast at least
  3:1; do not hide the bar on scroll while a screen reader is active; the FAB
  sits above the navigation bar; re-selecting the current destination scrolls
  to top. The flexible bar variant is shorter than the baseline bar, and the
  baseline is no longer recommended. State-layer opacities: hovered **8%**,
  focused **10%**, pressed **10%**. On the specs page the measurements are
  diagram-only; **no bar height appears in text.**
- **V35 — M3 elevation tokens carry no fixed dp/shadow values.** Source:
  Material Design 3, "Elevation" — https://m3.material.io/styles/elevation
  Elevation is measured in dp along the z-axis, but the elevation tokens
  themselves contain no shadows or color — each platform determines the shadow
  and value for each level. Do not change a component's default resting
  elevation. On hover, a FAB rises from level 3 to level 4 and buttons rise by
  one level. Diagram examples on the page (a 1dp vs 8dp surface differing by
  7dp; a 12dp inner / 3dp outer illustration) are illustrations, **not** a
  level-to-dp mapping.

## 10. Unverified — do not state as fact

Each item below was actively looked for on official pages this hour and **not
found stated**. Keep the flag in SKILL.md; design around the absence (use
system components / platform defaults) instead of hardcoding the number.

- **U01 — iOS notification title/body character limits.** Neither the HIG
  "Managing notifications" page nor the actionable-notifications documentation
  states any character limit. (Android's 30/40-character guidance is verified —
  V08 — but do not transfer it to iOS as an Apple rule.)
- **U02 — iOS maximum number of notification actions.** The official page says
  "one or more" buttons and exemplifies two; no maximum is stated. A
  non-official blog claim of "up to four" was seen and must not be cited.
- **U03 — iOS notification grouping mechanism.** No opened official page
  described thread-based grouping or summary formats; only non-official blogs
  and a WWDC18 transcript snippet mentioned them. Android grouping behavior is
  verified (V09); the iOS mechanism is not, from this session's sources.
- **U04 — Android heads-up trigger conditions, exactly.** The snooze behavior
  is verified (V09) and `IMPORTANCE_HIGH` producing a heads-up notification is
  verified (V06), but the full trigger list (fullscreen intent, pre-API-26
  priority + sound/vibration, unlocked-only, auto-dismiss timing) was seen
  only in a search snippet of the "About notifications" page, which was not
  opened. Open https://developer.android.com/develop/ui/compose/notifications
  before claiming the exact conditions.
- **U05 — Live Activity payload size limit (the "4KB" figure).** Seen only in
  non-official snippets; the opened ActivityKit page does not state a byte
  limit. The 8h / +4h / 12h lifetime limits are verified (V16).
- **U06 — Widget Dynamic Type range.** Claims that widget text scales across a
  specific Dynamic Type range (e.g. Large to AX5) appeared only in non-official
  snippets; the opened HIG Widgets page states the 11pt floor (V13) but no
  scaling range.
- **U07 — Reduce Transparency behavior.** Neither the opened HIG Accessibility
  page nor the VoiceOver page mentions it. (Earlier hours verified only that
  Apple's dark-mode guidance says to test with Increase Contrast and Reduce
  Transparency.) The common claim "translucent surfaces become opaque" is
  plausible but was not confirmed on an opened official page this hour; check
  an official Materials page before stating the behavior.
- **U08 — VoiceOver trait enumeration.** The HIG VoiceOver page references
  trait APIs without listing trait names/values (V24). Specific traits
  (button/header/selected etc.) and label-style rules such as "don't include
  the control type in the label" were seen only in non-official snippets and
  in an unopened App Store Connect evaluation-criteria page
  (https://developer.apple.com/help/app-store-connect/manage-app-accessibility/voiceover-evaluation-criteria).
  Open that page before citing trait or label-style specifics. Note the
  equivalent Android rule **is** verified (V26).
- **U09 — iOS tab bar height (49pt) and navigation bar height (44pt).** The
  opened HIG Tab bars page states no iOS height (only tvOS 68pt / 46pt — V33).
  Both numbers remain unconfirmed officially; use the system tab/nav bars and
  safe-area insets rather than hardcoding.
- **U10 — M3 text-field height (56dp).** No m3.material.io text-fields page
  surfaced in official search; the 56dp figure (and a 40dp compact variant)
  appeared only on a non-official mirror. Do not cite the mirror.
- **U11 — M3 navigation bar height (80dp / 64dp).** The opened guidelines and
  specs pages state behavior, breakpoints, and state layers (V34) but the
  height exists only inside spec diagrams, not in extractable text. Both
  candidate values remain unconfirmed.
- **U12 — M3 elevation level-to-dp mapping (e.g. 0/1/3/6/8/12).** The opened
  elevation page explicitly leaves per-level values to each platform (V35);
  its dp figures are diagram illustrations. No official text mapping was
  found.
- **U13 — anthropics/skills `skill-creator` internals on GitHub.** Search
  surfaced only non-official mirrors; nothing was opened on github.com, so
  mirror claims (eval-viewer details, line-count thresholds) are not cited.
  The agentskills.io guidance in V32 is the verified substitute.

Out of scope this hour (not researched, neither verified nor flagged):
WCAG 2.4.12, 3.2.6 Consistent Help, and 3.3.9.

## 11. Skill-ready rules (paste-ready, no URLs)

Each rule: definition, why, values, example. Only verified values appear;
unverified numbers from §10 are deliberately excluded.

### Notifications

- **iOS interruption level** — Declare how urgently a notification may
  interrupt. Why: the level, not the copy, decides whether it breaks Focus or
  the silent switch, and abusing Time Sensitive gets the privilege revoked by
  the user. Values: Passive and Active never override scheduled delivery,
  Focus, or Ring/Silent; Time Sensitive overrides scheduled delivery and Focus
  but not Ring/Silent, and only for events happening now or within 1 hour;
  Critical overrides all three and is for health/safety only. Marketing needs
  explicit permission, is never Time Sensitive, and requires an in-app
  notification settings screen. Example: a delivery arriving in 20 minutes is
  Time Sensitive; a weekly digest is Passive; a sale announcement is Active at
  most, behind explicit opt-in.
- **Android notification channels** — One user-controllable channel per
  notification type, mandatory from Android 8.0 (API 26). Why: after creation
  the app cannot change a channel's importance — the user owns it — so a
  wrong initial importance is permanent. Values: `IMPORTANCE_HIGH` (4) sound +
  heads-up; `IMPORTANCE_DEFAULT` (3) sound; `IMPORTANCE_LOW` (2) silent;
  `IMPORTANCE_MIN` (1) silent, no status-bar icon; `IMPORTANCE_NONE` (0)
  silent, no status bar or shade. Example: chat messages on a HIGH channel,
  order updates on DEFAULT, recommendations on LOW — never one catch-all
  channel.
- **Notification copy and actions (Android numbers; iOS has no official
  limits)** — Write for truncation. Why: titles render on one line even
  expanded, and extra actions crowd out the decision. Values: title ≤30
  characters, key information first, no app name; body ≤40 characters and not
  a repeat of the title; up to 3 actions expanded (media: 3 collapsed, 5–6
  expanded); lock-screen private visibility shows app name/icon plus optional
  non-personal text. Example: title "Order delivered", body "Left at front
  door", actions Track / Rate — not "Your order from ShopApp has been
  delivered to your address".

### Widgets and Live Activities

- **iOS widget sizing** — Design to the family, not the pixel. Why: the same
  widget renders at different point sizes per device and surface, and extra
  large does not exist on iPhone. Values: small/medium/large on iPhone (e.g.
  on a 393×852 screen: 158×158 / 338×158 / 338×354pt; accessory circular
  72×72, rectangular 160×72, inline 234×26); 16pt standard margin (11pt tight);
  type ≥11pt, never rasterized; data-update animation ≤2 seconds; inline
  accessory widget has exactly one tap target. Example: a weather small widget
  shows one temperature; the medium adds hourly rows instead of stretching the
  small layout.
- **Live Activity lifetime** — A glanceable, time-boxed surface, not a widget.
  Why: it cannot fetch network or location data itself and the system kills it
  on schedule. Values: active up to 8 hours, then removed from the Dynamic
  Island; up to 4 more hours on the Lock Screen, 12 hours maximum; must
  support Lock Screen, compact, minimal, expanded, and StandBy presentations;
  updates via the app or push only. Example: a flight activity ends 8 hours
  after start even if the flight is delayed — plan the end state and a
  relevance score when several activities compete.
- **Android widget grid sizing** — Size in cells, verify in dp. Why: launchers
  stretch widgets to whole cells and cell sizes vary by device. Values: from
  Android 12 use `targetCellWidth/Height` (takes precedence) plus min/max
  resize bounds; on a typical 5×4 handset, portrait size ≈ (73n − 16) ×
  (118m − 16) dp and landscape ≈ (142n − 15) × (66m − 15) dp (2×1 portrait =
  130×102dp); the layout must work across the full resize range. Example: a
  3×2 default widget (180×110dp pre-Android-12) resizable 180–530dp wide needs
  responsive layouts with explicit cutoffs, not one stretched layout.

### Accessibility

- **Contrast by size (Apple and Android agree in shape)** — Small text needs
  more contrast than large or bold text. Why: thin, small glyphs disappear
  first at low contrast. Values: Apple — up to 17pt any weight 4.5:1, 18pt any
  weight 3:1, bold any size 3:1, with a higher-contrast scheme for Increase
  Contrast if the default misses. Android — under 18sp, or bold under 14sp,
  4.5:1; everything else 3:1. Example: 13pt gray caption text on white at
  3.2:1 fails on both platforms; darken it or make it bold and larger.
- **Targets and spacing** — The tappable area is bigger than the glyph. Why:
  motor impairments make small, crowded targets unusable, and spacing can
  compensate for size. Values: iOS controls 44×44pt default / 28×28pt minimum,
  ~12pt padding around bezeled elements, ~24pt around non-bezeled visible
  edges; Android targets ≥48×48dp (visible element may be smaller); WCAG 2.2
  floor 24×24 CSS px, where undersized targets pass only if 24px-diameter
  circles centered on them touch nothing else. Example: 20×20px icon buttons
  with 4px gaps pass WCAG via spacing; the same buttons flush together fail —
  and neither meets the 44pt/48dp platform guidance for primary actions.
- **Screen-reader labels** — Name the purpose, not the picture or the widget
  type. Why: the reader already announces the control type and nearby text, so
  repeating them doubles the speech. Values: unique label per element (list
  items reflect their content); type via semantics/role, never inside the
  label ("Submit", not "Submit button" — verified for Android; apply the same
  discipline on iOS); decorative images excluded; meaningful images described
  for what they alone convey; announce content/layout changes; support rotor
  navigation by headings and links on iOS. Example: a photo in a recipe card
  gets no label if the caption names the dish; a chart gets a one-line summary
  of its trend.
- **Text scaling** — Layouts must survive 200% text. Why: large-text users are
  a core accessibility audience on both platforms. Values: iOS — support
  enlargement to at least 200% (140% watchOS) via Dynamic Type; Android 14+ —
  font scaling to 200% on a nonlinear curve (large text grows slower), text
  always in sp, `lineHeight` in sp, never sp for padding (4sp + 20sp may not
  equal 24sp), test at maximum font size. Example: a fixed-height card with a
  two-line title clips at 200% — let the card grow and the title wrap.
- **Focus that survives overlays and dragging alternatives (WCAG 2.2)** —
  Keyboard focus must stay visible and every drag needs a tap path. Why:
  sticky bars and banners routinely bury the focused element, and dragging is
  impossible for many pointer users. Values: focused component never entirely
  hidden by author content (AA; never even partially at AAA) — use scroll
  padding or close overlays on focus loss; focus indicator area ≥ a 2px
  perimeter of the component with ≥3:1 change-of-contrast (AAA; a solid ≥2px
  outline is the simplest pass); all dragging achievable by single pointer
  without dragging — keyboard support alone does not count. Example: a
  sortable list gets up/down buttons; a slider accepts track taps and a
  numeric input beside it.

### Skill maintenance

- **Skill evals, current guidance** — Judge a skill by measured delta, not
  vibes. Why: without a baseline, improvements are indistinguishable from
  model noise. Values: 2–3 realistic cases (real paths/column names) including
  one edge case; run with-skill vs without-skill (or old version) in clean
  context; assertions written after seeing first outputs, graded PASS/FAIL
  with evidence; subjective quality goes to a human-review feedback file, not
  assertions; with few cases judge raw counts and delta, not standard
  deviation; stop when feedback is consistently empty. Example: this skill's
  eval set should include one near-miss prompt that must *not* trigger it and
  one boundary prompt (e.g. a tvOS-only request) alongside typical app-screen
  requests.
