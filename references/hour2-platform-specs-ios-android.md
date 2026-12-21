# Hour 2 — Authoritative platform specs: iOS (Apple HIG) vs Android (Material Design 3)

> Purpose: precise numeric specs a coding agent needs for mobile apps, with
> iOS-vs-Android differences and cross-platform compromise rules.
>
> **Verification rule used in this file**
> - **Verified (opened)** = number was present in the text of an official page
>   opened with `browser.open` in this run. Source URL is given per section.
> - **Unverified** = number is widely reported / appeared in search snippets
>   or secondary sources, but was **not** present in opened official page
>   text in this run. Do not present it to a user as an official quote;
>   re-open the official specs/token page before hard-coding it as "official".
> - **Agent rule / compromise** = a decision rule for cross-platform code.
>   It is not a platform quote.
>
> Official sources only were used for numbers. Secondary search results were
> used only to locate official pages and to flag unverified values.

---

## 1. Master iOS vs Android differences table

| Topic | iOS — Apple HIG | Android — Material Design 3 | Status |
|---|---|---|---|
| Tap / touch target min | **44×44 pt** hit region for a button (60×60 pt visionOS) | **48×48 dp** touch target; pointer target **44×44 dp** | Verified (opened) both |
| Target spacing | No numeric spacing in opened Buttons page | **≥8 dp** between targets in most cases | M3 verified; iOS unverified |
| Default body text | **17 pt** default, **11 pt** minimum (iOS/iPadOS) | Body Large / Medium / Small roles exist; numeric scale see §3 | iOS verified; M3 numbers unverified from opened page |
| Type system | Dynamic Type text styles: Large Title, Title 1–3, Headline, Body, Callout, Subhead, Footnote, Caption 1–2 | 5 roles × 3 sizes = 15 styles: display, headline, title, body, label × large/medium/small | Verified (opened) both, structure only for M3 |
| Line-height guidance | Leading is part of each text style (see xSmall/AX1 tables §3) | ~**1.2×** type size for title/headline/display; ~**1.5×** for body/label | Verified (opened) both |
| Contrast — small text | Dark Mode page: **≥4.5:1** minimum; strive **7:1** for custom colours, esp. small text | **4.5:1** small text | Verified (opened) both |
| Contrast — large text | See unverified WCAG-AA table §10 | **3:1** large text | M3 verified; iOS table unverified from opened page |
| Bottom navigation | Tab bar: navigation, not actions; labels single words where possible; filled SF Symbols preferred; floats above content on Liquid Glass (current HIG) | Navigation bar: **3–5 destinations**, icon + label, one always active, bottom of window | Verified (opened) both |
| Bottom-nav height | 49 pt commonly reported | 80 dp baseline / 64 dp expressive commonly reported | **Unverified** both — not in opened pages |
| Top bar | Navigation bar / toolbar pattern; large title collapses (pattern, no height in opened pages) | Top app bar variants small/center/medium/large commonly reported 64/64/112/152 dp | **Unverified** heights |
| Buttons | 1–2 prominent buttons per view; distinguish preferred choice by **style, not size**; roles Normal/Primary/Cancel/Destructive; never primary+destructive | 5 colour options: elevated, filled, tonal, outlined, text; default height **40 dp**, fully rounded; small-button padding **16 dp** recommended (24 dp no longer recommended); icon **20 dp** | Verified (opened) both |
| Text fields | Use system views for text fields/text views (Dark Mode page) | 2 variants: filled, outlined; state visible at a glance; brief labels/errors | Verified (opened); heights unverified |
| Lists / rows | Inset-grouped vs plain is a system pattern (no row height in opened pages) | Item height **56 / 72 / 88 dp** by tallest element; ≥88 dp or ≥3 lines → top-aligned, else middle-aligned | M3 verified; iOS unverified |
| Dialogs | Alert / action sheet patterns (no measurements in opened pages) | Basic dialog: **28 dp** radius, width **min 280 / max 560 dp**, padding **24 dp**, icon **24 dp**, divider **1 dp** | M3 verified; iOS unverified |
| Sheets | Detents: **large** = fully expanded, **medium** ≈ half of fully expanded; grabber in resizable sheets; swipe to dismiss; Cancel leading / Done trailing | Bottom sheet: full width up to **640 dp** max; top margin **72 dp** (56 dp if width >640 dp, side margins 56 dp); drag-handle padding **22 dp** top/bottom | Verified (opened) both |
| Corner radius | System/concentric rounding; no numeric scale in opened pages | Scale: **0, 4, 8, 12, 16, 20, 28, 32, 48 dp, full** | M3 verified; iOS unverified |
| Elevation / shadow | Materials / Liquid Glass floating chrome (no dp scale in opened pages) | **6 levels: 0, +1, +2, +3, +4, +5**; resting 0 to +3; +4/+5 reserved for hover/dragged; scrim opacity **32%** | Verified (opened) M3 levels; dp mapping unverified |
| Motion easing | Spring-based, gesture-tracking guidance (no numeric curve in opened pages) | Emphasized + Standard easing sets with exact cubic-bezier values §8 | M3 verified; iOS numeric unverified |
| Motion duration | No duration tokens in opened pages | Short **50–200 ms**, medium **250–400 ms**, long **450–600 ms**, extra-long **700–1000 ms** | M3 verified |
| Colour system | Semantic colours adapt to appearance: label / secondary / tertiary / quaternary; system backgrounds base vs elevated in Dark Mode | Colour roles: primary/secondary/tertiary/error + container + on-*; surface + 5 surface-container roles; outline / outline-variant | Verified (opened) both, role names |
| Dark mode | Respect system appearance; avoid app-specific appearance setting; test light + dark + Increase Contrast + Reduce Transparency | Light/dark schemes via colour roles; pair roles as intended | Verified (opened) both |
| App icon | iOS/iPadOS/macOS **1024×1024 px**, square layout, rounded-rectangle after masking; appearances default/dark/clear light/clear dark/tinted light/tinted dark | Adaptive icon / themed icon | iOS verified; Android unverified in this run |
| Back gesture | Swipe back supplementing visible Back button (pattern) | System Back + predictive back (pattern) | **Unverified** numeric/detail in this run |
| Haptics | Impact / notification / selection families (pattern) | Haptic feedback on touch (pattern) | **Unverified** detail in this run |

