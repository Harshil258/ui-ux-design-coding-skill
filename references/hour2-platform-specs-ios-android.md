# Platform specs: iOS (HIG) vs Android (Material 3)

Numeric mobile specs and cross-platform compromise rules, checked against
official pages 2026-12-21. **Verified** = in opened official page text
(HIG, m3.material.io, developer.android.com), source per section.
**Unverified** = snippets/diagrams only — never quote or promote into SKILL.md
as official; re-open the official page first. **Agent rule** = compromise
decision, not a platform quote.

## Compromise tokens (agent rules)

- **Native iOS:** system components, semantic colours, Dynamic Type, tab bar
  + navigation stack + detent sheets, 44 pt hits, Liquid Glass. No Material
  FAB/ripple/nav-rail. **Native Android:** Compose M3 theme, nav bar <600 dp /
  rail ≥600 dp, FAB for creation, 48 dp targets, predictive back, dynamic
  colour. No iOS tab-bar/large-title chrome unchanged.
- **Cross-platform (Flutter/React Native/shared):** one IA, adaptive chrome.
  Hit area **48**, margin **16** compact / **24** medium+, spacing
  **4/8/12/16/24/32/48** (no 13/18/22 layout gaps), radius
  **4/8/12/16/28/full**, body **16/24**, secondary **14/20**, caption
  **12/16**, button **40 visual / 48 hit** (full-width CTA **48–56**), list
  rows **56/72/88**, dialog radius **28**, padding **24**, max-width **560**,
  sheet medium ≈50% + large, motion enter `cubic-bezier(0.05,0.7,0.1,1)`
  250–400 ms / exit `cubic-bezier(0.3,0,0.8,0.15)` shorter / move
  `cubic-bezier(0.2,0,0,1)`.
- **Never hard-code:** safe-area/status-bar heights (read `safeAreaInsets`,
  `WindowInsets`, `env(safe-area-inset-*)`), semantic colour hex, fixed font
  sizes that ignore Dynamic Type/font scale, shadow-only depth in dark mode,
  placeholder-only labels, colour-only state.

## Tap targets, spacing

- iOS verified: button hit region at least **44×44 pt** (visionOS 60×60 pt);
  custom buttons always include a press state. Control size default
  **44×44 pt**, minimum **28×28 pt**; padding about **12 pt** around bezelled
  elements, about **24 pt** around unbezelled elements.
  Sources: developer.apple.com/design/human-interface-guidelines/buttons and
  …/accessibility
- Android/M3 verified: touch targets at least **48×48 dp** (≈9 mm; recommended
  touchscreen element 7–10 mm); a 24×24 dp icon can sit inside a 48 dp target;
  pointer targets minimum **44×44 dp**; spacing **≥8 dp** between targets in
  most cases. Source: material.io/foundations/designing/structure
- Unverified: M3 4 dp grid, 16 dp compact / 24 dp larger screen margins, 8 dp
  spacing steps; iOS 16/20 pt layout margins.
- Agent rule: minimum hit area **48** on both platforms (visual glyph 20–24,
  hit area must not shrink with it); ≥8 between adjacent targets, 12–16
  between a frequent and a destructive action.

## Typography

iOS verified: default text **17 pt**, minimum **11 pt** (iOS/iPadOS). Text
styles (Large Title, Title 1–3, Headline, Body, Callout, Subhead, Footnote,
Caption 1–2) support Dynamic Type and larger accessibility sizes; enlarge
≥**200%** ideally — Dynamic Type exceeds 200% at AX3, body >300% at AX5.
Adapt layout to all sizes, keep truncation minimal, stack at large sizes,
scale meaningful icons with font size (SF Symbols do automatically). Avoid
Ultralight/Thin/Light weights; prefer Regular/Medium/Semibold/Bold. Leading
is part of each style. Full xSmall/AX1 tables and tracking values are in the
detail file; the commonly reported default Large table (Body 17/22 etc.) is
unverified as a labelled table. Agent rule: use semantic styles (`.body`,
`.headline`, `preferredFont(forTextStyle:)`) — never fixed 17 pt; cross-platform
map Body→16–17, Headline→17 semibold, Title→20–22, Caption→11–12, and test at
the largest accessibility size. Source: …/human-interface-guidelines/typography

