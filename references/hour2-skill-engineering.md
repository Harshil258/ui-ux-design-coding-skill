# Hour 2 — skill engineering: scripts, evals, description triggering

Date: 2026-12-21 (IST). Built and tested this hour: `scripts/contrast.py`,
`scripts/token_lint.py`, `evals/evals.json` (10 cases, 68 assertions),
`evals/trigger-evals.json` (20 queries), `evals/README.md`.
SKILL.md / PROGRESS.md untouched (main agent applies §5).

## 1. New guidance beyond the hour-1 audit

Hour 1 already covered: directory layout, frontmatter limits, 3-tier
progressive disclosure, description = what+when+triggers, eval loop outline.
What is new / sharper this hour:

### Description triggering (agentskills.io, read in full)
- **Imperative, not descriptive**: "Use this skill when…" beats "This skill
  does…". The agent is deciding whether to act; tell it when to act.
- **User intent, not implementation**: match what the user asked for
  ("looks messy", "doesn't convert"), not internal mechanics ("8pt grid").
- **Err pushy**: explicitly list contexts where the user does *not* name the
  domain ("even if they don't explicitly mention…"). Under-triggering is
  the common failure; but add a "Do not use for…" boundary for near-misses.
- Agents often skip skills for trivial one-step tasks even with a perfect
  description — that is expected, not a description bug.
- Description budget: in at least one client the skill listing scales with
  context (~1%) and descriptions of least-used skills get dropped first
  when it overflows — another reason to front-load trigger words and stay
  well under the 1024-char cap (recommended text below is 673 chars).

### Trigger evals (the measurable part)
- ~20 queries: 8–10 should-trigger, 8–10 should-not. Vary phrasing
  (formal/casual/typos), explicitness (names domain vs describes need),
  detail (terse vs context-heavy), complexity (buried in a larger chain).