---

## 2. Tap targets, spacing, margins

### iOS
- **Verified:** "a button needs a hit region of at least **44x44 pt** — in
  visionOS, **60x60 pt**". Always include a press state for a custom button.
  Source: https://developer.apple.com/design/human-interface-guidelines/buttons
- **Unverified:** default control 44×44 pt / minimum control 28×28 pt table,
  and ~12 pt padding around bezelled / ~24 pt around unbezelled elements.
  These appeared in search snippets citing HIG Accessibility, but the
  Accessibility page open returned an error in this run, so they are not
  verified from opened text here.
  Intended source: https://developer.apple.com/design/human-interface-guidelines/accessibility

### Android / M3
- **Verified:** touch targets at least **48×48 dp** (≈9 mm physical;
  recommended touchscreen element size 7–10 mm). A 24×24 dp icon can sit
  inside a 48×48 dp target. Pointer targets minimum **44×44 dp**.
  Note on page: "iOS recommends 44 x 44dp targets."
  Target spacing: **8 dp or more** in most cases.
  Source: https://material.io/foundations/designing/structure
  (Accessibility designing — Material Design 3)

### Spacing / margins / grid
- **Unverified:** M3 4 dp grid, 16 dp compact screen margin, 24 dp larger
  margins, 8 dp spacing steps; iOS 16/20 pt layout margins. Widely reported,
  not present in opened official text in this run. Re-verify on M3 spacing /
  layout and HIG layout pages before quoting as official.

### Agent decision rules
- Cross-platform single codebase: use **48** as the minimum hit area on both
  platforms (satisfies iOS 44 and Android 48). Visual glyph can be 20–24,
  hit area must not shrink with it.
- Keep **≥8** between adjacent targets; use more (agent rule: 12–16) between
  a frequent action and a destructive action.
- Screen margin compromise (agent rule, unverified as official): **16** on
  compact phones, **24** on medium/expanded widths. Spacing scale compromise:
  4, 8, 12, 16, 24, 32, 48 — no off-scale values like 13/18/22 for layout gaps.

---

## 3. Typography

### iOS Dynamic Type
- **Verified:** iOS/iPadOS default text size **17 pt**, minimum **11 pt**
  (custom and system fonts). Avoid light weights (Ultralight/Thin/Light);
  prefer Regular/Medium/Semibold/Bold. Text styles support Dynamic Type and
  larger accessibility sizes. Layout must adapt to all font sizes; keep
  truncation minimal; consider stacked layout at large sizes; meaningful
  icons should scale with font size (SF Symbols do automatically).
  Source: https://developer.apple.com/design/human-interface-guidelines/typography
- **Verified (opened tables):** the opened Typography page contained full
  tables for the smallest standard size and an accessibility size, e.g.
  - xSmall: Large Title 31/38, Title 1 25/31, Title 2 19/24, Title 3 17/22,
    Headline Semibold 14/19, Body 14/19, Callout 13/18, Subhead 12/16,
    Footnote 12/16, Caption 1 11/13, Caption 2 11/13 (size/leading, pt).
  - AX1 (partial in opened text): Large Title 44/52, Title 1 38/46,
    Title 2 34/41, Title 3 31/38, Headline 28/34, Body 28/34, Callout 26/32,
    Subhead 25/31, Footnote 23/29, Caption 1 22/28, Caption 2 20/25.
  - Tracking is size-specific, e.g. 17 pt → **−0.43 pt** (−26/1000 em);
    11 pt → +0.06 pt; 12 pt → 0. In a running app the system font adjusts
    tracking dynamically — do not hard-code tracking in native code.
- **Unverified from opened page:** the default **Large** table commonly
  reported as Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25,
  Headline Semibold 17/22, Body 17/22, Callout 16/21, Subhead 15/20,
  Footnote 13/18, Caption 1 12/16, Caption 2 11/13. It is consistent with the
  verified 17 pt default / 11 pt minimum, but the Large table itself was not
  in the opened text extracted in this run. Mark as unverified until re-opened.
- **Agent rule:** in SwiftUI/UIKit use semantic styles (`.body`, `.headline`,
  `preferredFont(forTextStyle:)`) — never a fixed 17 pt. In cross-platform
  code, map Body→16–17, Headline→17 semibold, Title→20–22, Caption→11–12,
  and test at the largest accessibility size, not only default.

