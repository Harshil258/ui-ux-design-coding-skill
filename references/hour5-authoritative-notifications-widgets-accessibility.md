# Hour 5 — Authoritative verification: notifications, widgets, accessibility

Researched 2026-12-21, official sources only (Apple HIG/Developer, Android
Developers, Material 3, W3C WCAG, agentskills.io). **Verified** = read on an
official page actually opened (35 fact-groups, V01–V35). **Unverified** =
looked for, not found stated (13 items, U01–U13) — never promote into SKILL.md;
use system components/defaults instead. Evidence, tables, formulas, and URLs
are in the detail files at the end.

## Notifications — iOS

- **Interruption level decides behavior, not copy (V01).** Noncommunication
  notifications declare Passive (view at leisure), Active (default), Time
  Sensitive (immediate attention, e.g. account security, package arrival), or
  Critical (health/safety; extremely rare — government, health, home-security).
  Overrides scheduled delivery / breaks Focus / overrides Ring-Silent:
  Passive No/No/No; Active No/No/No; Time Sensitive Yes/Yes/No; Critical
  Yes/Yes/Yes. Permission is required before any notification; the user can
  silence all (government alerts excepted in some locales). Communication
  notifications are a separate class.
- **Time Sensitive is a one-hour window (V02):** only events now or within an hour.
  System explains it first time, periodically prompts re-evaluation; Watch
  swipe can mute 1 hour or turn it off — abuse loses the privilege. Delivery in
  20 minutes = Time Sensitive; weekly digest = Passive.
- **Marketing (V03):** explicit user permission, never Time Sensitive, and the app
  must provide an in-app notification settings screen. A sale announcement is
  Active at most, behind explicit opt-in.
- **Actionable notifications (V04):** category + actions, registered at launch,
  every registered action handled; tapping an action processes it in the
  background without launching the app. A destructive action gets a different
  highlight; text-input actions show an editable field. No official maximum
  action count or title/body length limit is stated (U01, U02).

## Notifications — Android

- **Channels are mandatory and user-owned (V05).** Targeting Android 8.0
  (API 26)+ requires channels: unique ID + user-visible name + importance, one
  channel per notification type (e.g. per conversation group). After creation
  the app cannot change behaviors or importance — only name and description —
  so a wrong initial importance is permanent. Channel groups organize settings
  (personal vs work); a channel's group is immutable once submitted.
- **Importance 0–4 (V06):** `IMPORTANCE_HIGH` (4) sound + heads-up;
  `IMPORTANCE_DEFAULT` (3) sound; `IMPORTANCE_LOW` (2) no sound;
  `IMPORTANCE_MIN` (1) no sound, not in status bar; `IMPORTANCE_NONE` (0) no
  sound, not in status bar or shade. Pre-API 26 equivalent: `setPriority()`
  with `PRIORITY_*`. Example: chat on HIGH, order updates on DEFAULT,
  recommendations on LOW — never one catch-all channel. (The source page also
  says all notifications appear in drawer/badge regardless of importance;
  treat the NONE row as controlling for status-bar/shade visibility.)
- **Actions (V07):** expanded notification shows **up to three actions** of any
  kind (suggested replies, emphasized pill, standard text); text actions must
  not duplicate tapping the body. Media template: up to 3 collapsed, 5 expanded
  with larger image, 6 expanded with no image. Reply action suits short text;
  longer typing opens the app; messaging notifications stay posted after a
  reply until the conversation pauses.
- **Copy limits — the only official character numbers found (V08).** Title is
  truncated to one line even expanded; a good title doesn't exceed **30
  characters**, most important information first, avoid variables unless a
  number or short, exclude the app name. Content text: avoid exceeding **40
  characters**, never repeat the title. Example: title "Order delivered", body
  "Left at front door", actions Track / Rate — not "Your order from ShopApp has been delivered…".
  Do not transfer these to iOS as an Apple rule (U01).
