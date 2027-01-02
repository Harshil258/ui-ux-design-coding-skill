# UI/UX Design Coding skill — current state

State as of 2027-01-02. This file is the current picture, not a log: how each
piece was added, day by day, is in `PROGRESS-history.md`.

## What this is

A top-notch UI/UX design-coding skill for other AI agents, built for an Android
developer working in Jetpack Compose and Flutter. The user's bar, set
2026-12-21: everything defined deeply and properly with proof — motion needs
frames/sequences and values, not names — and gaps flagged, never papered over.
It lives here and in the private GitHub repo
`Harshil258/ui-ux-design-coding-skill`; every change is pushed there and the
repo is kept up to date daily.

## Current contents (counted 2027-01-02)

- `SKILL.md` — 507 lines, the entry point: tokens, precise definitions, motion
  spec schema, mobile flows, platform specs, forms/accessibility contract,
  scored rubric, verification loop. It wins on conflict over older reference
  digests.
- `skill.yaml` — triggering description (what + when + boundary), `README.md` —
  layout and house rules.
- `references/` — 66 files: component code recipes (5 stacks), verified
  Apple HIG + Material 3 specs, designer thought process, complete-account
  studies, daily learning files 2026-12-22 to
  2027-01-01, and the 2027-01-01 additions below.
- `screenshots/` — 122 reference frames cited by filename as proof.
- `scripts/` — `contrast.py` (palette audits 14/14 AA), `token_lint.py`
  (off-grid spacing, radius ten-step set {0,4,8,12,16,20,28,32,48,999},
  linear easing, sub-44px interactive heights), `build_package.py`
  (deterministic single-file + zip).
- `evals/` — 29 cases / 188 assertions, 26 trigger queries. The only scored
  run is a simulated with-skill 19/21 vs baseline 12/21 (2026-12-21, cases
  4/6/7); its two failures produced the forms accessibility contract.
- Packages in `~/workspace/goals/top-notch-mobile-app-ui-ux-coding-skill-5-hour-deep-learn/files/`:
  single-file markdown 13,994 lines, zip 195 entries (rebuilt 2027-01-01
  daily loop, integrity clean). Rebuild with `scripts/build_package.py`
  after any change, including this one.

## How it learns (standing rules)

- Daily auto-improve run, about 10:59 AM IST: watch and listen to the videos
  properly (download, read frames, transcribe voiceover) — caption-only
  reading is not learning (user correction, 2026-12-23). Backlog accounts
  before new ones; check Apple HIG / Material 3 / WCAG updates; push local
  drift first.
- When the user shares a post, reel or account: go deep on it and its whole
  account, sharpen the skill, and return a usable skill/guide only — no post
  links or social metadata. Deep on background vs text/elements and settling.
- Designer means understanding the app's requirement and what the user thinks,
  then designing accordingly. `references/designer-thought-process.md` carries
  that process with 21 proven examples.
- Evidence honesty: rules are marked primary / synthesis / verified-official /
  watched+listened, unverified numbers are flagged do-not-quote, and caption
  claims that frames contradict are killed, frames trusted. Curated/repost
  accounts are examples, never author evidence or consensus. Synthetic-demo
  accounts carry that caveat. Concept redesigns have no metrics — say so.
- Instagram CLI surfaces expose no video URL, so early motion evidence is
  described sequences and thumbnails, not frame strips; later learning
  downloads reels and reads contact sheets. Never claim frames not seen.

## Learning coverage

Complete accounts watched+listened: @zeepalm.labs animation/settling (80
reels; spring named in ~4/80, durations are reconstruction),
@flutteryourway light/dark (140 posts; its light-vs-dark caption was actually
an uncontrolled AI-vs-human split — comparison-validity rule), super-app
redesign (25/28 redesign reels, 18 voiceovers), AI-first product design
(180/181 videos), portfolio presentation (27/28 reels, 361/361 covers),
@ui_gradient curation (275/275, curated examples only), @theuxbite (92/92,
synthetic-demo caveat), @teseriadev (30/30, rankings are opinion, creator
stats not adopted). Plus 40 accounts studied in the 2026-12-21 five-hour
polish, more in daily runs, and official-source verification against HIG,
Material 3, Android, Flutter, WCAG 2.2 and GitHub design-system repos.

