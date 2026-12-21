# Hour 5 eval sharpening — audit of evals.json + trigger-evals.json

Date: 2026-12-21 (hour 5 of polish loop). Inputs: `evals/evals.json`,
`evals/trigger-evals.json`, `evals/README.md`,
`references/hour4-eval-results.md`, `SKILL.md`. No SKILL.md / PROGRESS.md
edits this hour. Both JSON files reformatted minified → 2-space pretty
(same schema); validated with `python3 -m json.tool` (both pass).

## Counts before → after

| File | Before | After |
|---|---|---|
| `evals.json` cases | 10 | **12** (+ AI chat id 11, fintech KYC id 12) |
| `evals.json` assertions | 68 | **82** (existing 68 kept 1:1 and sharpened in place; +7 +7 new) |
| `trigger-evals.json` queries | 20 (10 true / 10 false) | **26 (13 true / 13 false)** |

Existing eval ids and prompts are unchanged, and each existing case keeps
its assertion count, so hour-4 scores (ids 4/6/7) stay comparable in shape
— though several assertions are now stricter, so old pass rates would not
reproduce exactly under the new wording. That is intentional: the old
wording measured general LLM knowledge (hour-4 finding).

## Audit findings

### Non-discriminating (passed simulated baseline in hour 4, or generic good practice any strong model volunteers)
- Paywall #2 "saving computed/shown", #3 "trial terms near CTA", #6 "no
  dark patterns" — all passed baseline. Sharpened to: per-month equivalent
  **and** billed total **and** arithmetic (~52% of $83.88); 3-node trial
  timeline (Today $0 → Day 5 reminder → Day 7 charged $39.99); falsifiable
  dark-pattern list (no pre-checked add-ons / fake countdown /
  confirm-shaming / delayed close).
- Checkout #2 "inline errors", #5 "CTA with amount + loading/disabled" —
  sharpened to re-validate-on-type only after first error + pristine field
  never errors while typing + input never cleared; in-button loading with
  unchanged width + disabled reason nearby.
- Sheet #2 "≥2 dismiss ways" — sharpened to interruptible mid-animation +
  stated snap-back threshold (~30%) + drag/scrim/affordance.
- Same class elsewhere, sharpened the same way (add the numeric/state
  detail a baseline omits): login loading/disabled + error timing; empty
  headline/CTA → icon ≤120, headline 18, skeleton after ~300ms, chrome
  stays visible; onboarding progress → back on screens 2–3, permission
  priming (≤6-word benefit, OS prompt only after "Turn on"), copy ≤90
  chars; hero social proof → rating **with count** in first viewport;
  settings a11y → announces name+state, survives 200% text scaling.

### Vague / unfalsifiable (grader could pass almost anything)
- Dark #6 "warns against simply inverting" → names ≥2 concrete
  non-inversion rules with values. Dark #5 "adjusted **or** verified" (an
  either/or a grader cannot fail) → new hex **and** stated ratio.
- Dashboard #6 "prioritized" → severity/before-score per issue, spacing/
  hierarchy before color. #7 "verification step" → re-render + 10-point
  rubric, ship ≥9/10 (SKILL.md verification loop).