### Android / M3 type scale
- **Verified:** 5 roles (display, headline, title, label, body) × 3 sizes
  (large, medium, small). Display = short important text/numerals, best on
  large screens. Headline = short high-emphasis text on smaller screens.
  Title = medium-emphasis short text. Body = longer passages. Label =
  utilitarian text inside components; buttons use **label large**.
  Line height ≈**1.2×** for title/headline/display, ≈**1.5×** for body/label.
  Use tabular figures where values change (clocks, tables).
  Source: https://m3.material.io/styles/typography/applying-type
- **Unverified from opened M3 page:** the numeric baseline scale commonly
  reported (and shown in Android developer search snippets) —
  displayLarge 57/64, displayMedium 45/52, displaySmall 36/44,
  headlineLarge 32/40, headlineMedium 28/36, headlineSmall 24/32,
  titleLarge 22/28, titleMedium 16/24, titleSmall 14/20,
  bodyLarge 16/24, bodyMedium 14/20, bodySmall 12/16,
  labelLarge 14/20, labelMedium 12/16, labelSmall 11/16 (sp, size/line-height).
  The opened M3 applying-type page did not contain these numbers; verify on
  the M3 typography tokens/specs page or Android developer docs before
  quoting as official.
- **Agent rule:** use `sp` (not dp) for Android text so it respects user font
  scale; in Compose/Flutter use theme text styles, never raw `fontSize`.
  Cross-platform body compromise: **16** with line-height **24** (1.5×);
  secondary body **14/20**; caption/label floor **11–12**, never below 11.

---

## 4. Corner radius, elevation, shadows

### M3 shape — Verified
- Corner radius scale, 10 styles: **None 0 dp, Extra small 4 dp, Small 8 dp,
  Medium 12 dp, Large 16 dp, Large increased 20 dp, Extra large 28 dp,
  Extra large increased 32 dp, Extra extra large 48 dp, Full** (fully rounded).
- Buttons map to **full** by default; remap the token, don't invent a radius.
- Optical roundness: **inner radius = outer radius − padding**
  (example on page: 48 dp − 14 dp = 34 dp). Never use the same radius nested.
- Don't apply large/full corners to information-dense components like cards.
  Source: https://m3.material.io/styles/shape/corner-radius-scale
- **Unverified:** per-component mapping commonly reported (extra-small =
  text fields/menus/snackbars, small = chips, medium = cards, large = FAB,
  extra-large = dialogs/bottom sheets). Dialog 28 dp is verified in §7;
  the rest needs the component specs pages.

### M3 elevation — Verified (levels), unverified (dp mapping)
- **6 levels: 0, +1, +2, +3, +4, +5.** Resting state 0 to +3; +4/+5 reserved
  for user-interacted states such as hover and dragged.
- Depict elevation with tonal difference, shadow, or scrim. By default M3
  surfaces use **tonal difference**. Surface-container roles are **not tied
  to elevation**. Scrim colour role at **32% opacity**.
  Source: https://m3.material.io/styles/elevation/applying-elevation
- **Unverified:** dp mapping commonly reported as level 0=0, 1=1, 2=3, 3=6,
  4=8, 5=12 dp, and tonal tint percentages. Not in opened page text.

### iOS
- **Verified (pattern):** tab bar floats above content on Liquid Glass;
  Dark Mode background colours split into **base** (dimmer, recedes) and
  **elevated** (brighter, advances) sets; prefer system background colours
  so foreground sheets/popovers get elevated treatment automatically.
  Sources: https://developer.apple.com/design/human-interface-guidelines/tab-bars
  and https://developer.apple.com/design/human-interface-guidelines/dark-mode
- **Unverified:** any numeric iOS radius/shadow scale. Agent rule: use system
  materials/components on iOS; in cross-platform custom UI use the M3 shape
  scale above and tonal separation before shadows, especially in dark mode.

---

## 5. Navigation: tab bar vs navigation bar, safe areas, status bar

### iOS tab bar — Verified (pattern)
- Navigation, not actions (actions belong in a toolbar). Keep visible when
  switching sections (modal exception). Avoid overflow/More tab. Don't
  disable or hide tab buttons. Include labels, single words where possible.
  Prefer filled SF Symbols. Badges only for critical information.
  Current HIG: floats above content at the bottom on Liquid Glass; can
  minimise on scroll with an attached accessory; can include a dedicated
  search tab at the trailing end. iPad: tab bar near top, optionally
  converting to sidebar; default customisable list **five or fewer** tabs.
  Source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
- **Unverified:** iPhone tab bar height 49 pt (+ home-indicator safe area),
  navigation bar height 44 pt, status bar / Dynamic Island / home indicator
  heights. None were in opened pages. Agent rule: never hard-code safe-area
  heights — read system insets (`safeAreaInsets`, `WindowInsets`,
  `env(safe-area-inset-*)`) on both platforms.

### Android navigation bar — Verified
- **3–5 destinations**, bottom of window, icon + label, one always active.
  Fewer than 3 → use tabs. More than 5 → tabs for related content or modal
  expanded navigation rail. Fixed positions; don't scroll destinations.
  Vertical items in **compact windows <600 dp**; horizontal items in
  **medium windows 600–839 dp**. Expanded/extra-large → navigation rail.
  Filled icon for active, outlined for inactive (or semibold weight if no
  filled version). Active/inactive icons ≥**3:1** contrast with container.
  Label required, **1–2 words**, don't wrap/truncate/shrink.
  FAB sits above, right-aligned; never cover the nav bar permanently.
  Don't hide nav bar on scroll when a screen reader is active.
  Don't swipe between destinations. Re-selecting active destination scrolls
  to top.
  Source: https://m3.material.io/components/navigation-bar/guidelines
