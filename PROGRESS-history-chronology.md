# UI/UX Design Coding skill — build detail, 2026-12-21 to 2027-01-01

Detail behind `PROGRESS-history.md`: what each study and daily run actually
covered, learned and added. `PROGRESS.md` holds current state and wins on
anything superseded here; where an early unverified flag or count below was
later retired, the retirement is stated with it rather than left standing.
The design rules themselves live in the reference files named throughout,
not in this document.

## Five-hour polish, 2026-12-21 04:52–09:52 IST

The draft audit found motion without frames or specs, vague definitions,
radius/padding/type contradictions, one code block and no evals. Each hour
studied eight new Instagram accounts, checked official sources, and appended
to `SKILL.md`; screenshots cited as proof grew 40 → 58 → 76 → 94 → 112.

- Hour 1 — @ui_gradient, @janm_ux, @uiadrian, @abhidesigns__,
  @creative_vaani, @uiux.build, @gautam.designn, @alexbuildsui; 33 deep
  reels, 31 rules. Skill-engineering guidance adopted: progressive
  disclosure, description as what + when + triggers, domain references,
  scripts, evals with and without the skill. Motion spec schema (10
  patterns) and verification loop added.
- Hour 2 — @xitij, @uiuxdailytips, @uiuxcreative, @ux.alok, @flutterdaily,
  @ux_meta, @ui.pixel, @ux_coach; mobile flows. Apple HIG and Material 3
  verified from official pages (tap 44pt/48dp, M3 radius/easing/duration,
  dialog/list/sheet numbers, iOS type/icon). `scripts/contrast.py` caught
  `--success` at 3.30:1, fixed to `#15803D` at 5.02:1, palette 14/14;
  `scripts/token_lint.py` and `evals/` (10 cases / 68 assertions, 20
  trigger queries) built and tested. Component recipes: tokens for five
  stacks, anatomy/states/code for button, card, field, OTP, sheet, list,
  tab, toggle. Type floor settled: reading body 16, 14 is dense secondary.
  No Instagram CLI surface exposed a video URL — motion evidence stayed
  thumbnails and described sequences for the whole polish.
- Hour 3 — @uiuxmobile, @designill4u, @uxui.heroes, @theuichamp,
  @mirjamol.b, @jayvaishnav.design, @berlat.design, @fintechlabuiux;
  paywall, fintech, health, permission, biometric and card rules. No
  direct paywall-teaching account exists in this set, so those rules are
  marked synthesis; fintech/health are mostly primary. Adaptive icon safe
  zone corrected 72→66dp; iOS control height 44 default / 28 minimum,
  Dynamic Type AX sizes, Reduce Motion and haptics verified.
- Hour 4 — @appbrainy, @teamui_in, @siren.uix, @ronasit_ui, @uiux.amina,
  @uiux_kmk, @shahinurstk02, @uxui_faran; commerce, social, AI chat and
  maps rules from 12 official sources (Baymard, Apple HIG Pay/GenAI/Maps,
  Google Pay, WCAG 2.2, M3 motion). Simulated eval: with-skill 19/21 vs
  baseline 12/21 on cases 4/6/7; the only failures, focus-to-first-error
  and the aria/autocomplete table, became the forms accessibility
  contract. Recipes gained paywall, KYC stepper, card input and medication
  list sections.
- Hour 5 — @memorisely, @designmotionhq, @glean_ux, @pxdx.baddies,
  @kadapps, @theglidestudio, @sharkylemon, @byandrej.design;
  notifications, toasts, widgets, accessibility, data-viz, tokens, search
  and settings rules, with iOS interruption levels, Android notification
  channels, widget/Live Activity sizing and 200% text scaling verified.
  Evals sharpened to 12 cases / 82 assertions and 26 trigger queries.
  `token_lint.py` learned to flag sub-44px interactive heights. Root
  `README.md` added. The fresh-context independent eval was not run then
  and still has not been; its protocol is in
  `references/hour5-eval-sharpening.md` and no scores may be claimed for it.

The user re-sent @ale.uiux, the original source account already deep-learned
at 104 posts, during hour 5. Packaging at the end of the window rebuilt the
single-file markdown and zip (112 screenshots, references, scripts, evals)
into the goal files and disabled the polish cron.

