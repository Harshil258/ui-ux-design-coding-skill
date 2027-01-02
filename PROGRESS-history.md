# UI/UX Design Coding skill — how it was built, 2026-12-21 to 2027-01-01

Provenance summary, not current state. What the skill contains now, its
coverage, gaps and push status live in `PROGRESS.md` in this directory, which
wins wherever this summary or the chronology detail file is superseded
(intermediate eval/screenshot/package counts, retired unverified numbers,
push notes). Additions after 2027-01-01 are recorded in `PROGRESS.md`, not
here. Open the chronology detail file only to trace exactly what a given
hour or day watched, listened to, counted, or attempted.

## The bar and the mandate

Built 2026-12-21 for an Android developer working in Jetpack Compose and
Flutter, as a skill other AI agents can use. The user's standard, set that
day: everything defined deeply and properly with proof — motion needs
frames/sequences and values, not names — and gaps flagged, never papered
over. Every change is pushed to the private GitHub repo
`Harshil258/ui-ux-design-coding-skill`, kept up to date daily. When the user
shares a post, reel or account, the standing rule is to go deep on it and
its whole account, sharpen the skill, and return a usable skill/guide only —
no post links or social metadata.

## 2026-12-21: five-hour polish, then complete accounts

The first five hours audited the draft (motion without frames or specs,
vague definitions, contradictions, one code block, no evals), studied 40
Instagram accounts, verified specs against official Apple HIG and Material 3
pages, and built the machinery that still runs: `scripts/contrast.py`
(it caught a success colour at 3.30:1 and forced a fix; palette 14/14 AA),
`scripts/token_lint.py`, component code recipes for five stacks, a motion
spec schema, a verification loop, and `evals/` (started 10 cases / 68
assertions). The only scored eval run ever made is from hour 4: simulated
with-skill 19/21 vs baseline 12/21; its two failures produced the forms
accessibility contract. A fresh-context independent eval was never run —
inherited context cannot simulate independence — and no scores exist for it.

Two honesty limits from that day still apply. Instagram CLI surfaces exposed
no video URL, so early motion evidence is thumbnails and described sequences,
not frame strips. And no direct paywall-teaching account was found, so
paywall/permission/biometric/card rules are partly synthesis, marked as such.

The rest of 2026-12-21 went to whole-account and single-flow studies, each
landing as a reference file: @zeepalm.labs animation/settling (80 reels;
spring named in ~4/80, durations are reconstruction), @flutteryourway
light/dark (140 posts; its light-vs-dark caption was actually an uncontrolled
AI-vs-human split, which produced the comparison-validity rule), the
before/after redesign studio, a ride-hailing Flutter flow and a fashion
size-picker (both anatomy from on-screen text, no screenshots exposed).
That evening an audit found Compose nearly absent despite the skill's
promise, producing the Jetpack Compose + Flutter pro reference and
`scripts/build_package.py` for deterministic single-file + zip packaging.

## 2026-12-23: caption reading is not learning

The turning point. The user corrected the method: watch and listen to the
videos properly, understand all reels from all accounts and what the user
thinks; a designer understands the app's requirement and designs
accordingly; the skill needs its own thought process with proven examples so
generated UIs get sharper from past experience. The super-app redesign
account was redone by watching (25/28 redesign reels, 200 frames, 18
voiceovers), `references/designer-thought-process.md` was written around
requirement → user thought model → competition budget → settling order →
verify like a user, and a watch+listen pass covered ~1,640 videos and ~270
transcripts across previously caption-read accounts. Caption claims that
frames contradict have been killed ever since; frames are trusted. The daily
auto-improve job was updated the same night: watch+listen mandatory, backlog
accounts before new ones, push local drift first.

## Daily auto-improve, 2026-12-22 to 2027-01-01

Each daily run followed the same shape: work the backlog or a new author
account — by downloading reels sequentially, reading contact-sheet frames
and transcribing voiceovers locally once the 2026-12-23 method change
landed — check GitHub design-system repos and
official HIG / Material 3 / Android / Flutter / WCAG sources; add one dated
reference file, a `SKILL.md` section, a proven example in the thought
process (20 by 2026-12-31), and one eval case — evals grew 10/68 to
28 cases / 182 assertions by 2027-01-01, trigger queries 20 to 26. Contrast
14/14 and a clean token lint were re-verified on essentially every run, and
packages were rebuilt after changes; current counts are in `PROGRESS.md`.

Coverage milestones, in completion order: @ui_gradient 275/275 on
2026-12-27 — but it is a repost/curation account, so its reels are curated
examples, never author evidence or consensus. @theuxbite 92/92 on
2026-12-29, with a synthetic-demo caveat (82 teaching / 9 meme / 1 music).
@teseriadev 30/30 on 2026-12-30; its A/B rankings are argued opinion and
creator stats were not adopted. Whole-account studies in the same period:
AI-first product design (180/181 videos, 2026-12-24) and portfolio
presentation (27/28 reels, 361/361 covers, 2026-12-26). The last account
started, @uiux_kris on 2027-01-01, stood at 47 downloaded of 64 listed,
16 remaining, web/AI-workflow heavy so principles only.