- **Unverified:** navigation bar height (80 dp baseline / 64 dp expressive
  flexible), active indicator size (64×32 dp commonly reported), top app bar
  heights (64/112/152 dp), status/navigation bar insets. Use system insets
  and component defaults; verify heights on M3 specs pages before quoting.

### Agent decision rules
- Same information architecture both platforms: 3–5 top-level destinations,
  icon + 1-word label, preserve each destination's navigation state.
- iOS pattern when: native iOS, Liquid Glass chrome, sidebar-adaptable iPad.
  Android pattern when: native Android, rail at ≥600 dp, FAB for primary
  creation action. Cross-platform: bottom bar on compact, rail/sidebar on
  medium+, never a hamburger as primary navigation on either phone platform.
- Content must scroll under floating/translucent chrome with inset padding
  so the last item is never hidden behind the bar.

---

## 6. Buttons, text fields, lists

### Buttons
- **iOS verified:** 44×44 pt hit region; press state required for custom
  buttons; **one or two prominent buttons per view**; distinguish preferred
  choice by style, not size; roles Normal/Primary/Cancel/Destructive;
  **never assign primary role to a destructive action**; title-style
  capitalisation, start with a verb.
  Source: https://developer.apple.com/design/human-interface-guidelines/buttons
- **M3 verified:** five colour options (elevated, filled, tonal, outlined,
  text); default + toggle variants; round + square shapes (expressive);
  five sizes extra small/small/medium/large/extra large, small is default;
  **default height 40 dp**, fully rounded corners; small-button horizontal
  padding **16 dp** recommended, 24 dp no longer recommended; leading/
  trailing icon standard size **20 dp**; concise sentence-case labels.
  Source: https://m3.material.io/components/buttons
- **Unverified:** M3 expressive size ladder heights (32/40/56/96/136 dp
  commonly reported), iOS button heights/padding per control size.
- **Agent rule:** primary CTA visual height compromise **48–56** for a
  full-width mobile CTA (agent rule), common inline button **40 visual /
  48 hit area**; one filled/prominent button per screen area; destructive
  is red/error role and never the default-focused action.

### Text fields
- **M3 verified:** two variants, **filled** and **outlined**; state (empty,
  populated, error) visible at a glance; labels and error messages brief and
  actionable; commonly in forms and dialogs. Expressive update: fully-round
  shape, active indicator removed, label colour on-surface-variant.
  Source: https://www.material.io/components/text-fields
- **iOS verified:** use system views to draw text fields/text views so text
  adapts to vibrancy/backgrounds.
  Source: https://developer.apple.com/design/human-interface-guidelines/dark-mode
- **Unverified:** field height 56 dp, padding, label/supporting-text sizes,
  iOS field height/radius. Agent rule: min field height **56** compromise,
  label always visible (never placeholder-only), supporting/error text below
  field, error = colour + text + icon (never colour alone), correct
  keyboard type/autofill/IME action, 48 hit area for trailing icon buttons.

### Lists / rows
- **M3 verified:** item height **56, 72, or 88 dp** determined by tallest
  element; middle-aligned normally, **top-aligned if ≥88 dp or ≥3 lines**.
  Order logically, keep items short/scannable, consistent icon/text/action
  format; standard and segmented styles.
  Source: https://m3.material.io/components/lists
- **iOS:** no row-height numbers in opened pages — **unverified** (44 pt
  default row commonly reported). Agent rule: row min height **56**
  compromise for one-line, **72** two-line, **88** three-line; whole row is
  the tap target; swipe actions must also exist as visible/accessible actions.

---

## 7. Dialogs and sheets

### M3 basic dialog — Verified
| Attribute | Value |
|---|---|
| Container shape | **28 dp** corner radius |
| Container width | **min 280 dp, max 560 dp** |
| Container height | dynamic |
| Padding (top/left/right/bottom) | **24 dp** |
| Padding between buttons | **8 dp** |
| Padding title→body | **16 dp** |
| Padding icon→title | **16 dp** |
| Padding body→actions | **24 dp** |
| Icon size | **24 dp** |
| Divider height | **1 dp** |
| Alignment | center with icon, start without icon |
| Colour roles | surface-container-high container, secondary icon, on-surface headline, on-surface-variant supporting text, primary buttons, scrim |

Full-screen dialog: **0 dp** radius, header **56 dp**, bottom action bar
**56 dp**, top/left/right padding **24 dp**, padding between elements **8 dp**,
close icon **24 dp**, divider **1 dp**, max width **560 dp**.
Source: https://m3.material.io/components/dialogs/specs

### M3 bottom sheet — Verified
- Modal = above scrim; standard = no scrim; same specs otherwise.
- Width: full width up to **640 dp** max. Top margin **72 dp**; if window
  width >640 dp, top margin **56 dp** and start/end margins **56 dp**.
- Drag handle center-aligned, padding **22 dp** top/bottom.
- Colour roles: scrim, on-surface-variant (handle), surface-container-low.
  Source: https://m3.material.io/components/bottom-sheets/specs