- **Behavior (V09–V10):** swiping up on a heads-up notification snoozes it (no
  pulses for **one minute**). Grouped notifications: parent summary, expandable
  children without duplicate headers, each understandable alone. Drawer order
  is reverse-chronological adjusted by importance, recent alerts, starred
  people, ongoing activity; dismiss stale notifications; launcher dots from
  Android 8. Lock-screen visibility public / private / secret; private shows
  only app name/icon plus optional non-personal text ("2 new messages").
  Assign a predefined category (call, message, email, event, promo, alarm,
  progress, social, error, transport, system, service, recommendation, status).
- **Permission and anti-patterns (V11):** most apps need consent; Android 13
  (API 33) exempts media-session/call apps. Pre-prompt benefits in dismissible
  contextual UI; if dismissed, skip the system dialog; 13+ allows re-prompting.
  Foreground service: non-dismissible status-bar notification with stop action.
  Progress needs cancel; non-cancelable activities warrant no notification.
  Never notify for cross-promotion/ads (Google Play prohibited), never-opened
  users, no-value return nudges, rating requests, sync status, recoverable
  errors, or holiday greetings. Anatomy: primary content most prominent,
  timestamp smaller above, avatar for people, text-labeled actions on separate
  background; large icon circular for a person, square otherwise, never branding.

## Widgets and Live Activities — iOS

- **Design to the family, not the pixel (V12, V15).** System family: small,
  medium, large, extra large, extra large portrait. On iPhone small appears on
  Home Screen, Today View, StandBy, CarPlay, HomeView; medium/large on Home
  Screen and Today View; extra large is **not** on iPhone (iPad/Mac/Vision
  Pro), extra large portrait Vision Pro only. Accessory: circular, inline,
  rectangular (Lock Screen; Watch complications/Smart Stack), corner Watch
  only; Lock Screen inline above the clock, circular + rectangular below.
  StandBy/CarPlay reuse small scaled up, background removed; StandBy shows two
  side by side. visionOS scales 75–125%. Small is one piece of information;
  larger sizes add layers/actions — never stretch the small layout, and one
  best size beats every size (weather small = one temperature, medium adds rows).
- **Layout numbers (V13):** standard content margin **16pt**, tighter **11pt**
  for grouped content, smaller on Mac desktop, Lock Screen, StandBy;
  coordinate corner radius with `ContainerRelativeShape`. Type **11pt or
  larger**, system font, text styles, SF Symbols; never rasterize text
  (VoiceOver needs real text). Data-update animations run **up to two
  seconds**. Inline accessory widget has **only one tap target**. Buttons and
  toggles act without launching the app; tapping elsewhere must deep-link to
  the exact location shown.
- **Dimensions vary by device (V14):** e.g. on a 393×852 screen small/medium/
  large = 158×158 / 338×158 / 338×354pt, accessory circular 72×72, rectangular
  160×72, inline 234×26. Full table for other iPhone screens is in the detail
  file.
- **Content rules (V15):** dynamic/fresh, but no minute-to-minute or continuous
  real-time data — show last-updated when freshness matters. Meaning never by
  color alone across full-color/accented/vibrant modes; support light/dark,
  tinted/clear, Always-On reduced luminance, StandBy red tint. Gallery:
  realistic preview, placeholder shapes, description starting with an action
  verb (never "This widget shows…"), sizes under one description.
- **Live Activity is time-boxed, not a widget (V16):** active **up to eight
  hours**, then ended and removed from Dynamic Island immediately; Lock Screen
  until removed or **up to four more hours** (**12 maximum**). Support Lock
  Screen/banner, Dynamic Island compact (leading + trailing), minimal (several
  activities, attached/detached), expanded (touch-and-hold), StandBy
  scaled/fullscreen; tapping compact/minimal opens the app. Own sandbox, **no
  network/location**; updates via app (ActivityKit) or APNs; no timeline. Image
  assets must not exceed presentation size or starting may fail; give several
  activities relevance scores. A flight activity ends at 8 hours even if
  delayed — plan the end state.

