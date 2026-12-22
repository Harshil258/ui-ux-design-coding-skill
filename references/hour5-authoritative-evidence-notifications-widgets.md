# Hour 5 authoritative evidence — notifications and widgets (detail)

Verified fact-groups V01–V19 and adjacent V33–V35, researched 2026-12-21 from official pages actually opened. The main reference `hour5-authoritative-notifications-widgets-accessibility.md` carries the distilled rules; open this file for full evidence, dimension tables, API names, and source URLs. Paraphrased unless marked **Exact:**.

## iOS notifications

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

## Android notifications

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

## iOS widgets and Live Activities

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

## Android app widgets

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

## Tab bars, M3 navigation bar, M3 elevation

Neighboring verified facts from the pages checked for the still-unverified
specs U09–U12:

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
