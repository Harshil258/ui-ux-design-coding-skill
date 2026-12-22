# Hour 5 authoritative — unverified items and research notes (detail)

Items U01–U13 actively looked for on official pages on 2026-12-21 and not found stated. Do not state these as fact or promote them into SKILL.md; design around the absence with system components/platform defaults. The main reference lists each flag in one line; open this file for what was checked and the next official page to open.

## Items

- **U01 — iOS notification title/body character limits.** Neither the HIG
  "Managing notifications" page nor the actionable-notifications documentation
  states any character limit. (Android's 30/40-character guidance is verified —
  V08 — but do not transfer it to iOS as an Apple rule.)
- **U02 — iOS maximum number of notification actions.** The official page says
  "one or more" buttons and exemplifies two; no maximum is stated. A
  non-official blog claim of "up to four" was seen and must not be cited.
- **U03 — iOS notification grouping mechanism.** No opened official page
  described thread-based grouping or summary formats; only non-official blogs
  and a WWDC18 transcript snippet mentioned them. Android grouping is verified
  (V09); the iOS mechanism is not.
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
  plausible but was not confirmed on an opened official page; check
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

Not researched (neither verified nor flagged): WCAG 2.4.12, 3.2.6 Consistent
Help, and 3.3.9.
