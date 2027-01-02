# Premium micro-interactions: name it, number it, trigger it

Evidence: 2 reels watched+listened 2027-01-02 (42.7s + 43.9s, 18+18 frames read, voiceovers transcribed). Synthetic demo apps (sneaker shop, holiday stays); principles transfer, product results do not. Account is a general vibe-coding/SDE educator, not a UI specialist — treat as prompt-technique evidence, not design authority. Whole account not covered; only the two UI parts watched, rest is system-design/production-prompt content outside this skill.

## Core mechanism [W+L]
"Make it premium" fails because premium is not a spec. Every premium-feeling detail in the demos is specified as: **named pattern + exact number + trigger + purpose clause** ("so that…"). The agent does not invent these unprompted; the designer's job is to name them per flow. Rule for prompting any coding agent (and for writing your own spec): never adjective-only ("smooth", "premium", "iPhone-like"); always pattern name, duration/scale, trigger, and the user-thought it serves.

## The 20 patterns, judged for Compose/Flutter

### Adopt (high value, low cost)
1. **Skeleton handoff** — skeleton in exact final geometry, crossfade 200ms to content. Already in skill; add: crossfade only, no slide, skeleton appears only if load >300ms (else flash), shimmer stops under reduced-motion.
2. **Tab pill glide** — one indicator pill slides on spring ~300ms between tabs instead of jumping. Compose: animate offset with spring (dampingRatio ~0.8); Flutter: AnimatedPositioned/AnimatedAlign 300ms easeOutCubic. Selected label/icon state changes at glide midpoint, not on tap, so eye follows pill.
3. **Shared element transition** — tapped photo morphs into detail hero (already in skill, 300ms). Add radius morph + reverse to exact card; crossfade fallback reduced-motion.
4. **Number roll** — when a total changes, roll only changed digits (odometer), ~250ms. Eye goes to what changed; unchanged digits static proves nothing else moved. Compose/Flutter: per-digit AnimatedContent slide; tabular figures mandatory or width jitter kills it. Use for price/total/count; never for OTP, time, or IDs.
5. **Stack recede** — sheet opens, screen behind scales to 0.92 + dims. Signals hierarchy/depth, sheet is temporary. Compose ModalBottomSheet does not recede background by default — custom scale+scrim on content, or accept platform sheet; Flutter showModalBottomSheet + transform on underlying route is manual. 0.92 is demo number [S]; 0.94–0.96 safer on small screens, corners round as it recedes.
6. **Button to progress** — CTA morphs into its own loader, then draws checkmark, then settles. Prevents double-tap, keeps eye where finger already is. States: idle→pressed→loading (spinner in place, width locked, label fades)→success (check draw 300ms)→rest. This is the missing LifeButton feedback pattern; width must not change or layout shifts under finger.
7. **Origin-aware menu** — menu grows out of tapped button, closes back into it. Transform-origin = anchor; scale+fade 200ms. Compose DropdownMenu / Flutter PopupMenu approximate; custom overlay for true origin. Purpose: user sees where it came from and where it went.
8. **Search expand** — search button morphs into search bar, tabs shrink to one. Morph, don't swap screens; keyboard opens after morph settles (~250ms) or jank. Keep cancel affordance visible throughout.
9. **Momentum projection** — flick velocity decides landing card, not release position. Platform pagers already do this (Compose HorizontalPager fling, Flutter PageView physics); rule is: never override with position-only snapping, tune fling decay instead.
10. **Rubber banding** — past edge, pull at ~half speed, spring back on release. iOS-native feel; Android overscroll is stretch/glow by platform convention. Adopt only inside custom photo/carousel surfaces, not whole-screen scroll on Android (fights platform expectation + accessibility).

### Adopt with guardrails
11. **Liquid heart / toggle squash** — fill-from-bottom + one soft bounce; switch knob squash-stretch like a drop. Delight on reversible, frequent, low-stakes toggles only (like, save, favourite). One bounce, ≤350ms total, never loop, never on destructive or payment controls. Reduced-motion: instant fill, no bounce.
12. **Haptic detents** — snap per step + light haptic tick per detent (size picker). Only for discrete stepped controls user scrubs (size, quantity, slider steps); tick on detent change only, never continuous; respect system haptics-off; Compose HapticFeedbackType.TextHandleMove / Flutter HapticFeedback.selectionClick. No haptics on ordinary taps.
13. **Progressive blur** — header blur 0→20px stronger near top edge as content scrolls under. Pretty over photos; expensive on low-end Android (real-time blur), text over blurred photo fails contrast unpredictably. Use scrim gradient instead on Android/Flutter low-end; blur only where platform provides it cheaply and contrast verified over worst-case image.
14. **Hold to confirm** — 1s hold, release early cancels, fill shows progress. Demo applies to Pay/Book. Correction: NOT for payments — payment needs auth/confirmation sheet users understand, hold is undiscoverable, excludes motor-impaired users, and accidental-release reads as failure. Correct use: destructive/irreversible in-app actions (delete account, reset progress) as alternative to type-the-name, always with visible fill + "keep holding" label + accessible alternative (long-press is not accessible; provide button+confirm path for switch/voice users).

### Reject as defaults (demo gimmicks)
15. **Velocity tilt** — photo tilts with finger speed, springs back. Fun in demo, fights reading/scrolling, motion-sickness risk, no task value. Reject except playful commerce hero with reduced-motion off-switch; never on text-bearing cards.
16. **Liquid glass pill / specular tracking** — glass lens bends icons, highlight follows tilt sensor. Sensor-driven shine = battery + constant motion + contrast risk; glass only reads over photo/colour, never white (creator's own caveat, correct). Android/Flutter: fake with translucent fill + border + shadow over imagery; no sensor tracking. iOS-only material, do not port as requirement.
17. **Island morph** — booking grows into live island card. iOS Dynamic Island / Live Activity only; Android equivalent is notification/ongoing activity, different contract. Design the persistent-status job (booking stays visible), implement per platform, never fake an island in-app.

## Selection rule [S]
Premium = 3–5 of these per flow, chosen by user thought, not all 20. Pick by moment: waiting (skeleton, button-progress), moving (pill glide, shared element, origin menu), changing (number roll, detents), committing (stack recede, hold for destructive only). More than one delight animation (heart/squash/tilt) per screen = toy, not premium. Every pattern ships with reduced-motion fallback named in the same spec.

## Prompt/spec template
For each chosen pattern write one line: pattern name + trigger + number + purpose + fallback. Example shape: "Tab pill glide: on tab tap, one pill springs to the new tab in ~300ms so selection glides never jumps; reduced-motion: instant switch." Adjective-only lines ("make it smooth/premium") are rejected in review.

## Application to user's apps [S]
- MyMuslimLife: button-to-progress on LifeButton (audit gap), number roll on tasbih/zakat totals only if digits tabular, pill glide on bottom nav indicator, skeleton handoff on prayer-times load >300ms. No liquid/tilt/sensor — worship surfaces stay calm.
- ARFIX: stack recede on offer sheet, shared element offer card→detail, number roll on points balance change, haptic detents on quantity stepper if present. Hold-to-confirm only for redeem/irreversible, with accessible alternative.