## Single-flow and whole-account studies, 2026-12-21

- Ride-hailing Flutter demo: home map/greeting → destination search →
  choose-ride tiers with price and ETA → live tracking with driver, car,
  plate and actions. No thumbnail or video URL was exposed, so anatomy was
  reconstructed from on-screen text and motion written as described
  sequences (`references/ride-hailing-map-flutter.md`).
- @zeepalm.labs, complete: 80 reels, 1,242,144 plays, median 4,284,
  media-understanding for every reel. Animation/settling synthesis with an
  80-reel appendix; spring named in ~4/80 and durations are reconstruction,
  not measurement.
- Fashion size-picker carousel (8 slides, belted trench coat $189): stock
  shown on each size, sold out greyed and labelled, low stock as orange
  "Only X left", selected size dark-ringed, colour by name plus ringed
  swatch, heart and Add to Bag in a sticky bar. No screenshot exposed.
- Before/after redesign studio (@appbrainy): 278 posts fetched, recent 100
  plus top 25 deep-read, 81/125 narrative summaries returned. The system:
  answer burial → invert, don't add; four changes; state on the control;
  demote the shout to a quiet row; pricing honesty; a designed exit. The
  user confirmed the standing rule here: any post or reel given means deep
  on it and its whole account, then sharpen the skill.
- @flutteryourway, complete: 140 posts. Its caption claimed light-vs-dark;
  the image was an AI-vs-human split with person, month and metric all
  changed and the score fixed at 78% — the comparison-validity rule came
  from this. Also produced the light↔dark token-swap table, a visual-weight
  budget (background ~10% of attention vs text ~45%), the blur test, and
  element-settling layer order; new token pairs contrast-verified AA in
  both themes.
- Jetpack Compose + Flutter pro pass, that evening: the user stated he is
  an Android developer in Compose and Flutter, wants daily learning from
  Instagram, GitHub and everywhere, thinking like a 10-year pro designer,
  with every change pushed to private GitHub
  `Harshil258/ui-ux-design-coding-skill`. Audit found Compose nearly absent
  (1 SKILL.md mention, 3 Kotlin fences) despite the skill.yaml promise.
  `references/jetpack-compose-flutter-pro.md` (token tiers, dynamic colour
  policy, modifier order, component anatomy/states/API design, animation
  decision tree and spring constants, settling choreography, semantics,
  ban list) and `scripts/build_package.py` came out of it; packaging had
  been manual and undocumented before.

## Method change, 2026-12-23: watch and listen

The user's correction: caption reading is not learning. Watch and listen to
the videos properly, understand all reels from all accounts and what the
user thinks; a designer understands the app's requirement and designs
accordingly; the skill must carry its own thought process with proven
examples so generated UIs sharpen from past experience.

The super-app redesign account, first read by caption on 2026-12-23 (137
posts, ~19–25 case studies, concept redesigns with no metrics), was redone
by watching: 25/28 redesign reels downloaded, 8 frames each (200 frames)
read visually, 18 long voiceovers transcribed, short reels music-only, 1
with no audio. The voiceovers gave the method: top-to-bottom surgery
(problem → reduce / move up / combine / remove / bring back), demote hero,
logo and balance to fund the task, one main action, repeat/order-again as
first-class, state beside its verb, labelled icons with editable
favourites, brand colour softened into structure, promo last.
`references/designer-thought-process.md` encodes requirement sentence →
user thought model (first glance / first tap / repeat, fear beside the
verb) → competition budget (demote before add) → settling order → fields
and friction → motion with a reason → verify like a user, with proven
examples in requirement/thought/decision/why form, a per-screen decision
record and anti-patterns.

