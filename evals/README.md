# Evals — ui-ux-design-coding

Two files, two different questions:

| File | Question | Format |
|---|---|---|
| `evals.json` | Does the skill produce better screens/reviews? (output quality) | skill-creator schema, below |
| `trigger-evals.json` | Does the skill load on the right requests and stay out of near-misses? (triggering) | `eval_queries` schema, below |

## evals.json schema

Follows the anthropics/skills `skill-creator` convention
(`skill_name` + `evals[]`, each with `id`, `prompt`, `expected_output`,
`files`, `assertions`):

```json
{
  "skill_name": "ui-ux-design-coding",
  "evals": [
    {
      "id": 1,
      "prompt": "Realistic user request, with context and constraints",
      "expected_output": "Human-readable description of a good result (grader context, not scored verbatim)",
      "files": [],
      "assertions": ["One falsifiable, observable check per string"]
    }
  ]
}
```

Assertion rules used here:

- **Numeric where the skill is numeric** — targets ≥44/48, spacing on the
  8pt scale, contrast ≥4.5:1, durations 200–300ms ease-out, exactly one
  primary action. A grader (human, model, or `scripts/token_lint.py` /
  `scripts/contrast.py` on the produced code) can pass/fail each one.
- **Outcome, not process** — assertions never say "read SKILL.md" or "ran
  the skill's scripts". The baseline (no-skill) run is graded on the same
  assertions; process assertions would make the delta meaningless.
- **Discriminating** — each assertion should plausibly fail without the
  skill (e.g. skeleton vs spinner, quiet table headers, near-black dark
  bg). If an assertion passes 100% with and without the skill, delete or
  sharpen it; it measures nothing.
- **One behavior per assertion**, descriptive wording so it reads clearly
  in a grading report (`text` / `passed` / `evidence` per assertion).

Coverage (12 cases, 82 assertions): login (RN), dashboard review,
dark-mode conversion, paywall, empty/loading/error states, checkout form
errors, bottom sheet motion, onboarding, settings toggles (Flutter),
landing hero, AI chat (streaming/stop/sources), fintech KYC onboarding.
Add a case per new major workflow branch rather than more cases for the
same branch. Hour-5 sharpening audit: `references/hour5-eval-sharpening.md`.

## trigger-evals.json schema

Per agentskills.io "Optimizing skill descriptions": 26 realistic queries,
13 should-trigger (incl. push-notification/in-app-banner design,
home-screen widget, accessibility audit) + 13 should-not-trigger
**near-misses** (share keywords, belong elsewhere — push-notification
backend, analytics tracking schema / BigQuery pipeline, logo brand
guidelines, widget background-refresh implementation, backend API,
copywriting, database schema).

```json
{ "eval_queries": [ { "query": "...", "should_trigger": true } ] }
```

## How to run (skill-creator loop)

1. For each eval, run the prompt twice in parallel: **with** the skill and
   **without** it (baseline). When improving an existing skill, baseline =
   snapshot of the old version (`old_skill/`), not no skill.
2. Grade every assertion pass/fail with cited evidence; save
   `grading.json` per run (`text` / `passed` / `evidence` fields).
3. Aggregate: pass rate, time, tokens per condition (mean ± stddev) and
   the with-vs-baseline **delta**. The delta is the result; absolute pass
   rate alone proves little.
4. For triggering: run each query ~3 times (model behavior is
   nondeterministic), compute trigger rate; should-trigger passes above
   0.5, should-not below 0.5. Split queries ~60% train / ~40% validation,
   fixed across iterations; tune the description on train failures only,
   select the iteration by validation pass rate (avoids overfitting to
   specific phrasings). ~5 iterations is usually enough.
5. Revise the skill from failures with general fixes, not test-specific
   patches; re-run. Keep evals under version control with the skill and
   re-run before/after every substantive skill change.
