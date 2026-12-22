# Platform specs detail — type tables, colour, haptics, icons, sources

Detail for `hour2-platform-specs-ios-android.md`: iOS Dynamic Type tables and
tracking, M3 full-screen dialog, full colour roles and iOS↔M3 mapping,
haptics rules, app-icon/dark-mode detail, and official sources. Open when
implementing any of those or re-verifying a number against its official page. Verification status is as checked 2026-12-21: **Verified**
= present in opened official page text; **Unverified** = widely reported but
not in opened official text — do not quote as official.

## iOS Dynamic Type tables (size/leading, pt)

Source: https://developer.apple.com/design/human-interface-guidelines/typography

Verified — xSmall (smallest standard size in opened text):
Large Title 31/38, Title 1 25/31, Title 2 19/24, Title 3 17/22,
Headline Semibold 14/19, Body 14/19, Callout 13/18, Subhead 12/16,
Footnote 12/16, Caption 1 11/13, Caption 2 11/13.

Verified — AX1 accessibility size (partial in opened text):
Large Title 44/52, Title 1 38/46, Title 2 34/41, Title 3 31/38,
Headline 28/34, Body 28/34, Callout 26/32, Subhead 25/31,
Footnote 23/29, Caption 1 22/28, Caption 2 20/25.

Unverified as a labelled table — default Large, commonly reported and
consistent with the verified 17 pt default / 11 pt minimum, but not present
as a labelled table in opened text (re-checked 2026-12-21):
Large Title 34/41, Title 1 28/34, Title 2 22/28, Title 3 20/25,
Headline Semibold 17/22, Body 17/22, Callout 16/21, Subhead 15/20,
Footnote 13/18, Caption 1 12/16, Caption 2 11/13.

Tracking is size-specific, e.g. 17 pt → −0.43 pt (−26/1000 em),
11 pt → +0.06 pt, 12 pt → 0. In a running app the system font adjusts
tracking dynamically — do not hard-code tracking in native code.

## M3 full-screen dialog — Verified

0 dp radius, header 56 dp, bottom action bar 56 dp, top/left/right padding
24 dp, padding between elements 8 dp, close icon 24 dp, divider 1 dp,
max width 560 dp.
Source: https://m3.material.io/components/dialogs/specs

## Colour roles in full — M3 verified, iOS verified names

Source: https://m3.material.io/styles/color/roles
Additions to the main summary. Concepts: **surface** = backgrounds/large
low-emphasis areas; **variant** = lower-emphasis alternative. Role names:
primary/on-primary/primary-container/on-primary-container, and the same
pattern for secondary, tertiary, and error. Surface containers:
surface-container-lowest, -low, default, -high, -highest. Inverse:
inverse-surface/inverse-on-surface/inverse-primary (e.g. snackbar). Fixed
accent roles (primary-fixed etc.) keep the same tone in light/dark — add-on
roles most products don't need. Improper pairing breaks contrast especially
with dynamic/user-controlled contrast.

iOS exact hex values for systemBlue/label/systemBackground etc. are
unverified and changed across iOS versions.

Agent colour mapping (compromise): screen background systemBackground/
systemGroupedBackground ↔ surface; card/grouped cell
secondarySystemGroupedBackground ↔ surface-container-low/-container; primary
text label ↔ on-surface; secondary text secondaryLabel ↔ on-surface-variant;
accent tint/accentColor ↔ primary + on-primary; soft accent fill tint at low
opacity (agent rule) ↔ primary-container + on-primary-container; destructive
systemRed ↔ error/error-container; divider separator ↔ outline-variant;
input boundary separator/system fill ↔ outline.

## Haptics rules — verified

Use system patterns per documented meaning, consistent causal mapping,
complement visual/audio, avoid overuse, prefer short/discrete, make optional,
don't disrupt camera/gyro/mic.
Source: https://developer.apple.com/design/human-interface-guidelines/playing-haptics

## App icons and dark mode — detail beyond the main summary

iOS icon: layered (Icon Composer) or nonlayered bitmap; appearances default,
dark, clear light, clear dark, tinted light, tinted dark; system scales down
for Settings/notifications; colour spaces sRGB, Gray Gamma 2.2, Display P3;
keep features consistent across appearances.
Source: https://developer.apple.com/design/human-interface-guidelines/app-icons

Android adaptive icon: two colour layers (foreground + background) + optional
monochrome (themed icon); outer 18 dp also covers pulsing. 72×72 dp is the
inner masked viewport in the AdaptiveIconDrawable API text.
Source: https://developer.android.com/develop/ui/compose/system/icon_design_adaptive

Dark mode, iOS: soften white image backgrounds; SF Symbols adapt
automatically.
Source: https://developer.apple.com/design/human-interface-guidelines/dark-mode

## Official sources opened (2026-12-21)

Apple HIG (developer.apple.com/design/human-interface-guidelines/):
typography, buttons, tab-bars, toolbars, sheets, app-icons, dark-mode,
accessibility, playing-haptics. Also App Store Connect larger-text
evaluation criteria:
https://developer.apple.com/help/app-store-connect/manage-app-accessibility/larger-text-evaluation-criteria

Material Design 3 (m3.material.io / material.io):
styles/motion/easing-and-duration/tokens-specs, styles/color/roles,
styles/shape/corner-radius-scale, styles/typography/applying-type,
styles/elevation, styles/elevation/applying-elevation, components/buttons,
components/navigation-bar/guidelines, components/navigation-bar/specs,
components/dialogs/specs, components/lists, components/bottom-sheets/specs,
components/switch/specs, components/extended-fab/specs,
material.io/components/text-fields,
material.io/foundations/designing/structure (accessibility designing).

Android Developers (developer.android.com):
develop/ui/compose/designsystems/material3 (M3 type scale),
develop/ui/compose/text/user-input (text fields),
develop/ui/compose/components/fab,
develop/ui/compose/system/icon_design_adaptive (adaptive icons).