- Contrast assertions that accepted "AA compliant" prose (login #8,
  checkout #6, hero #7, table header #3) → a stated ratio number per pair.
- Empty #4 "optically centered" → ≥24px whitespace, 16dp margin, 8/24 gaps.
- Focus assertions → 2px ring + 4px halo + ≥3:1 indicator contrast.

### Duplicates
- No within-case duplicates found. Cross-case repetition (exactly one
  primary, 8pt scale, ≥4.5:1, reduced-motion) is intentional: each case is
  run standalone, so each must carry the core invariants; deleting them
  from later cases would make those cases pass on branch detail alone.
- Two `expected_output` strings contradicted the sharpened assertions and
  were updated (paywall id 4: CTA 52–56 + timeline; checkout id 6:
  autocomplete table + focus/aria). Others already matched.

### Numeric grounding added from SKILL.md (was qualitative before)
Paywall CTA 52–56 sanctioned exception; benefit rows ≤4 × (icon 24 +
≤6 words); toggle M3 52×32 track / 16→24 handle / 48 target; sheet handle
40×4, top radius 20 (was "16/20"); skeleton shimmer 1200ms loop + 200ms
crossfade; press 0.96/120ms with opacity-0.8 reduced-motion fallback;
chart gridlines ~7%, accent ≤10%; hero display ≥31, line-height 140–180%,
measure ≤70–80 chars, 360px stacking check.

## New cases (hour-3/4 branches previously uncovered)

- **Id 11 — AI chat UI** (hour 4): AI disclosure + privacy line; greeting
  + ≤3 mode cards + recents + sticky composer; Stop replaces Send while
  generating; specific latency status + faded-tail streaming (not spinner
  alone); retry/edit/regenerate/revert + confirm-before-irreversible;
  tappable source chips ≥44dp + uncertainty note; one primary per state.
- **Id 12 — Fintech KYC** (hour 3): one branching personal/business
  question first; "Step X of 5 · ~2 min left"; per-field one-line why;
  never clear input / never re-ask known data; document/selfie states with
  specific failure + in-place retry; verification wait-state contract +
  licence block adjacent to CTA; biometric only after first password login
  with PIN fallback + on-device-only line.
- Not added (still uncovered, candidates next): maps/tracking sheet,
  health medication list. Two cases was the hour's budget; adding all four
  at once would dilute assertion quality.

## Trigger-evals changes

- Added should-trigger: push-notification/in-app-banner design (must not
  interrupt checkout), iOS home-screen widget (glanceable), accessibility
  audit with exact values. These are skill branches (notifications,
  widgets, a11y contract) that previously had no trigger coverage — a
  description tuned only on screen-building phrasings could miss them.
- Added should-not near-misses sharing those keywords: push-notification
  **backend** (queue/retries/FCM), analytics tracking-schema deduplication,
  analytics dashboard **BigQuery pipeline**.
- Replaced two far-misses (Instagram announcement post, wedding-invitation
  fonts — easy negatives that measure nothing) with near-misses: logo
  brand-guidelines (clear-space/stationery/signage) and widget
  background-refresh implementation (App Groups). Existing backend-API,
  logo-design, funnel-analytics negatives kept.
- Note field updated to 13/13 with the new categories named.

## Honesty note — independent run NOT done this hour

A fresh-context independent with/without-skill run was **not** performed in
hour 5, and no eval scores are claimed here. This subagent inherits the
parent context (including SKILL.md and hour-4 results), so it cannot
simulate a no-skill baseline or an unbiased with-skill run — any numbers
produced here would be fabricated precision, the same limitation hour 4
flagged for its simulated baseline. What hour 5 did is static: audit and
sharpen the instruments so a real run discriminates.

### Exact protocol for the parent/user to run later
1. For each of the 12 prompts in `evals/evals.json`, spawn two fresh
   contexts (new sessions/subagents with no inherited transcript):
   **with** = skill installed/loaded normally; **without** = same model,
   skill absent (or, when improving, a snapshot of the previous skill
   version as `old_skill/`). Same prompt verbatim, no hints, no follow-ups.
2. Save each raw output. Grade every assertion 0/1 with cited evidence
   (`text` / `passed` / `evidence` per assertion in a `grading.json` per
   run); grader should not know which condition produced which output.
3. Aggregate pass rate, time, tokens per condition (mean ± stddev); report
   the **with-vs-baseline delta**, not absolute pass rate. Any assertion
   passing in both conditions across runs gets sharpened or deleted.
4. Triggering: run each of the 26 queries ~3× in fresh contexts, record
   whether the skill loads; should-trigger passes at trigger rate >0.5,
   should-not at <0.5. Fix a 60% train / 40% validation split before
   tuning the description; tune on train failures only, select by
   validation pass rate; ~5 iterations max.
5. Re-run after every substantive SKILL.md change; keep evals versioned
   with the skill.
