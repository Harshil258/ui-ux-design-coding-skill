# Daily 2026-12-26 — alias tokens, ambient state, heads-up/label verification

Evidence: [W] watched frames, [L] voiceover (local transcription),
[V] opened official page, [O] observed repo, [S] synthesis. Guide only —
no links/handles in lessons. Instagram evidence is curation-account
examples (reposts prove what travels, not author reasoning).

## Coverage (watch+listen backlog)
- Redesign-studio account: download retry 0/3 again (login-wall, empty
  media response, not bypassed, no cookies). Reels watched stays 0/200;
  carousel covers remain frame-verified 100/100 (2026-12-25).
- Curation account: 48 new reels downloaded sequentially (indices
  159–206; two transient failures succeeded on single retry; no 429),
  864 frames read visually (48 contact sheets × 18), voiceovers
  transcribed locally: 21 usable, 23 licensed-music-only (frames are
  the evidence), 1 trivial, 3 silent/no-speech. Cumulative 207/275
  watched, 68 remain (indices 207–274).

## 1. Alias tokens: same name, swapped value set [W+L]
Requirement: light/dark (and brand) without developer rework. Thought:
"if the name changes per theme, every component forks." Decision: two
(or three) value sets under identical element-level names
(controls-bg, button-bg); components bind the name once; theme/brand =
swap the set. Dark is a token set, never a component variant axis —
the same batch showed a button with dark-as-variant, which multiplies
variants; tokens absorb it. Compose: one semantic token object ×2
sets via CompositionLocal/MaterialTheme; Flutter: ThemeExtension
copyWith/lerp. Brand = third value set, not a fork [S].

## 2. Master-element component architecture [W+L]
Requirement: avatar/button families that don't explode. Decision:
master element with slots (image/initials/presence/verified) +
booleans; variants only for size/state/type — cap variant axes, theme
lives in tokens (§1). Text does not scale with the component: initials
fixed 14 at 32×32, re-specified per size; "set to scale" on text =
stretched type. Identity fallback ladder: photo → initials →
placeholder; group overflow "+7" chip, never shrink faces below
recognisable [S]. Compose: slot lambdas + enum size/state; Flutter:
controlled widget + style object (same rule as component API).

## 3. Ambient/idle is not dimmed-active [W+L]
Requirement: always-on surface must not false-alarm. Thought: dimmed
copy of the active screen reads as "something is happening." Decision:
ambient state is a different design — dead-black ground, outline type,
only the glanceable fact; it proves non-attention. Inverse of the
interruption taxonomy: badge→banner→push→modal escalates; ambient
de-escalates below badge. Applies to always-on displays, lock-screen
widgets, idle dashboards [S]. Never ship ambient = active × 0.4 alpha.

## 4. Motion that computes, motion that hands off [W+L]
- Animate the value proposition: send → received → fee arithmetic
  shown as the motion itself; motion may compute, not only decorate.
  Numbers land in tabular fixed slots; final state = the receipt.
- Loading dot expands into the destination's gradient/colour: the
  loader's last frame is the next screen's first frame (colour
  handoff). Cap duration, design error handoff, reduced-motion =
  crossfade. Bouncy loader justified only by the handoff.
- Seamless ambient loop: end frame = start frame placement, linear
  out (second legal linear use after shimmer), instant return, motion
  confined to a bottom band, headline/CTA static.
- Card-stack depth recipe: opacity 100/60/20/0%, scale −10%/−20%,
  rotate-exit + promote next. Depth species, distinct from carousel
  neighbour-25% (2026-12-25): stack = one card owns attention.
- Icon morph continuity: 3 bars → collapsed line → X; the
  intermediate state is what makes the morph readable. Scale spec is
  incomplete without multiplier + origin [L].

## 5. Navigation decisions, settled [W+L]
- Dialog primary position: follow platform convention (Android
  dismiss→confirm trailing; iOS trailing confirm), stop relitigating
  left-vs-right per screen. Convention is the requirement.
- Pagination vs infinite split by task: goal-directed/findable lists
  paginate (position memory, footer reachable); consumption feeds may
  infinite-scroll with load-more control retained (SKILL rule stands —
  infinite-as-default in frames contradicts it, frames lose). Web:
  ARIA feed role when infinite [L].