### iOS sheet — Verified
- Detents: **large** = fully expanded height, **medium** ≈ **half** of fully
  expanded height; custom detents allowed. Large is automatic; adding medium
  enables resting at both; medium-only prevents full expansion.
- Consider medium detent on iPhone for progressive disclosure; compose-type
  sheets may be large-only. Include **grabber** in resizable sheets (also
  works with VoiceOver). **Support swipe to dismiss**; confirm with an action
  sheet if unsaved changes. One sheet at a time from main interface.
  Cancel/Close leading, Done trailing (single-view sheet); pair Done with
  Cancel or Back; avoid showing Cancel+Done+Back together.
  Source: https://developer.apple.com/design/human-interface-guidelines/sheets

### Agent decision rules
- Blocking decision with ≤2 actions → dialog/alert. Scoped task → sheet.
  Complex/multi-step/immersive → full-screen modal.
- Confirm action at trailing edge on Android dialog; Done trailing / Cancel
  leading on iOS sheet. Never trap the user: scrim tap, swipe, Back/Escape,
  and a visible close/cancel must all have defined behaviour (confirm only
  when data would be lost).

---

## 8. Motion: durations, easing, springs

### M3 easing — Verified
Source: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs/

| Token | CSS / Flutter value | Use |
|---|---|---|
| `md.sys.motion.easing.emphasized` | No single cubic-bezier (Android path interpolator `M 0,0 C 0.05,0, 0.133333,0.06, 0.166666,0.4 C 0.208333,0.82, 0.25,1, 1,1`); CSS/iOS fallback = Standard | Most common, expressive M3 |
| `…emphasized.decelerate` | `cubic-bezier(0.05, 0.7, 0.1, 1.0)` | Entering |
| `…emphasized.accelerate` | `cubic-bezier(0.3, 0.0, 0.8, 0.15)` | Exiting |
| `md.sys.motion.easing.standard` | `cubic-bezier(0.2, 0.0, 0, 1.0)` | Simple/small/utility, on-screen movement |
| `…standard.decelerate` | `cubic-bezier(0, 0, 0, 1)` | Entering, utility |
| `…standard.accelerate` | `cubic-bezier(0.3, 0, 1, 1)` | Exiting, utility |

### M3 duration tokens — Verified
| Band | Tokens | Values | Use (per page) |
|---|---|---|---|
| Short | short1–short4 | **50, 100, 150, 200 ms** | Small utility transitions; selection controls 200 ms + Standard |
| Medium | medium1–medium4 | **250, 300, 350, 400 ms** | Medium screen area; FAB→sheet 400 ms + Emphasized |
| Long | long1–long4 | **450, 500, 550, 600 ms** | Large expressive; card→full-screen 500 ms + Emphasized |
| Extra-long | extra-long1–4 | **700, 800, 900, 1000 ms** | Rare, ambient, no user input; carousel auto-advance 1000 ms |

### iOS motion
- **Unverified numeric:** spring duration/bounce values and any duration
  tokens were not in opened HIG pages in this run. Pattern guidance from
  search snippets (spring-based, gesture-tracking, interruptible, tighten
  springs under Reduce Motion) must be re-verified on HIG Motion /
  Accessibility before quoting numbers.
- **Agent rules:** feedback ≤200 ms; menus/sheets/dialogs 250–400 ms;
  full-screen/shared-element 450–600 ms; nothing user-blocking >600 ms.
  Entering = decelerate, exiting = accelerate (shorter than entering),
  on-screen move = standard/emphasized. Gesture-driven motion must track
  the finger 1:1 and inherit release velocity; animations must be
  interruptible and reversible from current state, never restart from zero.

---

## 9. Colour roles

### M3 — Verified
Source: https://m3.material.io/styles/color/roles
- Concepts: **surface** = backgrounds/large low-emphasis areas;
  **primary/secondary/tertiary** = accent emphasis; **container** = fill for
  foreground elements (not text/icons); **on-*** = text/icons on paired
  parent; **variant** = lower-emphasis alternative.
- **Primary:** primary / on-primary / primary-container /
  on-primary-container — FAB, high-emphasis buttons, active states.
- **Secondary:** secondary / on-secondary / secondary-container /
  on-secondary-container — filter chips, tonal buttons, selected nav.
- **Tertiary:** tertiary / on-tertiary / tertiary-container /
  on-tertiary-container — contrasting accents, input fields, badges.
- **Error:** error / on-error / error-container / on-error-container —
  static across dynamic colour, adapts light/dark.
- **Surface:** surface / on-surface / on-surface-variant, plus five
  containers: surface-container-lowest, -low, (default), -high, -highest.
  Common pairing: body = surface, navigation = surface-container. Keep
  region roles consistent across breakpoints.
- **Inverse:** inverse-surface / inverse-on-surface / inverse-primary
  (e.g. snackbar).
- **Outline:** outline = important boundaries (text field outline);
  outline-variant = decorative dividers. Don't use outline for dividers or
  multi-element cards; don't use outline-variant to define target boundaries
  (needs 3:1); outline-variant borders allowed only if inner content meets
  **4.5:1**.
- Colour pairs provide accessible minimum **3:1** contrast by construction;
  improper pairing breaks contrast, especially with dynamic/user-controlled
  contrast. Fixed accent roles (primary-fixed etc.) keep same tone in
  light/dark — add-on roles most products don't need.