M3 verified: 5 roles × 3 sizes (display, headline, title, body, label ×
large/medium/small). Display = short important text/numerals, best on large
screens; headline = short high-emphasis on smaller screens; title =
medium-emphasis short text; body = longer passages; label = utilitarian text
in components, buttons use **label large**. Line height ≈**1.2×** for
title/headline/display, ≈**1.5×** for body/label. Use tabular figures where
values change (clocks, tables). Source: m3.material.io/styles/typography/applying-type

M3 type scale verified (size/line-height, sp; title/label Roboto Medium,
display/headline/body Roboto Regular). Source:
developer.android.com/develop/ui/compose/designsystems/material3

| display | headline | title | body | label |
|---|---|---|---|---|
| 57/64, 45/52, 36/44 | 32/40, 28/36, 24/32 | 22/28, 16/24, 14/20 | 16/24, 14/20, 12/16 | 14/20, 12/16, 11/16 |

Agent rule: `sp` not dp for Android text; theme text styles, never raw
`fontSize`; caption/label floor 11–12, never below 11.

## Corner radius, elevation, shadows

- M3 shape verified: **0, 4, 8, 12, 16, 20, 28, 32, 48, full** dp (none→extra
  extra large). Buttons map to full — remap the token, don't invent a radius.
  **Inner radius = outer radius − padding** (48 − 14 = 34); never the same
  radius nested; no large/full corners on dense components like cards
  (m3.material.io/styles/shape/corner-radius-scale). Per-component mapping
  (xs = fields/menus/snackbars, s = chips, m = cards, l = FAB, xl =
  dialogs/sheets) is unverified except dialog 28 dp.
- M3 elevation verified: **6 levels 0, +1, +2, +3, +4, +5**; resting 0 to +3,
  +4/+5 reserved for hover/dragged (FAB hover 3→4, buttons +1 on hover).
  Depict with tonal difference (default), shadow, or scrim; scrim at **32%**
  opacity. Surface-container roles are not tied to elevation; tokens carry no
  shadows/colour — each platform determines values per level.
  Source: m3.material.io/styles/elevation/applying-elevation. The dp mapping
  0/1/3/6/8/12 and tonal percentages are unverified (diagram-only).
- iOS verified (pattern): system/concentric rounding; tab bar floats on Liquid
  Glass; Dark
  Mode backgrounds split into **base** (dimmer, recedes) and **elevated**
  (brighter, advances) — prefer system background colours so sheets/popovers
  get elevated treatment automatically. No numeric iOS radius/shadow scale was
  verified. Agent rule: system materials on iOS; cross-platform use the M3
  shape scale and tonal separation before shadows, especially in dark mode.

## Navigation

iOS tab bar verified (pattern): navigation, not actions (toolbar); keep
visible switching sections (modal exception); no overflow/More tab; don't
disable/hide tab buttons; single-word labels; filled SF Symbols; badges only
for critical information. Floats above content on Liquid Glass, can minimise
on scroll with an accessory, optional trailing search tab. iPad: near top,
optionally sidebar, default customisable list ≤5 tabs (…/tab-bars).
iPhone tab-bar height (49 pt commonly reported), navigation-bar height
(44 pt), and status bar / Dynamic Island / home-indicator heights are
unverified. The only height on the Tab bars page is **tvOS 68 pt** (top edge
46 pt from top) — never cite it as an iOS value. Large title collapses on
scroll (…/toolbars).

Android navigation bar verified: **3–5 destinations**, bottom, icon + label,
one always active; <3 → tabs, >5 → tabs or modal expanded rail. Fixed, don't
scroll destinations. Vertical items compact **<600 dp**, horizontal medium
**600–839 dp**, rail expanded+. Filled icon active / outlined inactive
(semibold fallback); icons ≥**3:1** vs container. Label 1–2 words, no
wrap/truncate/shrink. FAB above right, never permanently covering the bar.
Don't hide on scroll with a screen reader active; don't swipe between
destinations; re-selecting active scrolls to top
(m3.material.io/components/navigation-bar/guidelines).
Bar height (80 dp baseline / 64 dp expressive; flexible expressive bar
replaces baseline, measurements diagram-only), active indicator 64×32 dp, top
app bar small/center/medium/large heights 64/64/112/152 dp, and insets unverified — use
component defaults and system insets.