A watch+listen pass over all previously caption-read accounts the same day
covered ~1,640 videos/posts visually and ~270 speech transcripts: catalogue
account 304/304 watched, 108 listened; animation 80/82, no narration;
light/dark 136/144, 3 listened; Compose trio 83/83, 58 listened; super-app
25/28, 18 listened; 28 secondary accounts ~810 watched at a 30-reel cap
each; redesign studio 0/200 (login-walled, 26/200 transcripts).
`references/designer-mindset-requirements-user-thought.md` holds the
coverage, 12 evidence-counted patterns and the caption errors killed;
corrections were appended to six references and `SKILL.md` micro-interaction
claims fixed to watched evidence. The daily job was updated that night:
watch+listen mandatory, backlog re-watched one account per day before new
accounts, push local drift first.

## Daily runs, 2026-12-22 to 2027-01-01

Each run added one dated reference, a `SKILL.md` section, one proven
example (numbered below) and one eval case. Rule keywords are pointers;
the full rules and their evidence are in the dated reference for that day.

- 2026-12-22 — @codingambitions, @daily.flutterui, @composeplayground:
  liquid-blob/expanding-pill/neon nav species, four-phase like
  (shrink→pop→burst→settle), theme-toggle-as-scene-preview,
  swipe-to-confirm, live token-tuning faults, settling order
  title→media→affordance→state. GitHub: compose-unstyled headless slot
  anatomy and detent fractions, flutter-shadcn-ui semantic roles, skydoves
  compose-animations; tivi archived and flutter/gallery deprecated, not
  cited as current. Contrast traps recomputed: muted `#64748B` on
  `#F1F5F9` 4.34:1 fails, `#475569` 6.92:1 passes. Verified: window size
  classes, canonical list-detail/supporting-pane/feed layouts, Android 16
  API 36 (orientation locks ignored at sw≥600dp, predictive back default),
  M3 Expressive motion physics, ten-step shape scale — now the
  `token_lint.py` radius set {0,4,8,12,16,20,28,32,48,999}. Eval 14/96.
- 2026-12-23 — @ui_gradient backlog started (see Coverage). Learned:
  optical spacing (bare 24 vs bubble 16+16), micro-redesign scalability
  test, smallest-device-first, responsive min/max constraints, gaze lines,
  handoff file structure; most reels were tool promo, so 6 unique lessons,
  not 33. Verified: M3 elevation 0/1/3/6/8/12dp and nav bar 64/80dp
  (do-not-quote retired), expressive chrome, connected ToggleButton
  groups, contained search 56dp, scrim 32%. Example 9, eval 15/104.
- 2026-12-24 — @ui_gradient continued. Learned: card surface cost
  multiplies in grids, colour-budget removal sequence, spacing disconnect
  ratio (outer ≥2× inner), protected quiet zone for background identity,
  waiting-state taxonomy, email-first auth, swipe-to-send morph,
  responsive preserve-priority, real-scale audit. Verified: M3 spring
  tokens (expressive spatial damping/stiffness 0.6/800, 0.8/380, 0.8/200;
  standard 0.9; effects 1.0) and text-field 56dp as a MinHeight floor, not
  a token — both flags retired; button 48 is a target floor and the toast
  spring is not M3. Expressive button scale XS32–XL136, split button, FAB
  menu, LoadingIndicator, carousel keylines, Navigation 3, iOS Liquid
  Glass tab bar with no official height. Example 10, eval 16/112.
- 2026-12-25 — @ui_gradient continued; 7 caption-vs-frame contradictions,
  frames trusted. Learned: concentric radius, whole-card link kills the
  redundant inner CTA, peek-strip/ghost-neighbour staging, variant as
  whole-field colour swap, one accent with at most three jobs, type-ratio
  failure bound (1.618 hero only, ~1.2 dense), glass legibility panel,
  buy-in budget line, three-concept presentation, silent-testing protocol,
  convention-inversion audit. Verified: Flutter `material_ui` Expressive
  (Springs tokens — hand-porting retired — LoadingIndicator 48/38,
  per-component StyleVariant, PopScope sheet dismissal, scrim 32%,
  emphasized typography opt-in), shape library 35, expressive segmented
  lists, FlexBox+Grid stable, WCAG 2.4.12/3.2.6/3.3.9. Example 13,
  eval 19/130.