### iOS semantic colours — Verified (names/behaviour), unverified (hex)
- **Verified:** semantic colours adapt automatically to appearance
  (e.g. `separator` iOS, label colours primary/secondary/tertiary/
  quaternary). Custom colours need bright + dim variants in a Color Set
  asset; avoid hard-coded non-adapting values. Dark Mode backgrounds:
  base vs elevated sets; prefer system background colours.
  Source: https://developer.apple.com/design/human-interface-guidelines/dark-mode
- **Unverified:** exact hex values for systemBlue/label/systemBackground etc.
  (values changed across iOS versions and were not in opened text). Agent
  rule: reference semantic tokens (`Color(.label)`, `.systemBackground`,
  `MaterialTheme.colorScheme.*`), never copied hex, in native code. In
  cross-platform tokens, define paired light/dark values per role and test
  contrast in both.

### Agent colour mapping (compromise)
| Job | iOS token | M3 role |
|---|---|---|
| Screen background | systemBackground / systemGroupedBackground | surface |
| Card / grouped cell | secondarySystemGroupedBackground | surface-container-low / -container |
| Primary text | label | on-surface |
| Secondary text | secondaryLabel | on-surface-variant |
| Accent / primary action | tint / accentColor | primary + on-primary |
| Soft accent fill | tint at low opacity (agent rule) | primary-container + on-primary-container |
| Destructive / error | systemRed | error / error-container |
| Divider | separator | outline-variant |
| Input boundary | separator / system fill | outline |

---

## 10. Accessibility