Agent rule: same IA, 3–5 destinations, icon + 1-word label, preserve each
destination's state; bottom bar compact, rail/sidebar medium+, never a
hamburger as primary phone navigation; inset content under floating chrome
so the last item is never hidden.

## Buttons, text fields, lists, switch, FAB

- Buttons: iOS verified — **1–2 prominent per view**, distinguish the
  preferred choice by style not size, roles Normal/Primary/Cancel/Destructive,
  **never primary + destructive**, title-style capitalisation starting with a
  verb (…/buttons). M3 verified — five colour options (elevated, filled,
  tonal, outlined, text), default + toggle, round + square (expressive), five
  sizes extra small–extra large with small default, default height **40 dp**
  fully rounded, small-button horizontal padding **16 dp** recommended
  (24 dp no longer), icon **20 dp**, concise sentence-case labels
  (m3.material.io/components/buttons). Expressive size ladder 32/40/56/96/136 dp
  and iOS per-size button heights/padding are unverified. Agent rule: one
  filled/prominent button per screen area; destructive is red/error role and
  never the default-focused action.
- Text fields: M3 verified — **filled** (default) and **outlined** variants;
  state (empty, populated, error) visible at a glance; brief, actionable
  labels/errors; expressive update has fully-round shape, active indicator
  removed, label colour on-surface-variant; common in forms/dialogs
  (material.io/components/text-fields).
  iOS verified — use system text field/text view so text adapts to
  vibrancy/backgrounds (…/dark-mode). Field height **56 dp**, padding,
  label/supporting sizes, and iOS field height/radius are unverified
  (`MinHeight`/`MinWidth` properties exist; no numeric value in opened text).
  Agent rule: min height 56, label always visible (never placeholder-only),
  supporting/error text below, error = colour + text + icon, correct keyboard
  type/autofill/IME action, 48 hit area for trailing icon buttons.
- Lists: M3 verified — item height **56 / 72 / 88 dp** by tallest element;
  middle-aligned normally, **top-aligned if ≥88 dp or ≥3 lines**; logical
  order, short/scannable, consistent icon/text/action format; standard and
  segmented styles (m3.material.io/components/lists). iOS inset-grouped vs
  plain is a system pattern; row height (44 pt
  commonly reported) unverified. Agent rule: 56 one-line / 72 two-line / 88
  three-line, whole row is the tap target, swipe actions also exist as
  visible/accessible actions.
- Switch verified: track **52×32 dp**, outline 2 dp, full shape; handle
  **16 dp** unselected, **24 dp** selected/with icon, **28 dp** pressed; state
  layer 40 dp; target 48 dp; icon 16 dp (m3.material.io/components/switch/specs).
- FAB partly verified: baseline extended FAB height **56 dp**, width dynamic
  **80 dp min**, radius 16 dp, icon 24 dp, padding 16 dp, margins 16 dp;
  expressive small/medium/large extended exist, baseline not recommended, type
  label-large→title-medium. Types: ordinary/small/large/extended + expressive
  medium. Ordinary/small/large container sizes (56/40/96 commonly reported)
  are unverified for M3 — only legacy Material API text states normal 56 dp /
  mini 40 dp (m3.material.io/components/extended-fab/specs).

## Dialogs and sheets

M3 basic dialog verified: radius **28 dp**, width **min 280 / max 560 dp**,
dynamic height, padding **24 dp**, 8 dp between buttons, 16 dp title→body and
icon→title, 24 dp body→actions, icon **24 dp**, divider **1 dp**; centred with
icon, start-aligned without; roles surface-container-high container, secondary
icon, on-surface headline, on-surface-variant supporting text, primary
buttons, scrim. Full-screen dialog specs are in the detail file.
Source: m3.material.io/components/dialogs/specs