- 2026-12-26 — @ui_gradient continued. Learned: alias tokens as same-name
  value sets (dark is never a variant axis), master-element slots, ambient
  is not dimmed-active, motion that computes, loader colour handoff,
  seamless loop, colour inheritance vs stable field by task, drag-resize
  QA gate. Verified: heads-up notification triggers (unlocked-only;
  auto-dismiss seconds still do-not-quote), accessibility labels carry no
  type/state. Example 14, eval 20/135.
- 2026-12-27 — @ui_gradient completed (275/275). Learned: controlled
  bleed budget, state-as-shape needs a static twin, sell≠use and
  browse≠decide with proof on the artefact, async CTA state machine in
  place including failure, authored intermediate morph keyframes,
  affordance as future state, time-pressure glyph budget, skeleton-first
  skin-swap proof. Flutter stable corrected to 3.50.4 / Dart 3.14.4.
  Live Activity attributes ≤4KB and APNs ≤4096 bytes verified; iOS
  notification grouping mechanism verified, its threshold do-not-quote.
  Carbon contextual layer tokens (cap 3) and intent-named motion tokens
  noted. Example 16, eval 22/147.
- 2026-12-28 — @theuxbite started. Learned: impossible states
  unrepresentable, match control to choice count, wait-expectation
  contract, guided defaults with purpose-scoped tokens, annotate intent in
  handoff, edge-case taxonomy sweep, never distort type, opacity as its
  own token dimension. A 24×24 target number from a reel was rejected;
  skill minimums win. iOS notification detail verified at up to four
  buttons, design two primary plus up to two secondary. Fluent UI Android
  CardNudge pattern noted with its flaws. Example 17, eval 23/153.
- 2026-12-29 — @theuxbite completed (92/92). Learned: polish masks
  usability failure, so task success is a separate gate;
  preview-as-staging vs confirm vs undo; carry the earlier choice to the
  decision point; copy contract; offline≠error and permission as named
  states; bounded AI critique. Spectrum orthogonal mode sets noted.
  Example 18, eval 24/159.
- 2026-12-30 — @teseriadev completed in one day (30/30). Learned: layout
  shift reserve/append-below, progress late-stall sequencing with no fake
  percentage, delete-friction ladder with undo-alone demoted, persistent
  inline errors (a timed toast is a false success), passkey-first sign-in
  with code over magic link as backup, empty-state boundary, success triad
  (got / next charge / first step), total-invariant funnel, locale number
  grouping, risky-action separation. Radix 12-step colour scale noted,
  white on `#0090ff` computed 3.26:1. Skill-creator guidance verified:
  `SKILL.md` under 500 lines, references over 300 lines get a table of
  contents, 20 trigger queries run 60/40 three times. Example 19,
  eval 25/165.
- 2026-12-31 — no Instagram rules added: discovery halted on a
  substring-detected "429" whose raw payload was not retained, and
  caption-derived rules are forbidden. Learned from official sources
  instead: the error-summary contract (summary and inline wording identical
  from one string, label-first scroll, focus XOR live-region, rows ≥48dp;
  a 1.35:1 yellow focus outline rejected) and the Apple label rule
  verified, trait enumeration still do-not-quote. Example 20, eval 26/171.
- 2027-01-01 — @uiux_kris started; the "429" detector false-alarmed on
  "429" inside a success payload URL, raw response saved first, detector
  fixed — the 2026-12-31 stop may have been the same false positive and is
  unprovable. Learned: technique-contrast anti-clone audit (one lever),
  hero-detail budget (≤60% of viewport, ≥2x asset), metaphor before style,
  mascot state contract, physics sentence before motion code; two caption
  claims killed. Polaris banner contract and the M3/Flutter date-picker
  variant by temporal distance (date-of-birth input-first, docked ≥840dp,
  day-cell dp do-not-quote) verified. Eval 28/182.

Version pins checked repeatedly across these runs and unchanged at
2026-12-31: Compose 1.13.1 / Material3 1.5.0 / BOM 2026.12.00, Flutter
3.50.4 / Dart 3.14.4, material_ui 1.14.0, WCAG 2.2 AA. Recheck before
quoting them as current. Still do-not-quote at the end of the period: iOS
tab/nav bar height (HIG publishes none; 49/44 stays unquotable),
accessibility trait enumeration, notification auto-dismiss seconds, iOS
grouping threshold, Compose Style API benchmarks, date-picker day-cell dp.