- **Contrast verified:** M3 4.5:1 small text, 3:1 large text
  (https://m3.material.io/styles/typography/applying-type). iOS Dark Mode:
  minimum 4.5:1, strive 7:1 for custom colours especially small text
  (https://developer.apple.com/design/human-interface-guidelines/dark-mode).
- **Unverified:** iOS WCAG-AA table (≤17 pt → 4.5:1; 18 pt → 3:1; bold →
  3:1) from HIG Accessibility search snippet; page open failed in this run.
- **Touch verified:** iOS 44×44 pt, Android 48×48 dp, spacing ≥8 dp (M3).
- **Text scaling verified (iOS):** Dynamic Type + larger accessibility
  sizes; adapt layout, minimise truncation, stack at large sizes, scale
  meaningful icons. **Unverified (Android numeric):** 200% font scale
  testing target commonly reported; agent rule: test both platforms at
  maximum text size and at 200% — no clipped fixed-height text containers.
- **Reduced motion:** pattern only in this run, numeric/detail unverified.
  Agent rule: honour Reduce Motion / `prefers-reduced-motion` — replace
  slide/zoom/parallax with fades, remove bounce/overshoot, stop automatic
  repetitive animation, keep direct gesture tracking.
- **Agent rules:** every icon-only control has an accessibility label;
  decorative images excluded from screen reader; focus order = reading
  order; dialogs/sheets trap focus and return it on close; custom gestures
  need a visible/button alternative; state never conveyed by colour alone.

---

## 11. Haptics, gestures, app icons, dark mode

- **Haptics — unverified detail:** no haptic numbers/types in opened pages.
  Agent rule: haptic only to confirm a completed action, selection change,
  or error — never on every tap, never as the only feedback; respect system
  haptic settings.
- **Gestures — pattern, unverified detail:** iOS swipe-back + visible Back
  button, swipe-down sheet dismiss, swipe row actions; Android system Back
  from either edge + predictive back preview. Agent rule: never override
  system edge gestures; keep horizontal carousels/pagers inset from screen
  edges so back gesture wins at the edge; every gesture action also exists
  as a tappable control.
- **App icons — iOS verified:** 1024×1024 px square layout, rounded-rectangle
  after system masking, layered (Icon Composer) or nonlayered bitmap;
  appearances default, dark, clear light, clear dark, tinted light, tinted
  dark; system scales down for Settings/notifications; colour spaces sRGB,
  Gray Gamma 2.2, Display P3; provide unmasked square layers, keep primary
  content centred, keep features consistent across appearances, base dark
  icon on light icon, avoid excessively bright dark icons.
  Source: https://developer.apple.com/design/human-interface-guidelines/app-icons
  **Android adaptive/themed icon: unverified in this run** — verify on
  Android developer docs (foreground/background/monochrome layers, safe zone)
  before quoting sizes.
- **Dark mode — iOS verified:** respect system appearance, avoid app-specific
  appearance setting, look good in both modes including Auto switching while
  running, test with Increase Contrast + Reduce Transparency, semantic
  colours, base/elevated backgrounds, soften white image backgrounds, SF
  Symbols adapt automatically.
  Source: https://developer.apple.com/design/human-interface-guidelines/dark-mode
  **M3 verified:** light/dark schemes through colour roles with intended
  pairings (https://m3.material.io/styles/color/roles).

---

## 12. Agent decision rules — summary

1. **Native iOS:** SwiftUI/UIKit system components, semantic colours, Dynamic
   Type styles, tab bar + navigation stack + sheets with detents, 44 pt hit
   areas, Liquid Glass chrome. Don't port Material FAB/ripple/nav-rail in.
2. **Native Android:** Compose Material 3 theme (colourScheme, typography,
   shapes), navigation bar <600 dp / rail ≥600 dp, FAB for primary creation,
   48 dp targets, predictive back, dynamic colour roles. Don't port iOS
   tab-bar/large-title chrome in unchanged.
3. **Cross-platform (React Native / Flutter / shared design):** one IA,
   platform-adaptive chrome. Compromise tokens: hit area 48, margin 16/24,
   spacing 4/8/12/16/24/32/48, radius scale 4/8/12/16/28/full, body 16/24,
   secondary 14/20, caption 12/16, button 40 visual/48 hit (CTA 48–56),
   list rows 56/72/88, dialog radius 28 padding 24 max-width 560,
   sheet medium ≈50% + large, motion enter `cubic-bezier(0.05,0.7,0.1,1)`
   250–400 ms / exit `cubic-bezier(0.3,0,0.8,0.15)` shorter / move
   `cubic-bezier(0.2,0,0,1)`.
4. **Never hard-code:** safe-area/status-bar heights, semantic colour hex,
   fixed font sizes that ignore Dynamic Type/font scale, shadow-only depth
   in dark mode, placeholder-only labels, colour-only state.
5. **Verify before quoting:** every "Unverified" item above must be checked
   on its official specs/token page in a later hour before it is promoted
   into SKILL.md as an official number.

---

## 13. Sources opened in this run

Apple HIG (developer.apple.com/design/human-interface-guidelines):
- typography, buttons, tab-bars, sheets, app-icons, dark-mode
  (accessibility page open returned an error — its numbers are unverified here)

Material Design 3 (m3.material.io / material.io):
- styles/motion/easing-and-duration/tokens-specs, styles/color/roles,
  styles/shape/corner-radius-scale, styles/typography/applying-type,
  styles/elevation/applying-elevation, components/buttons,
  components/navigation-bar/guidelines, components/dialogs/specs,
  components/lists, components/bottom-sheets/specs,
  material.io/components/text-fields,
  material.io/foundations/designing/structure (accessibility designing)

---

## Hour 3 verification

> Method: `browser.search` + `browser.open` on official sources only
> (developer.apple.com, m3.material.io, developer.android.com), 2026-12-21.
> **VERIFIED** = exact value present in opened official page text (or, where
> noted, official search-result text). **STILL UNVERIFIED** = not present in
> opened official text despite searching/opening the pages listed; do not
> quote as official. Measurements that live only inside M3 diagram images /
> token tables that extract as empty text are counted unverified.

### Summary table

| # | Item | Status | Exact value / finding | Source |
|---|---|---|---|---|
| 1 | iOS tab bar height | STILL UNVERIFIED (iOS) | No iOS height in opened HIG Tab bars / Toolbars pages. The only height on Tab bars page is **tvOS: 68 pt, top edge 46 pt from top** (remote-focus context) — must not be used as iOS value. 49 pt not confirmed officially here. | Tab bars — https://developer.apple.com/design/human-interface-guidelines/tab-bars ; Toolbars — https://developer.apple.com/design/human-interface-guidelines/toolbars |
| 1 | iOS navigation bar height | STILL UNVERIFIED | Toolbars page: iOS navigation-specific toolbar is sometimes called a navigation bar; large title collapses on scroll. No height (44 pt not confirmed). | Toolbars (above) |
| 2 | M3 type scale L/M/S | **VERIFIED** | See table below; matches hour-2 unverified list exactly. | Material Design 3 in Compose — https://developer.android.com/develop/ui/compose/designsystems/material3 |
| 3 | M3 text field height 56 dp, filled/outlined | STILL UNVERIFIED (numeric) | Variants filled (default) / outlined verified on Android docs; `MinHeight`/`MinWidth` properties exist for both defaults objects, but numeric value not in opened/search text. M3 text-fields specs page did not surface in official search results. Keep 56 dp as agent rule only. | Configure text fields — https://developer.android.com/develop/ui/compose/text/user-input?hl=en ; OutlinedTextFieldDefaults / TextFieldDefaults API refs (search text) |
| 4 | M3 elevation dp per level 0–5 | STILL UNVERIFIED (dp mapping) | Verified: six levels 0,+1,+2,+3,+4,+5; resting 0 to +3; +4/+5 hover/dragged; scrim 32%; tokens have no shadows/colour, each platform determines shadows/values per level; FAB hover level 3→4, buttons +1 on hover. The dp-per-level values are only in a diagram image alt-texted "5 elevation levels and their respective dp values" — numbers not in text. Hour-2 mapping 0/1/3/6/8/12 remains unverified. | Elevation — https://m3.material.io/styles/elevation and https://m3.material.io/styles/elevation/applying-elevation |
| 5 | Android adaptive icon | **VERIFIED — with correction** | All layers **108×108 dp**; **safe zone 66×66 dp** (never clipped by OEM mask); logo **≥48×48 dp, ≤66×66 dp**; outer **18 dp** each side reserved for masking/parallax/pulsing. Two colour layers (foreground+background) + optional monochrome. **Correction:** 72×72 dp is the inner masked viewport in the AdaptiveIconDrawable API text, **not** the design safe zone — hour-2/task phrasing "72 dp safe" is wrong; design to 66 dp. | Adaptive icons — https://developer.android.com/develop/ui/compose/system/icon_design_adaptive ; AdaptiveIconDrawable API (search text) |
| 6 | iOS Dynamic Type body / accessibility | **VERIFIED (partial tables)** | Default **17 pt**, minimum **11 pt** (iOS/iPadOS). Opened Typography tables (headings stripped in extraction, order as hour 2): smallest standard Body **14/19**, accessibility table Body **28/34** (Large Title 44/52 … Caption 2 20/25). Enlarge ≥**200%** ideally; Dynamic Type exceeds 200% at **AX3**, body >**300% at AX5**. Default Large table (Body 17/22 etc.) still not present as a labelled table in opened text — remains unverified as a table, though 17 pt default is verified. | Typography — https://developer.apple.com/design/human-interface-guidelines/typography ; Accessibility — https://developer.apple.com/design/human-interface-guidelines/accessibility ; Larger Text evaluation criteria — https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria |
| 7 | M3 bottom navigation bar height | STILL UNVERIFIED | Specs page opened: flexible bar (expressive, shorter) replaces baseline; measurements are diagram-only, no height in text. 80 dp baseline / 64 dp expressive not confirmed. Android NavigationBar API gives no height. | Navigation bar specs — https://m3.material.io/components/navigation-bar/specs |
| 7 | M3 FAB size variants | PARTLY VERIFIED | Baseline extended FAB **verified**: container height **56 dp**, width dynamic **80 dp min**, shape **16 dp** radius, icon **24 dp**, padding **16 dp**, margins **16 dp**; expressive small/medium/large extended exist, baseline not recommended, type label-large→title-medium. FAB types verified (ordinary/small/large/extended + expressive medium). Ordinary/small/large container sizes (56/40/96 commonly reported) **not** in opened M3/Android text; only legacy Material FAB API search text states normal **56 dp** / mini **40 dp** — treat as legacy-API verified, not M3-expressive verified. | Extended FAB specs — https://m3.material.io/components/extended-fab/specs ; Floating action button (Compose) — https://developer.android.com/develop/ui/compose/components/fab |
| 7 | M3 switch dimensions | **VERIFIED** | Track **52×32 dp** (W×H), outline **2 dp**, full shape; handle **16 dp** unselected, **24 dp** selected / with icon, **28 dp** pressed; state layer **40 dp**; target **48 dp**; icon **16 dp** selected+unselected. | Switch specs — https://m3.material.io/components/switch/specs |
| 8 | Apple HIG haptics types | **VERIFIED** | iPhone feedback-generator categories: **notification** (outcome of task/action), **impact** (physical metaphor, snap/collision), **selection** (values changing). Custom: **transient** (brief tap/impulse) + **continuous** (sustained vibration), controlled by **sharpness + intensity**. Rules: use system patterns per documented meaning, consistent causal mapping, complement visual/audio, avoid overuse, prefer short/discrete, make optional, don't disrupt camera/gyro/mic. Standard toggles/sliders/pickers play system haptics automatically. | Playing haptics — https://developer.apple.com/design/human-interface-guidelines/playing-haptics |
| 8 | Apple reduced-motion specifics | **VERIFIED** | When Reduce Motion is on: reduce automatic/repetitive animations incl. zooming, scaling, peripheral motion; tighten springs to reduce bounce; track animations directly with gestures; avoid animating z-axis depth; replace x/y/z transitions with fades; avoid animating into/out of blurs. Caution: fast/blinking can cause dizziness/epileptic episodes. | Accessibility — https://developer.apple.com/design/human-interface-guidelines/accessibility |

### M3 type scale — verified values (size/line-height, Roboto)

Source: "Material Design 3 in Compose", Android Developers (opened).
Title/label styles are Roboto Medium; display/headline/body Roboto regular
as listed on page. Units are sp in Compose usage (page table gives numbers).

| Style | Size/line-height | Style | Size/line-height | Style | Size/line-height |
|---|---|---|---|---|---|
| displayLarge | 57/64 | headlineLarge | 32/40 | titleLarge | 22/28 |
| displayMedium | 45/52 | headlineMedium | 28/36 | titleMedium | 16/24 |
| displaySmall | 36/44 | headlineSmall | 24/32 | titleSmall | 14/20 |
| bodyLarge | 16/24 | labelLarge | 14/20 | | |
| bodyMedium | 14/20 | labelMedium | 12/16 | | |
| bodySmall | 12/16 | labelSmall | 11/16 | | |

### Bonus verifications from opening HIG Accessibility (hour-2 unverified → verified)

- iOS/iPadOS control size: default **44×44 pt**, minimum **28×28 pt**.
- Control padding: about **12 pt** around bezelled elements, about **24 pt**
  around unbezelled elements.
- WCAG AA contrast guidance used by Accessibility Inspector: up to 17 pt →
  **4.5:1**; 18 pt → **3:1**; bold (all sizes) → **3:1**. If not met by
  default, provide higher-contrast scheme under Increase Contrast; check
  light + dark.
- Source: https://developer.apple.com/design/human-interface-guidelines/accessibility

### Corrections to hour-2 content

1. **Adaptive icon safe zone:** any "72 dp safe zone" phrasing is corrected
   to **66×66 dp safe zone** inside 108×108 dp layers (72 dp = inner masked
   viewport per API docs, not the never-clipped design safe zone).
2. No other hour-2 numeric value was proven wrong. M3 type-scale numbers
   matched exactly and are now verified. iOS 49/44 pt bar heights, M3
   80/64 dp nav-bar heights, 56 dp text-field height, and elevation
   0/1/3/6/8/12 dp mapping remain **unverified** — keep flagged, do not
   promote to SKILL.md as official. Note the tvOS 68 pt tab-bar height must
   never be cited as an iOS value.