M3 bottom sheet verified: modal above scrim, standard no scrim, same specs
otherwise; full width up to **640 dp** max; top margin **72 dp** (window
>640 dp: top margin 56 dp, side margins 56 dp); drag handle centre-aligned,
padding **22 dp** top/bottom; roles scrim, on-surface-variant handle,
surface-container-low. Source: m3.material.io/components/bottom-sheets/specs

iOS sheet verified: detents **large** = fully expanded, **medium** ≈ half of
fully expanded, custom allowed; large is automatic, adding medium enables
resting at both, medium-only prevents full expansion. Consider medium on
iPhone for progressive disclosure; compose-type sheets may be large-only.
Grabber in resizable sheets (also works with VoiceOver); support swipe to
dismiss, confirming with an action sheet if unsaved changes; one sheet at a
time from the main interface; Cancel/Close leading, Done trailing, pair Done
with Cancel or Back, avoid Cancel+Done+Back together.
Source: …/human-interface-guidelines/sheets

Agent rule: blocking decision with ≤2 actions → dialog/alert; scoped task →
sheet; complex/multi-step/immersive → full-screen modal. Confirm at trailing
edge on Android dialog; Done trailing / Cancel leading on iOS sheet. Never
trap the user: scrim tap, swipe, Back/Escape, and a visible close/cancel all
have defined behaviour (confirm only when data would be lost).

## Motion

M3 easing verified (m3.material.io/styles/motion/easing-and-duration/tokens-specs):
emphasized has no single cubic-bezier (Android path
`M 0,0 C 0.05,0, 0.133333,0.06, 0.166666,0.4 C 0.208333,0.82, 0.25,1, 1,1`;
CSS/iOS fallback = standard) for most expressive motion;
emphasized-decelerate `cubic-bezier(0.05, 0.7, 0.1, 1.0)` entering;
emphasized-accelerate `cubic-bezier(0.3, 0.0, 0.8, 0.15)` exiting;
standard `cubic-bezier(0.2, 0.0, 0, 1.0)` simple/utility/on-screen;
standard-decelerate `cubic-bezier(0, 0, 0, 1)`; standard-accelerate
`cubic-bezier(0.3, 0, 1, 1)`.

M3 durations verified: short **50/100/150/200 ms** (small utility; selection
controls 200 + standard), medium **250/300/350/400 ms** (medium area; FAB→sheet
400 + emphasized), long **450/500/550/600 ms** (large expressive; card→full-screen
500 + emphasized), extra-long **700/800/900/1000 ms** (rare, ambient, no user
input; carousel auto-advance 1000).

iOS spring numbers unverified (pattern: spring-based, gesture-tracking,
interruptible). Agent rule: feedback ≤200 ms; menus/sheets/dialogs 250–400;
full-screen/shared-element 450–600; nothing blocking >600; enter decelerate,
exit accelerate (shorter), move standard/emphasized; gestures track 1:1,
inherit release velocity, interruptible/reversible from current state.

## Colour roles

M3 verified (m3.material.io/styles/color/roles): **primary/secondary/tertiary**
accent emphasis (primary: FAB, high-emphasis buttons, active states;
secondary: chips, tonal buttons, selected nav; tertiary: contrasting accents,
inputs, badges), **error** static across dynamic colour, each with container
(fill for foreground elements, not text/icons) and on-* (text/icons on the
paired parent) roles. **Surface**/on-surface/on-surface-variant plus five
surface-container roles (lowest→highest); body = surface, navigation =
surface-container, consistent across breakpoints. **Outline** = important
boundaries; **outline-variant** = decorative dividers only (never target
boundaries, which need 3:1; borders only if inner content meets 4.5:1).
Correct pairs give ≥**3:1** by construction; improper pairing breaks contrast.
iOS verified: semantic colours adapt to appearance (label/secondary/tertiary/
quaternary, separator, base vs elevated backgrounds); custom colours need
bright + dim Color Set variants; system hex values are unverified and change
across versions. Agent rule: semantic tokens only (`Color(.label)`,
`.systemBackground`, `MaterialTheme.colorScheme.*`), never copied hex;
cross-platform define paired light/dark values per role and test both. Full
role list and the iOS↔M3 mapping table are in the detail file.