- Drawer + tab bar together = two primary navs (frames show it;
  rejected — one primary nav rule). Icon-only tabs in frames rejected:
  icon+label. Bottom-nav anatomy [W]: 24 icons, space-between, 4×4
  dot is the mildest indicator species (dot must be accent, red reads
  as badge), home-indicator zone stays empty.
- FAB menu staging: pills stacked under the FAB, +/× glyph morph on
  the same button; labels on every item (matches expressive FAB menu).

## 6. Colour inheritance across navigation [W]
List card colour becomes detail-screen ground: selection re-skin
(2026-12-21) extended across the navigation boundary — the user
carries the object's identity into detail instead of re-orienting.
Bound from commerce frames: recolour the hero panel only; chrome and
CTA stay fixed, or the CTA stops meaning "the action." Counter-pattern
also proven: stable-field variant swap (only pack + dot change) when
comparison, not immersion, is the task. Choose by task: immerse =
whole-field/inherited; compare = stable field [S].

## 7. Responsive proof, not responsive claim [W+L]
- Wired breakpoint ranges + drag-resize as QA gate: resize continuously
  and watch for the exact width where layout breaks; fix with min/max
  constraints, not another breakpoint.
- Build order: auto-layout components before breakpoints — components
  that can't resize make breakpoints lie.
- Dual baseline frames, one grid: 375×812 and 360×800 both 4-col,
  margin 16, gutter 8. Gutter-8 is grid-internal only; it must not
  leak into 16/24 section spacing.
- Lock-and-regenerate exploration: freeze the approved token, vary one
  partner at a time (palette shuffle ≠ layout lock, 2026-12-25).

## 8. Generated asset, hand-built chrome [W]
AI/scan-generated hero imagery only; price, rating, stats, CTA are
hand-built from real data. Frames showed identical invented stats
(87/93/78) on two characters and a price changing between frames —
generated data is the tell. Never ship generated product data, prices,
or reviews. Hover-only spotlight has no mobile equivalent: ship the
lit resting state or redesign for press [W].

## 9. Verified: heads-up is earned, label ≠ trait [V]
GitHub/docs: nothing new since 2026-12-25 (Compose 1.13.1/m3 1.5.0
Dec 16, material_ui 1.14.0 Dec 14, repos quiet) — verified, so three
flagged items were worked instead:
- Android heads-up (U04 retired mostly): unlocked-only; might-trigger
  = fullScreenIntent, high priority+sound/vibration API ≤25,
  high-importance channel API ≥26. Design drawer-first; peek only
  time-critical; one channel per urgency class; update-in-place /
  group-summary instead of stacking. Auto-dismiss seconds still
  unverified — do not quote (8s is Automotive only).
- VoiceOver labels (U08 label half retired): label never contains
  control type/state — that is the trait's job ("checkbox, checkbox"
  is the failure). Labels concise, out-of-context-safe (no "Learn
  more"/bare "Delete" in lists; destructive names its target).
  Compose: contentDescription = label, role/stateDescription = trait.
  Flutter: Semantics(label, checked, button) — same split.
  Trait enumeration still unverified.
- Reduce Transparency (U07 narrowed): system glass becomes
  "frostier, obscures more" — retire "becomes opaque" wording; full
  opacity still do-not-quote. Custom blur (backdropBlur/
  BackdropFilter) gets none of this automatically: ship three
  branches (normal / reduce-transparency panel / increase-contrast
  black-white+border); clear-over-bright 35% dimming baseline.
- Reading position is state: background refresh must not reset
  screen-reader cursor or scroll anchor (stable lazy keys, no
  full-list replacement). Modal = focus trap + escape, tested with
  TalkBack/VoiceOver, not just visual scrim [V+S].
- Version-pin honesty: generated code targets Compose BOM
  2026.12.00 / material_ui 1.14.0; alpha APIs flagged + fallback.

## Contradictions noted (frames vs skill — skill wins where stated)
Infinite-scroll-as-default, drawer+tabs, icon-only tabs, ~1600ms theme
morph (budget 200–300ms), 40×40 menu frame (<48dp target — pad hit
area), 5–6 nav items (M3 3–5), undersized seat cells, fake stats.
Trend claims (claymorphism etc.) rejected vs requirement-first.