- Negatives must be **near-misses** sharing keywords (for this skill:
  "optimize this SQL query, the dashboard loads slowly", "announce our new
  dark mode feature on Instagram") — obviously-irrelevant negatives test
  nothing.
- Run each query **3 times**, compute trigger rate; should-trigger passes
  > 0.5, should-not passes < 0.5 (nondeterminism is real).
- **Train/validation split ~60/40**, fixed across iterations, proportional
  mix in both. Tune description on train failures only; select best
  iteration by validation pass rate. Never paste keywords from failed
  queries into the description — generalize to the category (overfitting).
- ~5 iterations usually enough; finish with 5–10 fresh queries never used
  in tuning as an honest generalization check.
- Implemented: `evals/trigger-evals.json` (10 + 10, near-misses included).

### Output evals (skill-creator schema + grading discipline)
- Schema: `{skill_name, evals: [{id, prompt, expected_output, files[],
  assertions[]}]}`. `expected_output` is grader context, not scored
  verbatim. Assertions added after prompts; draft them while runs execute.
- Baseline for improving an existing skill = snapshot of the **old**
  version (`old_skill/`), not no-skill. Spawn with/baseline runs in
  parallel, same turn.
- Grading file per run: assertions as `{text, passed, evidence}` — exact
  field names matter to viewers. Aggregate pass_rate/time/tokens as
  mean ± stddev plus the **delta**; capture tokens/duration from run
  notifications into `timing.json` immediately (unrecoverable later).
- **Non-discriminating assertions measure nothing**: if an assertion
  passes 100% with and without the skill, sharpen or delete it.
- Assertions must grade the **task outcome**, never process ("read
  SKILL.md", "ran the script") — baseline is graded on the same assertions,
  so process assertions fake the delta. All 68 assertions in
  `evals/evals.json` follow this.
- Subjective quality (does it *feel* premium) gets qualitative rubric
  review alongside assertions; don't force fake exact-match checks.
- Keep an eval suite per maintained skill; run before/after every change.

### Scripts / allowed-tools
- Division of labor: **script does deterministic work, model does judgment**
  (contrast math and token scanning are exactly this). Scripts cost only
  their output until invoked. Document dependencies, fail with clear
  messages, justify constants (both scripts here: stdlib only, constants
  cite SKILL.md tokens, exit codes 0/1/2).
- `allowed-tools` is a **grant**, applied even in non-interactive runs in
  untrusted folders in some clients — list only tools the body actually
  invokes, or omit it. Recommendation for this skill: omit (it needs
  normal read/write/bash anyway); never add it casually.

Sources (read via search/open text fetch, 2026-12-21):
- https://agentskills.io/skill-creation/optimizing-descriptions
- https://skillhub.build/anthropics/skills/skill-creator/
- https://cache.directory/skills/anthropic-skill-creator/
- https://agentscamp.com/guides/skills/claude-code-skills-best-practices
- https://raw.githubusercontent.com/NVIDIA/SkillEvaluator/f469462369404fa9d18c9372feccd32bfb9dbbbb/skills/skillevaluator/references/tier3-datasets.md
- https://bmad-builder-docs.bmad-method.org/reference/eval-format/

## 2. scripts/contrast.py — built + tested

CLI: `contrast.py <fg> <bg> [--json]` prints ratio + AA/AAA pass/fail for
normal and large text; `contrast.py --pairs` audits the 14 token-palette
pairs from SKILL.md (text pairs need 4.5:1, accent-on-bg UI pairs 3.0:1).
Exit 0 pass / 1 fail / 2 input error. Stdlib only.

Real output:

```
$ python3 scripts/contrast.py '#14181F' '#F7F8FA'   # exit 0
#14181F on #F7F8FA: 16.75:1
  PASS  AA normal text (>= 4.5:1)
  PASS  AA large text / UI (>= 3.0:1)
  PASS  AAA normal text (>= 7.0:1)
  PASS  AAA large text (>= 4.5:1)

$ python3 scripts/contrast.py '#16A34A' '#FFFFFF'   # exit 1
#16A34A on #FFFFFF: 3.30:1
  FAIL  AA normal text (>= 4.5:1)
  PASS  AA large text / UI (>= 3.0:1)
  FAIL  AAA normal text (>= 7.0:1)
  FAIL  AAA large text (>= 4.5:1)

$ python3 scripts/contrast.py --pairs                # exit 1
pair                       fg        bg          ratio   need  verdict  role
light ink on bg            #14181F   #F7F8FA    16.75:1  4.5:1  PASS     body text
light ink on surface       #14181F   #FFFFFF    17.79:1  4.5:1  PASS     body text
light muted on bg          #6B7280   #F7F8FA    4.55:1  4.5:1  PASS     meta/label text
light muted on surface     #6B7280   #FFFFFF     4.83:1  4.5:1  PASS     meta/label text
white on accent            #FFFFFF   #2563EB     5.17:1  4.5:1  PASS     primary button label
accent on bg               #2563EB   #F7F8FA     4.86:1  3.0:1  PASS     icon/large/UI only
accent on surface          #2563EB   #FFFFFF     5.17:1  3.0:1  PASS     icon/large/UI only
danger on surface          #DC2626   #FFFFFF     4.83:1  4.5:1  PASS     error text
success on surface         #16A34A   #FFFFFF     3.30:1  4.5:1  FAIL     success text
dark ink on bg             #F2F4F7   #0E1116    17.16:1  4.5:1  PASS     body text
dark ink on surface        #F2F4F7   #171C24    15.52:1  4.5:1  PASS     body text
dark muted on bg           #A0A6AE   #0E1116     7.71:1  4.5:1  PASS     meta/label text
dark muted on surface      #A0A6AE   #171C24     6.97:1  4.5:1  PASS     meta/label text
white on accent (dark)     #FFFFFF   #2563EB     5.17:1  4.5:1  PASS     primary button label

13/14 palette pairs pass their required level.
```

**Finding (action for main agent):** `--success:#16A34A` fails AA as text
on white (3.30:1). Fix options, verified with the script: darken token to
`#15803D` (5.02:1, AA pass) or `#166534` (7.13:1, AAA pass), or keep
#16A34A for icons/fills only and state that. Also `muted #6B7280` on
`bg #F7F8FA` passes at 4.55:1 — technically AA, zero headroom; any
transparency/overlay under muted text breaks it. Bad input (`blue`)
exits 2 with a helpful message.

## 3. scripts/token_lint.py — built + tested

CLI: `token_lint.py <file.css|.tsx|.jsx> [--json] [--allow-half]`.
Checks spacing (8pt grid), radius {0,8,12,16,20,999}, durations
{120,150,200,250,300}ms (+1200 shimmer), and `linear` easing (allowed
only on shimmer/skeleton/progress lines). Scans CSS declarations,
inline/RN style objects (bare numbers), and Tailwind classes
(p-3=12px, rounded-md=6px, duration-180). Exempts font-size, border-width,
shadows, %, var(--token), comments. Exit 0 clean / 1 violations / 2 IO.

Real output on `/tmp/uiux-hour2/sample.css` (exit 1; note line 4 font-size
17px + 1px border correctly NOT flagged, line 5 clean sheet not flagged):

```
sample.css: 8 off-token value(s)
  line 2: [radius] border-radius: 10px — 10px not in radius set 0/8/12/16/20/999(pill); nearest 8px
  line 2: [spacing] margin: 10px — 10px is off the 8pt grid; nearest on-scale 8px (scale: 0/8/16/24/32/40/48)
  line 2: [spacing] padding: 18px — 18px is off the 8pt grid; nearest on-scale 16px (scale: 0/8/16/24/32/40/48)
  line 3: [duration] transition: ...180ms — 180ms not in duration set 120/150/200/250/300ms; nearest 200ms
  line 3: [easing] transition: ...linear — linear easing reads mechanical; use ease-out cubic-bezier(.22,1,.36,1) (linear only for skeleton shimmer / progress)
  line 3: [radius] border-radius: 14px — 14px not in radius set 0/8/12/16/20/999(pill); nearest 12px
  line 3: [spacing] padding: 13px — 13px is off the 8pt grid; nearest on-scale 16px (scale: 0/8/16/24/32/40/48)
  line 3: [spacing] padding: 20px — 20px is off the 8pt grid; nearest on-scale 16px (scale: 0/8/16/24/32/40/48)
```

Real output on `/tmp/uiux-hour2/sample.tsx` (exit 1; `px-6 py-2
rounded-xl duration-200`, `padding:16`, `borderRadius:16/12`, `height:48`
correctly NOT flagged):

```
sample.tsx: 6 off-token value(s)
  line 2: [duration] duration-180 — 180ms not in duration set 120/150/200/250/300ms; nearest 200ms
  line 2: [radius] rounded-md (6px) — not in radius set 0/8/12/16/20/999; use rounded-lg (8), rounded-xl (12), rounded-2xl (16) or rounded-full (pill)
  line 2: [spacing] Tailwind -3 (12px) — off the 8pt grid; use an even step (2=8px, 4=16px, 6=24px, 8=32px)
  line 2: [spacing] Tailwind -5 (20px) — off the 8pt grid; use an even step (2=8px, 4=16px, 6=24px, 8=32px)
  line 6: [spacing] marginTop: 10 — 10px is off the 8pt grid; nearest on-scale 8px (scale: 0/8/16/24/32/40/48)
  line 8: [duration] duration: 220 — 220ms not in duration set 120/150/200/250/300ms; nearest 200ms
```

Clean file: `clean.css: clean — all spacing/radius/duration values on
token scale.` (exit 0). Missing file exits 2 with error message.
Known limit: line scanner, not a parser — multi-line shorthand values and
computed values (calc(), template literals) are not resolved; that is
acceptable for catching hand-typed off-scale literals.

## 4. evals/ — built

- `evals/evals.json`: 10 realistic prompts (RN login, messy dashboard
  review, dark-mode conversion, paywall, empty/loading/error, checkout
  form errors, bottom sheet, onboarding, Flutter settings fix, landing
  hero), 6–8 assertions each, 68 total, numeric thresholds throughout
  (≥44/48 targets, one primary, ≥4.5:1, 200–300ms ease-out, states,
  reduced motion). Valid JSON (verified).
- `evals/trigger-evals.json`: 10 should-trigger + 10 near-miss
  should-not-trigger queries. Valid JSON (verified).
- `evals/README.md`: schema, assertion rules (numeric, outcome-not-process,
  discriminating), and the full run protocol (parallel with/baseline,
  grading.json fields, delta, 3× trigger rate, 60/40 split).

## 5. Recommended frontmatter / description (main agent to apply)

Portable Agent Skills frontmatter (exact YAML; description 673/1024 chars,
imperative + pushy + near-miss boundary, trigger words front-loaded).
Note the hour-1 caveat: Muse custom skills keep metadata in `skill.yaml`
beside a frontmatter-free SKILL.md — so locally, put this same description
text into `skill.yaml`'s `description:`; use the YAML block below only for
a portable export. Also fix the name mismatch while there: directory is
`ui-ux-design-coding`, skill.yaml says `ui_ux_design_coding`.

```yaml
---
name: ui-ux-design-coding
description: >-
  Use this skill when building, coding, reviewing, or fixing any mobile
  app or web interface — screens, dashboards, forms, paywalls, onboarding,
  bottom sheets, settings, empty/loading/error states, dark mode, or
  motion/animation — even if the user only says a screen looks messy,
  amateur, or doesn't convert. Provides design tokens (8pt spacing,
  radius, type, color), component anatomy and states, motion specs with
  duration/easing, accessibility rules (44pt targets, WCAG contrast),
  code for React Native, Flutter, SwiftUI, Kotlin Compose, Tailwind and
  CSS, and a scored review rubric. Do not use for backend APIs, database
  schema, logo design, marketing copy, or analytics.
---
```

Deliberately omitted: `allowed-tools` (a grant; this skill needs no
pre-approved tools beyond normal read/write/bash — see §1).

Suggested SKILL.md verification-loop additions (exact lines):

```markdown
- Run `python3 scripts/contrast.py --pairs` after any token/color change;
  every text pair must pass AA (≥4.5:1). Check ad-hoc pairs with
  `python3 scripts/contrast.py '<fg>' '<bg>'`.
- Run `python3 scripts/token_lint.py <file>` on produced CSS/TSX/JSX;
  zero off-token spacing/radius/duration values before shipping
  (`--allow-half` only if the project system uses a 4px half-step).
- Evals live in `evals/` (output quality + trigger queries); see
  `evals/README.md` for the with-vs-baseline run protocol.
```

And the token fix from §2: `--success:#16A34A` → `#15803D` for text use
(5.02:1 on white), keeping #16A34A only for icons/fills if preferred.