## Accessibility, haptics, gestures

- Contrast verified: M3 **4.5:1** small text, **3:1** large text. iOS Dark
  Mode minimum 4.5:1, strive **7:1** for custom colours especially small text.
  HIG Accessibility WCAG AA guidance: up to 17 pt → 4.5:1, 18 pt → 3:1, bold
  (all sizes) → 3:1; if not met by default, provide a higher-contrast scheme
  under Increase Contrast; check light + dark (…/accessibility).
- Text scaling: iOS Dynamic Type as above. Android 200% font-scale testing
  target is unverified; agent rule: test both platforms at maximum text size
  and at 200%, no clipped fixed-height text containers.
- Reduce Motion verified (iOS): reduce automatic/repetitive animations
  including zooming, scaling, peripheral motion; tighten springs to reduce
  bounce; track animations directly with gestures; avoid animating z-axis
  depth; replace x/y/z transitions with fades; avoid animating into/out of
  blurs. Fast/blinking motion can cause dizziness/epileptic episodes. Agent
  rule: honour Reduce Motion / `prefers-reduced-motion` — fades instead of
  slide/zoom/parallax, no bounce/overshoot, stop automatic repetitive
  animation, keep direct gesture tracking.
- Agent rules: every icon-only control has an accessibility label; decorative
  images excluded from screen reader; focus order = reading order;
  dialogs/sheets trap focus and return it on close; custom gestures need a
  visible/button alternative; state never conveyed by colour alone.
- Haptics verified (…/playing-haptics): **notification** (outcome), **impact**
  (physical metaphor), **selection** (values changing); custom transient +
  continuous via sharpness + intensity; system toggles/sliders/pickers play
  haptics automatically. Agent rule: confirm a completed action, selection
  change, or error only — never every tap, never the only feedback; respect
  system settings. Full rules in the detail file.
- Gestures (pattern; detail unverified): iOS swipe-back supplementing a visible
  Back button, swipe-down sheet dismiss, swipe row actions; Android system
  Back from either edge + predictive back preview. Agent rule: never override
  system edge gestures; inset horizontal carousels/pagers from screen edges so
  the back gesture wins at the edge; every gesture action also exists as a
  tappable control.

## App icons and dark mode

- iOS/iPadOS/macOS icon verified: **1024×1024 px** square, rounded-rectangle after masking,
  appearances default/dark/clear/tinted (light + dark); unmasked centred
  layers, dark icon based on light, not excessively bright (…/app-icons).
- Android adaptive icon verified: layers **108×108 dp**, **safe zone
  66×66 dp** (never clipped), logo ≥48×48 and ≤66×66 dp, outer 18 dp reserved
  for masking/parallax. **72 dp is the inner masked viewport, not the safe
  zone — design to 66 dp** (developer.android.com/…/icon_design_adaptive).
- Dark mode verified: iOS respect system appearance, no app-specific setting,
  test both modes + Auto switching + Increase Contrast + Reduce Transparency,
  semantic colours, base/elevated backgrounds (…/dark-mode); M3 light/dark
  schemes via colour-role pairings. Detail file has the full icon/dark lists.

## Unverified — do not quote as official

Every unverified value above is flagged inline where it appears; re-check it
on the official specs/token page before quoting it or promoting it into
SKILL.md as official. Diagram-only M3 measurements count as unverified until
their numbers appear in official text. Also unverified: iOS alert/action-sheet
measurements and Android haptic detail beyond the patterns above.

## Detail Files

- `references/platform-specs-ios-android-detail.md` — iOS Dynamic Type
  xSmall/AX1 tables, the unverified Large table, tracking, M3 full-screen
  dialog specs, full colour-role list + iOS↔M3 mapping, haptics rules, full
  app-icon/dark-mode lists, and official sources opened 2026-12-21. Open it
  with `muse.read` when implementing any of those or re-verifying a number.
