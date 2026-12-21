# Hour 1 audit — ui-ux-design-coding + GitHub skill-authoring research

Date: 2026-12-21 (IST). Scope audited: `SKILL.md` (118 lines, ~2.1k tokens),
`skill.yaml` (5 lines), 3 reference files (825 lines total, ~15.5k tokens),
20 screenshots (3.8 MB). No files were restructured in this pass; this is the
findings + plan document.

## Verdict in one paragraph

The skill is a strong *rule digest* and a weak *executable method*. Its
repeated-system rules (8pt grid, one primary action, nested radius, 48px
targets, ease-out 200–300ms, skeleton-over-spinner) are concrete and
evidence-tagged. But the motion catalogs are names without frames or
parameters, several core terms are undefined or self-contradictory, there is
almost no code beyond one token block, the process section is 4 lines with no
verification loop, and there are zero evals. An agent following it can recite
rules but cannot reliably *produce and check* a screen. The fix is not more
rules — it is (1) a motion spec schema with start/mid/end frames, (2) domain
references with code, (3) scripts for the checkable rules, and (4) evals.

---

## 1. Inventory as found

```
ui-ux-design-coding/
├── SKILL.md            118 lines, 1 code block (CSS tokens)
├── skill.yaml          name/title/description/category/include_in_prompt
├── references/
│   ├── patterns-navigation-motion-components.md   395 lines, 264 bullets, 0 code blocks
│   ├── color-forms-tools-process.md              284 lines, 247 bullets, 0 code blocks
│   └── palettes-landing-conversion.md            146 lines, 112 bullets, 0 code blocks
└── screenshots/        20 JPGs, 3.8 MB, no index/captions
```

What is already good (keep):

- Evidence discipline in references: `[SYSTEM]` vs `[one-off]` tags, recurrence
  counts, and an explicit conflict note (pop-up 0.3–0.6s vs 200–300ms rule).
- SKILL.md is short (118 lines, well under the 500-line guidance) and leads
  with tokens instead of prose.
- Numeric anchors exist for the core system: 8/16/24 spacing, 24px card pad,
  48px targets, 0.96 press scale, 40ms stagger, 4.5:1 contrast.
- References are one level deep from SKILL.md, as progressive disclosure wants.

## 2. Gap A — Motion examples lack frames (the biggest gap)

### 2.1 Catalogs are name lists, not specs

Counted motion patterns named across the skill: scroll pt1 (8) + scroll pt2 (8)
+ scroll/hero pt3 (16) + page transitions (8) + pop-up entrances (8) + delete
(6) + animated icons (8) + typing (6) + full-screen menus (8) = **~76 named
patterns**. For almost all of them the entire definition is one line of the
form "Name: vibe phrase; use case." Examples:

- "Tilt in: cards flip up as they enter; adds depth to galleries."
- "Mask reveal: images wipe into view; polished entrance for portfolio images."
- "Liquid blob: playful fluid moment."
- "Curtain drop: calm and predictable entrance."

Missing for every pattern: trigger (on load / on scroll into view at what
threshold / on tap / on scroll position), animated properties with start and
end values (translateY px, opacity, scale, blur px, clip-path), duration,
easing curve, stagger, exit/reverse behavior, interruptibility, what happens
on re-entry (replay once vs every time), reduced-motion fallback, and code.
Only ~6 motion numbers exist in the whole skill (200–300ms, 0.96, 40ms,
200ms toggle, <1s hero/typing, 4px hover lift). An agent asked for "stacking
cards" or "circle reveal" must invent every parameter — exactly the
inconsistency a skill exists to prevent.

### 2.2 Screenshots cannot teach motion

Verified by viewing: `02-scroll-animations…jpg` is a single composite cover —
8 labeled phone stills, no start/mid/end states, no arrows, no values.
`03-ui-animation-tips…jpg` ("Cheap → Premium, 5 motion fixes") shows two
visually identical stills; the entire difference is temporal, so the frame
carries zero information. The same applies to 04 (scroll), 06 (page
transitions), 14 (loaders): single frames of time-based behavior.

Further screenshot problems:

- No index mapping screenshot → rule/pattern; SKILL.md lists the folder once
  ("20 reference frames") with no per-file caption, so an agent cannot know
  which image to open for which task, and likely opens none or all 20.
- Filenames are truncated mid-word (`…8-more-scroll-effects-for.jpg`),
  carry no topic slug usable for retrieval, and there is no alt text,
  source, date, or license note.
- Coverage skew: buttons ×3, cards ×2, side nav ×2; no frames for forms,
  typography, spacing before/after detail, empty/error states, or dark-mode
  elevation steps.