## Coverage detail

- @ui_gradient is a repost/curation account — captions credit original
  authors and frames show other creators — so its 275 reels are curated
  examples, never author evidence and never consensus. Watched in batches
  2026-12-23 to 27 (63, then 111, 159, 207, then 275/275), transcripts for
  all 275 via media-understanding (117/275 speech), voiceovers transcribed
  locally from 2026-12-26. Most reels were tool promo or tutorials; unique
  lessons were far fewer than reels watched.
- @theuxbite, 92/92 over 2026-12-28/29: 82 teaching, 9 meme, 1 music-only,
  nearly every reel a usable voiceover. Synthetic-demo caveat applies to
  its evidence.
- @teseriadev, 30/30 on 2026-12-30, below the usual account size: A/B and
  tier-rank teaching; rankings are argued opinion, creator stats unverified
  and not adopted.
- @uiux_kris, started 2027-01-01: 64 own reels listed, 47 downloaded (1
  empty-media), ~800 frames read, 17 usable voiceovers, 30 music-only, 16
  remaining. Web/landing and AI-workflow heavy, ~25 unique concepts —
  principles only for Compose/Flutter.
- AI-first product design account, 2026-12-24: 194 posts, 180/181 videos
  downloaded and watched, 109 transcripts, 6 listen-gaps, 1 story
  login-walled and not bypassed. AI-tools-first; the minority core-UI
  material was mined honestly (hierarchy by job, answer-on-card, CTA
  morph, AI trust as permission + visibility + undo, invisible cost made
  visible, uncertainty/stance, migration ledger, 16 colour trios).
  Example 11, eval 17/119.
- Portfolio presentation account, 2026-12-26: 441 posts on profile, 401
  retrieved, 27/28 reels watched (1 download failed, not bypassed), 0/27
  speech, 361/361 own covers read, slides 2+ not retrieved. Hero number
  plus verdict, background-as-stage, accent spend order, demotion audit.
  Example 15, eval 21/141.
- @appbrainy remains the only backlog item: reels 0/200 watched, 26/200
  transcripts. Downloads are login-walled ("Instagram sent an empty media
  response"), retried without bypass on 2026-12-23, 24, 25, 26, 27, 28,
  29, 30, 31 and 2027-01-01, then paused after the fifth identical
  empty-media failure in the daily-retry sequence — retry only on a
  changed condition. What is frame-verified is the carousel side:
  100/100 redesign slide-01 Before/After covers read on 2026-12-25
  (account then 3,523 posts, no new posts since 2026-12-22), confirming
  equal-weight Before → one-hero After 100/100, colour rationing, chrome
  deletion, state drawn as object, quiet row never banner, off-edge peek,
  no new features. Slides 02–08 were not retrieved; states, motion,
  accessibility and metrics for this account are gaps. Example 12,
  eval 18, screenshots reached 122 with its two proof frames.

## User-shared additions, 2027-01-01

Five Claude website-design tools verified at official docs/repos: Astryx
(Meta, beta, React ≥19, StyleX, 150+ components, 7 themes, MIT, charts
canary-only), Hairline (33 figures, library plus hairline-create/adopt
skills, MIT), Unslop (skill-as-plugin, audit → direction → 9 passes,
CC BY 4.0), Hallmark (design skill, 50 materials dealing 3, hero-first,
sloplint at 8 widths, MIT), 21st MCP (formerly Magic MCP; old keys reset,
OAuth no-key setup recommended, x-api-key fallback only, free search plus
2 installs/day). They are five species, not five plugins. The reference
holds the decision matrix, sequence and conflict rules; for Compose/Flutter
they translate to principles only and none is installed. Unverified and
do-not-quote: Astryx current version, 21st paid prices, 21st component
licence terms, Claude plan pricing. Eval case 27.

The anti-AI-made 10 instructions (watched, 18 frames, plus transcript;
exact values such as icon 24/1.85 and image 4:3/12px) were merged with the
user's App Design Playbook: shared senior-designer instruction (inspect
repo/tokens first, preserve logic/API/auth/data, token-level changes, no
dependencies/deploy/spend without approval, lint/tests plus before/after
screenshots, honest unverified report), per-prompt acceptance criteria
(RTL logical edge, semantic tokens with WCAG AA in both themes, ≤3-word
headings, 4–32dp spacing scale with ≥48dp targets, a card earns its border
and never nests, labelled icons, fixtures separated from production and no
invented testimonials, image ratio by role with reserved space, keyboard
insets with scroll-to-focus, four feedback states at 100–250ms with
reduced motion), a combined Compose/Flutter audit prompt and a ship-gate
checklist.