## App widgets — Android

- **Size in cells, verify in dp (V17).** Android 12 (API 31)+:
  `targetCellWidth`/`targetCellHeight` (cells, take precedence),
  `maxResizeWidth`/`Height` caps, `minWidth`/`Height` and
  `minResizeWidth`/`Height` floors. Prefer responsive layouts (exact: typically
  2 sizes phones, 4 foldables). Many handsets use a 5×4 grid, tablets larger;
  widgets stretch to minimum satisfying cells; cell size/margins vary.
- **Formulas for a typical 5×4 handset (V18):** portrait **(73n − 16) ×
  (118m − 16) dp**, landscape **(142n − 15) × (66m − 15) dp** for n×m cells
  (2×1 portrait = 130×102dp). Use portrait widths for width attributes and
  landscape heights for height attributes, because width is smallest in
  portrait and height smallest in landscape. Full cell-to-dp table is in the
  detail file.
- **Worked examples (V19):** default 3×2 cells, or 180×110dp before Android 12;
  resizable range example 180–530dp wide × 110–450dp high — the layout must
  work across the full min-to-max range, with responsive cutoffs, not one
  stretched layout. To resize down to 1 cell wide `minResizeWidth` ≤ 56dp; to
  1 cell high `minResizeHeight` ≤ 50dp.

## Accessibility — contrast, targets, labels, scaling

- **Contrast by size; Apple and Android agree in shape (V20, V25).** Apple
  (Accessibility Inspector, WCAG AA): text **up to 17pt at any weight needs
  4.5:1**; **18pt at any weight 3:1**; **bold at all sizes 3:1**. If the
  default scheme misses, provide a higher-contrast scheme for Increase
  Contrast and check light and dark; prefer system colors (accessible
  variants). Android: text smaller than **18sp**, or bold smaller than
  **14sp**, needs **4.5:1**; all other text **3:1**. Example: 13pt gray caption
  on white at 3.2:1 fails on both — darken it or make it bold and larger.
  Never convey meaning by color alone (red–green, blue–orange); add shapes or
  icons and let users customize chart colors.
- **Targets and spacing (V21, V26, V30).** iOS controls 44×44pt default,
  28×28pt minimum; about **12pt padding around bezeled elements**, about
  **24pt around visible edges of non-bezeled elements**. Android interactive
  targets at least **48×48dp** (larger is better; Compose Material `Button`,
  `IconButton`, `ListItem` enforce it; custom elements set
  `sizeIn(minWidth = 48.dp, minHeight = 48.dp)`; the visible element may be
  smaller than its target). WCAG 2.2 floor is **24×24 CSS px** (2.5.8 AA);
  undersized targets pass only via spacing (a 24px-diameter circle centered on
  each must touch no other target or circle), an equivalent control, inline
  placement, user-agent control, or essential presentation (e.g. map pins).
  Example: 20×20px icon buttons with 4px gaps pass WCAG via spacing, flush
  together they fail — and neither meets 44pt/48dp platform guidance for
  primary actions. Enhanced 2.5.5 threshold is 44×44. Measurement detail and
  worked examples are in the detail file.