The one remaining backlog item is @appbrainy, the before/after redesign
studio: reels 0/200 watched, 26/200 transcripts, because downloads are
login-walled ("Instagram sent an empty media response") and were never
bypassed. Its 100/100 redesign carousel covers were frame-read on
2026-12-25 and frame-confirmed the system (one hero, colour rationing,
chrome deletion, state drawn as object, quiet row never banner); slides 2–8
were not retrieved, so that account's states/motion/accessibility/metrics
remain gaps. After five identical empty-media failures (2026-12-28 to
2027-01-01), daily retries were paused: retry only on a changed condition.

A related detector lesson: on 2026-12-31 discovery halted on a
substring-detected "429" whose raw payload was not retained. On 2027-01-01
the same detector false-alarmed on "429" inside a success payload URL. A 429
stop now requires an error response, and the full raw response is saved
before screening.

## Numbers verified, numbers retired

Official-source verification repeatedly retired earlier do-not-quote flags;
do not resurrect them from the chronology. Adaptive icon safe zone was
corrected 72→66dp (2026-12-21). M3 elevation 0/1/3/6/8/12dp and nav bar
64/80dp verified 2026-12-23. M3 spring tokens verified and text-field 56dp
settled as a MinHeight floor, not a token, 2026-12-24. Flutter
`material_ui` Expressive (Springs tokens, LoadingIndicator, scrim 32%),
shape library 35 and WCAG 2.4.12/3.2.6/3.3.9 verified 2026-12-25.
Notification and Live Activity limits (four action buttons max, attributes
≤4KB, APNs ≤4096 bytes) and the Apple label rule (labels carry no control
type/state) retired 2026-12-27 to 2026-12-31. Version pins as of
2026-12-31 — Compose 1.13.1 / Material3 1.5.0 / BOM 2026.12.00, Flutter
3.50.4 / Dart 3.14.4, material_ui 1.14.0, WCAG 2.2 AA — recheck before
quoting as current. Still do-not-quote:
iOS tab/nav bar height (HIG publishes none), accessibility trait
enumeration, notification auto-dismiss seconds, iOS grouping threshold,
Compose Style API benchmarks.

## 2027-01-01: user-shared additions

Five Claude website-design tools (Astryx, Hairline, Unslop, Hallmark, 21st
MCP) were verified at official docs/repos: five species, not five plugins;
21st MCP, formerly Magic, uses OAuth with no API key on the recommended
route and old keys were reset. For Compose/Flutter they translate to
principles only — install none. Unverified and do-not-quote: Astryx current
version, 21st paid prices and component licence terms, Claude plan pricing.

The anti-AI-made 10 instructions were watched and listened to, then merged
with the user's App Design Playbook into one reference with per-prompt
acceptance criteria, a combined Compose/Flutter audit prompt and a final
ship-gate checklist.

## Push history: drift is the recurring failure

Local work repeatedly ran ahead of GitHub, and the chronology's push notes
are only true for their day. 2026-12-22: 19 reference files had never been
in a sync push, fixed with a full text snapshot. 2026-12-23: the
watched-verification push approval timed out. 2026-12-25: three push
attempts were interrupted by service restarts, then the push landed later
that evening (`69ac7ce`). 2026-12-29, 30 and 31: every push attempt was
interrupted the same way, remote verified still `32ad067` after each,
nothing landed, sync record not appended — local ahead by three days. That
drift was cleared on 2027-01-01 by remote `4eb945b`, but the anti-AI-made
reference, its `SKILL.md` index line and that day's daily-loop work are
verified absent from `4eb945b`; two further push attempts that day were
interrupted and stopped after the second per rule. Never claim local and
GitHub are in sync until a push is verified on the remote; the current
pending state and manifest location are in `PROGRESS.md`.

## Detail Files

- `PROGRESS-history-chronology.md` — build detail for 2026-12-21 to
  2027-01-01, organized by study and run: accounts covered, frames and
  voiceovers counted, rule keywords per day, verification retirements and
  push attempts. Open with `muse.read` to trace how a rule, reference or
  eval case was added.
- `PROGRESS.md` — current state: contents and counts, standing learning
  rules, coverage, open gaps, pending push. Open first in any session.
- `references/designer-thought-process.md` — the requirement-first process
  and 20 proven examples. Open before designing or reviewing a screen.
- `references/designer-mindset-requirements-user-thought.md` — the
  2026-12-23 watch+listen coverage and 12 evidence-counted patterns.
- `references/hour1-*.md` … `references/hour5-*.md` — five-hour-polish
  evidence digests and official-source verification; early unverified flags
  there are corrected by the retirements above.
- `references/hour5-eval-sharpening.md` — protocol for the still-owed
  fresh-context independent eval run.
- `references/*-complete-account.md` — whole-account studies (animation
  settling, light/dark, super-app, AI-first, portfolio, before/after).
- `references/daily-2026-12-22-*.md` … `daily-2027-01-01-*.md` — one file
  per daily run with that day's rules and their watched/listened and
  official evidence; the daily rules themselves live there, not in this
  summary.
- `references/claude-website-design-tools-five.md` and
  `references/anti-ai-made-10-instructions.md` — the 2027-01-01 additions.