Only backlog item: @appbrainy (before/after redesign studio) reels are
0/200 watched, 26/200 transcripts — downloads are login-walled ("Instagram
sent an empty media response"), never bypassed. Its 100/100 redesign carousel
covers are frame-read and frame-confirmed; slides 2–8 were not retrieved, so
states/motion/accessibility/metrics for that account remain gaps. Retry on a
changed condition, not daily: retries Dec 28–Jan 1 were 5 identical
empty-media failures (2027-01-01: 0/3 again). On 2026-12-31 discovery
halted on a substring-detected "429" whose raw payload was not retained;
2027-01-01 proved that detector false-positives on "429" inside a success
payload URL — a 429 stop now requires an error response, and the full raw
response is saved before screening.

## Verified platform state (recheck before quoting as current)

As of 2026-12-31: Compose 1.13.1 / Material3 1.5.0 / BOM 2026.12.00, Flutter
3.50.4 / Dart 3.14.4, material_ui 1.14.0, WCAG 2.2 AA. Settled numbers:
tap targets 44pt iOS / 48dp Android; reading body 16, 14 is dense secondary;
M3 elevation 0/1/3/6/8/12dp and nav bar 64/80dp verified 2026-12-23; M3
spring tokens and text-field 56dp (= MinHeight floor, not a token) verified
2026-12-24; adaptive icon safe zone 66dp, not 72. Still do-not-quote: iOS
tab/nav bar height (HIG publishes none), accessibility trait enumeration,
notification auto-dismiss seconds, iOS grouping threshold, Compose Style API
benchmarks. Paywall/permission/biometric/card rules are partly synthesis —
no direct paywall-teaching account was found.

## Latest additions (2027-01-02)

- Daily loop (`references/daily-2027-01-02-pull-to-refresh-account-closed.md`):
  author account finished 14/16 downloaded, 252 frames, 11 voiceovers +
  3 music-only, 2 unavailable — closed 61/64 watched, corroboration only,
  no new IG rule (600ms auto-advance presentation pacing and glass-mask
  headline rejected; Inter Tight correction). GitHub/docs: no new stable
  releases since 2027-01-01; pull-to-refresh contract added (never stands
  alone, same-frame state, legible cancellable threshold, placement=scope,
  empty still refreshes, announce once/failure keeps data). Eval 29/188.
  Drift push landed first today: `c4b18c7` (anti-AI-made, daily Jan 1,
  premium microinteractions, production-ready prompts, app-engineering).

## Previous additions (2027-01-01)

- Daily loop (`references/daily-2027-01-01-technique-contrast-banner-datepicker.md`):
  new author account 47/48 reels downloaded, ~800 frames read, 17 voiceovers
  + 30 music-only, 16 remain (web/AI-workflow heavy — principles only):
  technique-contrast anti-clone audit, hero-detail budget, metaphor-before-style,
  mascot state contract, physics sentence. GitHub/docs: no releases since
  Dec 31; Polaris banner contract (placement=scope, announce by tone, focus
  only post-submit) and M3/Flutter date-picker variant by temporal distance
  (DOB input-first, docked ≥840dp; day-cell dp do-not-quote). Eval 28/182.

- Five Claude website-design tools verified at official docs/repos
  (`references/claude-website-design-tools-five.md`): Astryx, Hairline,
  Unslop, Hallmark, 21st MCP — five species, not five plugins; 21st MCP
  (formerly Magic) uses OAuth with no API key on the recommended route, old
  keys reset. For Compose/Flutter they translate to principles only; install
  none. Unverified: Astryx current version, 21st paid prices and component
  licence terms, Claude plan pricing. Eval case 27.
- Anti-AI-made 10 instructions, watched+listened, merged with the user's App
  Design Playbook (`references/anti-ai-made-10-instructions.md`): per-prompt
  acceptance criteria, a combined Compose/Flutter audit prompt, and a final
  ship-gate checklist. Next promised application: the 10-point audit of
  MyMuslimLife and ARFIX screens.

## Open gaps

- Fresh-context independent eval run (27 cases, with vs without skill) and
  trigger-rate runs — protocol in `references/hour5-eval-sharpening.md`, needs
  clean contexts; no scores exist for it and none may be claimed.
- @appbrainy reels 0/200 (above).
- GitHub sync: drift push verified `c4b18c7` on 2027-01-02 (10 files:
  anti-AI-made, daily Jan 1, premium microinteractions, production-ready
  prompts, app-engineering, SKILL/PROGRESS/history, evals). Today's daily
  batch pushes after this update; never claim sync until its SHA verifies.

## Detail Files

- `PROGRESS-history.md` — the full day-by-day log, 2026-12-21 to 2027-01-01:
  per-hour and per-day accounts studied, frames/voiceovers counted, rules
  learned, push attempts. Open it to trace how a rule or reference was added;
  this file wins where the log is superseded.
- `references/designer-thought-process.md` — the requirement-first design
  process and 21 proven examples. Open before designing or reviewing a screen.
- `references/designer-mindset-requirements-user-thought.md` — watch+listen
  coverage and the 12 evidence-counted patterns, caption errors killed.
- `references/hour2-platform-specs-ios-android.md` — verified HIG/Material 3
  numbers with unverified items flagged. Open before quoting official specs.
- `references/component-code-recipes.md` — component anatomy, states and code
  for 5 stacks. Open when building a named component.
- `references/jetpack-compose-flutter-pro.md` — Compose/Flutter tokens,
  modifier order, animation and semantics depth.
- `references/daily-2026-12-22-*.md` … `daily-2026-12-31-*.md` — one file per
  daily run: that day's rules with watched/listened and official evidence.
- `references/*-complete-account.md` — whole-account studies (animation
  settling, light/dark, super-app, AI-first, portfolio, before/after).
- `references/claude-website-design-tools-five.md` and
  `references/anti-ai-made-10-instructions.md` — the 2027-01-01 additions.
- `references/ride-hailing-map-flutter.md`,
  `references/fashion-variant-picker-commerce.md` — single-flow studies
  (map+sheet ride tiers/tracking; size-picker stock states), anatomy from
  on-screen text, no screenshots exposed.
- `references/hour1-*.md` … `references/hour5-*.md` — five-hour-polish
  evidence digests and official-source verification; superseded counts and
  unverified flags are corrected in this file and later daily references.
- `references/hour5-eval-sharpening.md` — eval protocol for the owed
  fresh-context run.

- 2027-01-02: user-shared reel + its Part 2 watched+listened (2 reels, 36 frames, 2 voiceovers). Added references/premium-microinteractions-named-numbered.md (20 patterns judged adopt/guardrail/reject for Compose/Flutter, hold-to-confirm corrected off payments, sensor/glass gimmicks rejected) + SKILL.md section. Pushed in drift batch c4b18c7 on 2027-01-02.
- 2027-01-02: user-shared prompts site deep-read all 24 pages (premium 2, three-jobs, production-ready 1-9, concepts 12). Added references/production-ready-premium-agent-prompts.md + references/app-engineering-concepts-12.md, paraphrased+corrected Flutter/zero-budget judged, SKILL.md index. Pushed in drift batch c4b18c7 on 2027-01-02.
- 2027-01-02 daily loop: account closed 61/64 (14/16, 252 frames, 11 voiceovers), no new IG rule; pull-to-refresh contract from official docs, eval 29/188, contrast 14/14.