- **Screen-reader labels: purpose, not picture or widget type (V24, V26).**
  Every key element gets a non-visible alternative label; replace generic
  system labels, label custom elements, keep labels updated. Labels are unique
  — list items reflect their content. Control type goes in semantics/role
  (`Role.Button`, `Role.Switch`), never the text ("Submit", not "Submit
  button" — verified Android, same discipline iOS; traits are U08).
  `contentDescription` = purpose/result, not visual details. Meaningful images
  described only for what they convey, not captions; charts get concise
  description + accessible interactions; decorative excluded
  (`hideFromAccessibility` / `contentDescription = null`); plain `Text` needs
  none. Unique screen titles, accurate headings, explicit grouping/order/links
  where visual-only (reading order follows locale); notify VoiceOver of
  changes; rotor by headings/links. Example: recipe photo unlabeled if caption
  names the dish; chart gets a one-line trend summary.
- **Layouts must survive 200% text (V22, V27).** iOS: enlargement to **at least
  200%** (140% watchOS) via Dynamic Type or custom UI; default/minimum type
  17/11pt on iOS/iPadOS; thin weights need larger sizes. Android 14+: font
  scaling **up to 200%** on a nonlinear curve (large text grows slower,
  preserving hierarchy); always specify text in sp, define `lineHeight` in sp,
  test at maximum font size; never use sp for padding or assume implicit
  padding (4sp + 20sp may not equal 24sp). Example: a fixed-height card with a
  two-line title clips at 200% — let the card grow and the title wrap.
- **Motion, gestures, timing (V23).** Reduce Motion: cut automatic/repetitive
  animation (zoom, scale, peripheral), tighter springs, direct gesture
  tracking, no z-depth, fades instead of x/y/z, no blur animation. Simple
  gestures plus a non-gesture alternative (swipe-to-delete + Delete button);
  Voice Control labels; Siri/Shortcuts. Minimize auto-dismissal, prefer
  explicit. Assistive Access: core only, one interaction per screen, **confirm
  twice** before hard-to-recover actions. Audio paired with haptics/visual
  cues; captions, audio descriptions, transcripts.

## Accessibility — WCAG 2.2 additions

- **2.4.11 Focus Not Obscured (Minimum), AA (V28):** author-created content
  must not hide the keyboard-focused component **entirely**; partial obscuring
  is allowed at AA, prohibited at AAA (2.4.12). Culprits: sticky headers/
  footers, non-modal dialogs, a cookie banner covering the component. Fixes:
  scroll padding, make the overlay modal, close it when focus leaves. The
  criterion evaluates the component, not the indicator; user-movable content
  counts at its initial position; user-opened content is excepted if it can be
  revealed without advancing focus (Esc, scrolling).
- **2.5.7 Dragging Movements, AA (V29):** everything done by dragging must also
  be achievable with a single pointer **without dragging**, unless dragging is
  essential or user-agent determined. Keyboard equivalence alone does not
  satisfy it — alternatives must be clickable/tappable: slider track tap or a
  text input beside it, up/down buttons for a sortable list, pan buttons on a
  map, previous/next on a carousel, tap-to-start/tap-to-end selection. A
  path-based swipe/flick alone is not a valid alternative.
- **2.4.13 Focus Appearance, AAA (V31):** indicator area at least a **2 CSS px
  thick perimeter** of the unfocused component, and **≥3:1 contrast between
  the same pixels** focused vs unfocused. A solid outline ≥2px is the simplest
  pass; an inset indicator must be thicker (2px inset fails, 3px passes).
  Shadow/glow outside the component does not count. Perimeter formulas and
  examples are in the detail file.

## Tab bars, M3 navigation bar, M3 elevation

- **Tab bars (V33):** no iOS tab-bar height is stated officially (U09). tvOS tab
  bar is **68pt tall**, top edge **46pt from the top**, neither changeable.
  Current tab bar is a floating Liquid Glass element that can minimize on
  scroll with an accessory view; dedicated search tab at the trailing end;
  iPadOS top tab bar can convert to a sidebar; keep the default set to **5 or
  fewer tabs**; badges are a red oval with white number or exclamation mark;
  single-word labels; filled SF Symbols.
- **M3 navigation bar (V34):** 3–5 destinations; vertical layout below 600dp
  width, horizontal at 600–839dp; labels required, 1–2 words; icon contrast at
  least 3:1; do not hide on scroll while a screen reader is active; FAB sits
  above the bar; re-selecting the current destination scrolls to top. Flexible
  variant is shorter than baseline, and baseline is no longer recommended.
  State-layer opacities: hovered **8%**, focused **10%**, pressed **10%**. No
  bar height appears in extractable text (U11).
- **M3 elevation (V35):** measured in dp on the z-axis, but tokens contain no
  shadows or color — each platform determines shadow and value per level. Do
  not change a component's default resting elevation; on hover a FAB rises
  level 3→4 and buttons rise one level. Diagram dp figures are illustrations,
  not a level-to-dp mapping (U12).

## Skill evals (V32)

Most agentskills.io evaluating guidance already matches hour2/hour4 (2–3 cases,
with/without baselines, clean context, PASS/FAIL with evidence, triggering,
progressive disclosure). New nuances: at least one edge-case prompt; realistic
context (real paths/column names); a human-review feedback file
(`feedback.json`) beside assertions; subjective quality to human review, not
assertions; standard deviation only across multiple runs (2–3 cases: raw counts
and delta); stop when feedback is consistently empty; `skill-creator` automates
it. Example: one near-miss non-trigger prompt, one tvOS-only boundary prompt,
plus typical app-screen requests.

## Unverified — do not state as fact

U09–U12 are the four long-flagged specs. Detail and the next official page
to open for each are in the unverified detail file.

- **U01** iOS notification title/body character limits — none stated; do not
  transfer Android's 30/40 to iOS.
- **U02** iOS maximum notification actions — "one or more", example of two; a
  blog claim of "up to four" must not be cited.
- **U03** iOS notification grouping mechanism (thread/summary) — not on opened
  official pages; Android grouping (V09) is verified, iOS is not.
- **U04** Android heads-up trigger conditions, exactly — snooze and
  `IMPORTANCE_HIGH` heads-up are verified; the full trigger list was only in a
  search snippet of an unopened page.
- **U05** Live Activity payload size limit ("4KB") — non-official snippets
  only; the 8h/+4h/12h lifetimes are verified.
- **U06** Widget Dynamic Type scaling range (e.g. Large to AX5) — non-official
  only; the 11pt floor is verified.
- **U07** Reduce Transparency behavior ("translucent becomes opaque") — not
  confirmed on an opened official page; earlier hours verified only testing
  with it.
- **U08** VoiceOver trait enumeration and label-style specifics — HIG references
  trait APIs without listing names/values; the Android equivalent rule is
  verified (V26).
- **U09** iOS tab bar height (49pt) and navigation bar height (44pt) — use
  system bars and safe-area insets, do not hardcode.
- **U10** M3 text-field height (56dp, 40dp compact) — only on a non-official
  mirror; do not cite it.
- **U11** M3 navigation bar height (80dp / 64dp) — exists only inside spec
  diagrams, not extractable text.
- **U12** M3 elevation level-to-dp mapping (e.g. 0/1/3/6/8/12) — platform
  determines values; no official text mapping.
- **U13** anthropics/skills `skill-creator` internals on GitHub — only
  non-official mirrors surfaced; agentskills.io guidance (V32) is the verified
  substitute.

Not researched (neither verified nor flagged): WCAG 2.4.12, 3.2.6, 3.3.9.

## Detail Files

- `references/hour5-authoritative-evidence-notifications-widgets.md` — V01–V19,
  V33–V35 in full with URLs, widget dimension and cell-to-dp tables, API names;
  open with `muse.read` to quote a number, check a source, or size a widget.
- `references/hour5-authoritative-evidence-accessibility-wcag.md` — V20–V32 in
  full with URLs, other-platform sizes, WCAG measurement/formulas, covered
  skill-eval guidance; open with `muse.read` to apply WCAG tests precisely.
- `references/hour5-authoritative-unverified-and-sources.md` — U01–U13 in full:
  what was checked and the next official page per item; open with `muse.read`
  before quoting any flagged number or retrying a flagged spec.