Fix (see §7): per-pattern frame strips (start/mid/end stills or a short
annotated sequence) plus a spec table; screenshots become `assets/` with an
index in the motion reference, each captioned with what to look at.

## 3. Gap B — Imprecise and contradictory definitions

### 3.1 Undefined load-bearing terms

Word counts across SKILL.md + references: "clear" 23, "soft" 17, "calm" 17,
"premium" 15, "playful" 10, "quiet" 9, "expensive" 9, "feel" 12. None is
operationally defined. "Quiet secondary layer," "soft depth," "expensive
look = restraint," "calm default" are the *decision criteria* an agent must
apply, yet each is defined only by example or not at all. Every such term
needs a measurable proxy (e.g. quiet = muted token, ≤14px, weight ≤500,
contrast 4.5–7:1; soft shadow = blur ≥3× offset, alpha ≤0.10, tinted).

### 3.2 Direct contradictions / impossible specs

- **Type scale:** reference says "four sizes only: 14, 16, 20, 28"; SKILL.md
  tokens define seven sizes (12/13/14/16/18/24/31) and components use 13px
  labels, 18px titles, 31px display. Which wins is unstated.
- **Nested radius:** SKILL.md says card radius 16–20px, padding 24px, image
  radius = card radius − padding gap → negative radius. The formula only
  works when padding < outer radius; the skill's own defaults violate it.
  (Reference examples use 28/12 and 32−24=8, i.e. much larger outer radii.)
- **Button padding vs height:** reference one-off "16px vertical / 32px
  horizontal" padding + 16px label at 1.5 line-height = 56px, contradicting
  the 48px height system rule. Not flagged as a conflict (unlike the pop-up
  duration, which is — good model to copy).
- **8pt grid vs own tokens:** "every gap/padding/size snaps to multiples of
  8," but tokens include 13px, 18px, 31px, 44px, radius 12/20. Needs a scope
  statement (spacing only; type/radius/targets exempt) — currently an agent
  can "fix" correct values into wrong ones.