## Push attempts and drift

Screenshots are binary and excluded from pushes; text files are the sync
unit. The recurring failure was local work running ahead of the private
GitHub repo, mostly through service restarts interrupting push calls.

- 2026-12-22: 19 reference files existed locally but had never been in a
  sync-record push (last sync `e24c841`, 32 files vs 51 local text files);
  fixed by snapshotting all text files.
- 2026-12-23: the watched-verification push approval timed out (~01:38
  IST); local stayed ahead until the next approved push.
- 2026-12-25: three push attempts each restarted the service mid-call,
  remote verified still `154f69b` after each, nothing landed. The push
  landed later that evening as `69ac7ce`, verified 2026-12-26.
- 2026-12-29: three attempts interrupted, remote still `32ad067`, nothing
  landed, sync record not appended.
- 2026-12-30: a 5-file batch and a 1-file retry both interrupted, remote
  re-verified `32ad067` after each; stopped after the second interruption.
- 2026-12-31: a 68-file snapshot and a 6-file batch both interrupted,
  remote still `32ad067`; local ahead by 2026-12-29, 30 and 31.
- 2027-01-01: that drift was cleared by remote `4eb945b`, but the
  anti-AI-made reference, its `SKILL.md` index line, the PROGRESS
  curation/history and the day's daily-loop work were verified absent from
  or different in `4eb945b`. A 4-file batch and a 2-file retry were both
  interrupted, head re-verified `4eb945b` after each, nothing landed,
  sync record not appended; stopped after the second interruption with the
  manifest preserved for the next run.

Never claim local and GitHub are in sync until the remote head is verified
to contain the work; the live pending state is in `PROGRESS.md`.

## Detail Files

- `PROGRESS.md` — current state: contents and counts, standing rules,
  coverage, gaps, pending push. Open with `muse.read` first in any session.
- `PROGRESS-history.md` — the short provenance summary this file backs.
  Open when the summary is enough and this detail is not needed.
- `references/hour1-*.md` … `references/hour5-*.md` — five-hour-polish
  account digests, official-source verification and eval records. Open to
  trace a rule to its hour; early unverified flags there are retired by
  the verification notes above.
- `references/hour5-eval-sharpening.md` — protocol for the still-owed
  fresh-context independent eval. Open before running or claiming evals.
- `references/designer-thought-process.md` — requirement-first process and
  its proven examples, numbered 1–20 across this period. Open before
  designing or reviewing a screen.
- `references/designer-mindset-requirements-user-thought.md` — the
  2026-12-23 watch+listen coverage and 12 evidence-counted patterns.
- `references/daily-2026-12-22-*.md` … `references/daily-2027-01-01-*.md`
  — one file per daily run holding that day's full rules and evidence.
  Open the dated file for any rule keyword listed above.
- `references/*-complete-account.md` — whole-account studies: animation
  settling, light/dark, super-app, AI-first, portfolio, before/after.
- `references/ride-hailing-map-flutter.md` and
  `references/fashion-variant-picker-commerce.md` — the two single-flow
  studies of 2026-12-21, anatomy from on-screen text, no screenshots.
- `references/jetpack-compose-flutter-pro.md` — Compose/Flutter tokens,
  modifier order, animation and semantics depth from the 2026-12-21 audit.
- `references/component-code-recipes.md` — component anatomy, states and
  code for five stacks, extended through the polish hours.
- `references/claude-website-design-tools-five.md` and
  `references/anti-ai-made-10-instructions.md` — the 2027-01-01
  user-shared additions, with decision rules and acceptance criteria.