- **Dark background:** three different near-blacks (#0E1116 SKILL.md, #121417
  reference, #1B1B1B palette set) with no precedence.
- **Tailwind mapping drift:** `text-xs/sm/base/lg/xl/2xl` = 12/14/16/18/20/24,
  which does not match the token scale (13 label, 31 display missing);
  `rounded-xl/2xl` = 12/16 vs token 16–20 for cards.
- **60-30-10** is the most-repeated rule but never defined measurably: 60% of
  what — pixels, elements, screen area? On a dark dashboard vs a landing
  page? Without a measurement rule it is a vibe, and palette sets list
  hexes with no assigned roles verified against contrast (several, e.g.
  Fuchsia #FF00FF / Chartreuse #7FFF00 accents, will fail AA on their paired
  backgrounds; the "all six dark pairs pass WCAG AA" claim is unverified and
  no checker is provided).

### 3.3 Missing definitions entirely

- Breakpoints: "drag until it breaks" is the only rule; no default breakpoint
  values, container max-widths, or column/gutter numbers per range (only
  390/820/1440 examples).
- Elevation scale: one shadow token; no levels for dropdown/modal/toast,
  no z-index scale.
- Icon system: "same stroke 1.75" once; no sizes, no library, no
  icon+label spacing.
- Focus, hover, pressed, disabled, loading, error, empty, success states are
  *listed* as mandatory but only button states are specced; no token values
  for disabled opacity, error color usage, skeleton shimmer timing.
- Content rules: truncation, long names/numbers, localization/RTL, dynamic
  type / text scaling, image aspect ratios beyond 16:9 media cards.

## 4. Gap C — Missing code

- Exactly **one code block in the entire skill** (the token CSS). References:
  zero code fences across 825 lines. For a skill named "design *coding*,"
  there is no component code at all: no button/card/input/nav/table markup,
  no skeleton, no toggle, no bottom sheet, no toast.
- No framework decision guidance: when to emit plain CSS vs Tailwind vs
  React vs React Native; token file formats (CSS vars vs Tailwind config vs
  RN StyleSheet) beyond one mapping sentence.
- Accessibility is contrast + target size only. No semantics: roles, labels,
  `aria-expanded`/`aria-live`, focus trap/return for sheets and dialogs,
  keyboard order, visible-focus spec beyond the input ring, reduced-motion
  implementation (named once, never coded).
- No performance rules: animate transform/opacity only, `will-change`,
  image sizing/lazy-load, layout-shift budget — despite skeleton rules being
  motivated by layout shift.
- No assets/templates: no starter HTML, no token JSON, no component snippets
  an agent can copy instead of regenerating (and drifting) each time.

## 5. Gap D — Missing process

"Process for agents" is 4 numbered lines. Missing:

- **Intake:** what to establish before designing (platform, existing design
  system/tokens in the repo — which must win over this skill's defaults —
  brand constraints, content/data shape, density, dark mode required?).
- **Precedence rules:** existing project system > user brief > this skill;
  SYSTEM rules > one-off catalogs; what to do when catalogs conflict.
- **Workflow:** brief → tokens → layout → components → states → motion →
  verify, with the deliverable format at each step (code? screenshot?
  critique with scores?).
- **Review rubric is unusable as written:** "score each: spacing scale
  respected? …" — no scale (pass/fail? 0–2?), no weights, no pass threshold,
  no severity levels, no worked example of a scored review. (The references
  even cite an external "/audit scores 72/100" pattern the skill doesn't
  implement.)
- **No verification loop:** nothing tells the agent to render, screenshot at
  named viewports (e.g. 390/820/1440), compare against tokens, check
  contrast programmatically, or iterate. The before/after test is mentioned
  but not proceduralized.
- **Triggering overlap:** sibling skill `ui-spacing-design` covers a subset
  with a near-identical trigger ("designing, reviewing, or fixing any app
  screen…"). Neither skill states when to prefer which; description in
  `skill.yaml` ("Complete UI/UX design system…") has no "use when" triggers,
  no keywords (dashboard, form, dark mode, motion), and no negative triggers.

## 6. Gap E — Missing testing/evals

- No `evals/`, no test prompts, no expected outputs, no trigger tests, no
  regression check when rules change. Nothing proves the skill improves
  output vs no skill, or that it triggers on the right requests and stays
  silent on others (e.g. backend-only tasks).
- Reference files exceed the >100-line table-of-contents guidance (395/284/146
  lines, no TOC), so partial reads miss scope.
- References are organized by *source digest* (Part 1/2/3) not by task
  domain, so a forms task must load color+tools+process (284 lines) and a
  motion task loads navigation+components too. Duplication across files
  (60-30-10 ×3 files, dark mode ×3, one-primary-action ×3) invites drift —
  already visible in the type-scale and dark-bg contradictions.
- Tool/site lists (Mobbin, Relume, uiverse.io, plugin names, star counts)
  are time-sensitive, unverified, and mostly non-actionable for an agent;
  they age inside a file that should be durable rules. No dates or URLs.

## 7. GitHub research — how agent skills are authored

Sources actually read (search + open), 2026-12-21:

- Agent Skills specification (agentskills.io, mirrored on GitHub):
  https://github.com/justinhubbard37/agentskills-docs/blob/HEAD/specification.md
- Anthropic skill-authoring best practices (cached copy on GitHub, source
  platform.claude.com): https://github.com/jdutton/vibe-agent-toolkit/blob/HEAD/docs/external/anthropic-skill-authoring-best-practices.md
- Progressive-disclosure summary: https://github.com/brodyautomates/founders-kit/blob/HEAD/operating-system-skills/skills/os-optimizer/references/progressive-disclosure.md
- anthropics/skills examples via mirrors: frontend-design
  https://skillhub.build/anthropics/skills/frontend-design/ and skill-creator
  https://skillhub.build/anthropics/skills/skill-creator/
- Spec/evals structure summaries: https://skills.lc/wcgomes/agents-workspace/wcgomes-agents-workspace-skills-agents-skills-skill-md ,
  https://github.com/cheapsteak/cheapsteak-agent-plugins/blob/HEAD/plugins/skill-authoring-kit/skills/skill-authoring/SKILL.md ,
  https://skills.lc/Git-Fg/taches-principled-light/git-fg-taches-principled-light-skills-evaluating-skills-skill-md

### 7.1 Format (portable Agent Skills standard)

- A skill is a directory: required `SKILL.md` (YAML frontmatter + Markdown
  body); optional `scripts/` (executable code), `references/` (docs loaded on
  demand), `assets/` (templates/images/data used in output, not loaded into
  context), and by convention `evals/` (test cases).
- Frontmatter: `name` required, ≤64 chars, lowercase letters/numbers/hyphens,
  no leading/trailing/consecutive hyphens, must match the directory name;
  `description` required, ≤1024 chars, states **what it does and when to use
  it** with concrete trigger keywords, third person. Optional: `license`,
  `compatibility` (≤500 chars), `metadata`, `allowed-tools` (experimental).
- **Local-runtime caveat:** Muse custom skills deliberately differ — metadata
  lives in `skill.yaml` beside a frontmatter-free SKILL.md (per
  `/opt/muse/skills/custom-connector-setup/templates/skill/SKILL.md`). Do not
  "fix" this skill by adding frontmatter; instead apply the same *content*
  rules to `skill.yaml`'s description (what + when + triggers), and only add
  a portable export if the skill is ever shared outside Muse.

### 7.2 Progressive disclosure (the organizing principle)

Three loading tiers: (1) metadata only (~50–100 tokens/skill, always in
context — the description alone decides triggering); (2) full SKILL.md body
when triggered (keep <500 lines / <5k tokens); (3) references/scripts/assets
only when the body points to them and the task needs them (scripts cost only
their output). Corollaries: references one level deep from SKILL.md (no
reference→reference chains); reference files >100 lines get a table of
contents; split references by domain so only the needed file loads; never
duplicate content between SKILL.md and a reference; an unread bundled file is
a signal it is unnecessary or poorly signposted; concrete examples over
abstract rules; no time-sensitive info inline; consistent terminology;
workflows as clear steps; scripts solve problems rather than deferring,
handle errors explicitly, justify every constant (no "voodoo constants"),
and include validation/feedback loops for quality-critical steps.

### 7.3 Examples worth copying

- `anthropics/skills` **frontend-design**: instruction-only skill; tight
  description ("Guidance for distinctive, intentional visual design when
  building new UI or reshaping an existing one…"); body is a *process*
  (ground in subject → design principles → plan/review/build/critique), not a
  rule dump. Lesson: process + judgment criteria beat catalogs.
- `anthropics/skills` **skill-creator**: the eval loop — draft, write 2–3
  realistic test prompts, run each **with and without** the skill, draft
  pass/fail assertions while runs execute, grade, benchmark pass rate/time/
  tokens, revise from failures (general fixes, not test-specific), repeat;
  also description-trigger optimization. Best-practices checklist: **at least
  three evaluations**, tested across model tiers.
- Eval conventions from the ecosystem: `evals/evals.json` (prompts +
  expectations/assertions) and `evals/trigger-evals.json` (should-trigger /
  should-not-trigger queries); run with-skill vs baseline and grade the
  *delta*; subjective-output skills get qualitative rubric grading instead of
  exact-match assertions.

## 8. Concrete restructure plan

Target tree (Muse-native; mirrors the portable layout):

```
ui-ux-design-coding/
├── SKILL.md                  # method only: intake, precedence, workflow, rubric, routing table to references
├── skill.yaml                # description rewritten: what + when + triggers + non-triggers
├── references/
│   ├── tokens-and-layout.md        # tokens, spacing scope, type scale (one), breakpoints, elevation, z-index
│   ├── color-and-dark-mode.md      # 60-30-10 measurement rule, verified palettes, dark tokens
│   ├── components.md               # button/card/form/nav/table/chart specs + states matrix
│   ├── motion.md                   # motion system + per-pattern spec tables (schema below)
│   ├── accessibility.md            # contrast, targets, semantics, keyboard, focus, reduced motion
│   ├── code-recipes.md             # copy-paste CSS/Tailwind/RN snippets per component + motion
│   ├── review-rubric.md            # scored rubric, severity, worked example review
│   └── sources-and-tools.md        # dated, quarantined tool/site list (or delete)
├── assets/
│   ├── tokens.css / tokens.json / tailwind.tokens.js
│   ├── starter-screen.html
│   └── frames/                     # motion frame strips + captioned screenshots + INDEX.md
├── scripts/
│   ├── contrast.py                 # check fg/bg pairs vs AA, batch-verify palettes
│   ├── token-lint.py               # flag off-scale spacing/radius/duration in CSS/HTML
│   └── audit-screenshot.py         # (optional) viewport capture helper notes
└── evals/
    ├── evals.json                  # ≥5 output-quality cases with assertions
    └── trigger-evals.json          # trigger / non-trigger queries
```

### 8.1 SKILL.md rewrite (keep ≤ ~200 lines)

1. Trigger + non-trigger statement; precedence (project system > brief >
   skill; SYSTEM > catalog).
2. Intake checklist (platform, existing tokens, brand, content, density,
   dark mode).
3. Workflow: tokens → layout → components → states → motion → render &
   screenshot at 390/820/1440 → score with rubric → fix → re-check.
4. The 15 repeated-system rules, each with its measurable proxy (absorbing
   §3.1 definitions) and contradictions resolved (§3.2).
5. Routing table: "For X, read references/Y" — one level deep, domain-split.
6. Verification commands: run `scripts/contrast.py`, `scripts/token-lint.py`;
   state what "done" means (rubric ≥ threshold, no critical fails).

### 8.2 Motion spec schema (the core fix)

Every retained pattern gets one row/block with: **trigger · properties
start→end · duration · easing · stagger/delay · exit · replay · reduced-motion
fallback · frame strip (start/mid/end) · code recipe link**. Prune the ~76
names to a curated set (~24) the skill actually specs; move the rest to a
"names to ask for" appendix. Example of the target depth:

| Pattern | Trigger | From → To | Duration/easing | Exit / replay | Reduced motion |
|---|---|---|---|---|---|
| Fade-up reveal | enters viewport, threshold 0.15 | opacity 0→1, translateY 16px→0 | 300ms, cubic-bezier(.22,1,.36,1) | once only | opacity only, 0ms move |
| Delete collapse | after undo window / confirm | height auto→0, opacity 1→0, siblings translateY | 250ms ease-out | n/a | instant remove + toast |
| Circle reveal | tap on FAB/menu btn | clip-path circle 0→150% at tap point | 350ms ease-out | reverse on close | cross-fade 150ms |

Frame strips: 3 stills per pattern (t=0/mid/end) with property annotations,
stored in `assets/frames/`, indexed from `references/motion.md`. Existing 20
screenshots: caption each in `assets/frames/INDEX.md` (what to look at, which
rule it proves), rename descriptively, drop duplicates (3 button covers → 1).

### 8.3 Definitions & contradiction fixes

- One type scale (choose tokens' 12/13/14/16/18/24/31 *or* 14/16/20/28; state
  the other as example-only). Fix nested-radius defaults (card radius ≥
  padding + inner radius, e.g. outer 28 / pad 16 / inner 12, or scope the
  formula). Resolve button padding vs 48px. Scope the 8pt grid to spacing.
  One dark-bg token. Correct Tailwind mapping to match tokens.
- Define quiet/soft/premium/calm/playful with numeric proxies or delete the
  adjectives from decision points.
- Verify every palette with `scripts/contrast.py`; annotate pass/fail per
  role pair; delete or fix failing sets; define 60-30-10 measurement
  (share of visible surface area at first viewport; accent = interactive/
  selected elements only).

### 8.4 Code, scripts, assets

- `references/code-recipes.md`: button (all states), card, input+error,
  toggle, bottom sheet, toast+undo, skeleton, tab bar, table — each in
  CSS-vars form with Tailwind class equivalents; motion recipes for the
  curated pattern set incl. `prefers-reduced-motion` block.
- `assets/`: tokens in 3 formats + starter screen; agent copies, not
  regenerates.
- `scripts/contrast.py` and `scripts/token-lint.py`: self-contained, helpful
  errors, justified constants, tested on a sample file before shipping
  (per template guidance: run helpers before claiming they work).

### 8.5 Evals (minimum viable)

`evals/evals.json` — 5+ realistic prompts, e.g.: (1) build a mobile settings
screen with toggles; (2) fix a messy dashboard screenshot; (3) add dark mode
to a light card UI; (4) design a checkout form with errors; (5) add
scroll-reveal + page transition to a landing page. Assertions: spacing values
∈ scale; exactly one primary action; targets ≥48px; contrast ≥4.5:1
(script-checked); motion 200–300ms ease-out + reduced-motion present; all
states present. `evals/trigger-evals.json`: positives (dashboard, form, dark
mode, "make this screen cleaner") and negatives (backend API, copywriting,
logo design, spacing-only tweak → sibling skill). Run with/without skill,
grade delta, iterate — per skill-creator loop. Also decide the
`ui-spacing-design` relationship: merge into this skill as the spacing
reference, or keep and cross-reference with explicit routing in both
descriptions.

### 8.6 Sequencing

1. Resolve contradictions + definitions (§8.3) — cheap, unblocks everything.
2. Rewrite SKILL.md + skill.yaml description (§8.1); split references by
   domain with TOCs; quarantine tools list with dates.
3. Motion schema + curated patterns + frame strips (§8.2) — largest effort,
   largest payoff.
4. Code recipes + assets + scripts (§8.4), testing each script.
5. Evals (§8.5); run baseline vs with-skill; fix top failures; re-run.

## 9. Caveats

- GitHub pages were read via search/open text fetch, not a live browser;
  anthropics/skills content was read through mirrors (skillhub) rather than
  the repo directly. Format facts (frontmatter limits, tiers, eval loop) were
  consistent across the spec mirror, the best-practices cache, and multiple
  independent summaries.
- Screenshot assessment is based on viewing 02 and 03 directly plus filenames
  for the rest; a full per-image captioning pass is part of the plan, not
  done here.
- Palette contrast failures are predicted, not measured — that measurement is
  precisely what `scripts/contrast.py` in the plan is for.
