# UI/UX Design Coding — agent skill

End-to-end mobile app (and web) UI/UX skill for AI coding agents: design
tokens, component anatomy/states, motion specs with duration/easing/start-end
values, iOS vs Android platform specs, accessibility contracts, code recipes
(React Native, Flutter, SwiftUI, Kotlin Compose, Tailwind, CSS), a scored
review rubric, and tested checker scripts.

## Layout (progressive disclosure)

| Path | What | When an agent should load it |
|---|---|---|
| `SKILL.md` | Core system: tokens, definitions, motion schema, flows, rubric | Always (entry point) |
| `skill.yaml` | Name + triggering description (what/when/boundary) | Skill registry |
| `references/component-code-recipes.md` | Anatomy + states + code per component, 5 stacks | Building a named component |
| `references/hour2-platform-specs-ios-android.md` | Verified Apple HIG + Material 3 numbers; unverified flagged | Platform-specific decisions |
| `references/patterns-navigation-motion-components.md` | Navigation/motion/component catalog | Pattern selection |
| `references/color-forms-tools-process.md` | Palettes (hex), forms, process | Color/form work |
| `references/palettes-landing-conversion.md` | Landing/pricing/conversion | Marketing surfaces |
| `references/hour*-new-accounts*.md` | Evidence digests: 40+ UI/UX accounts studied, rules marked [P] primary / [S] synthesis | Proof/audit trail |
| `references/hour4-authoritative-*.md`, `hour5-authoritative-*.md` | Official-source verification (Baymard, HIG, Material, WCAG) | Quoting official numbers |
| `screenshots/` | Reference frames cited by filename as proof | Visual evidence |
| `scripts/contrast.py` | WCAG contrast checker (`--pairs` audits the palette) | Any color/token change |
| `references/daily-2026-12-22-adaptive-headless-microinteractions.md` | Daily 2026-12-22: adaptive window classes, canonical layouts, predictive back, M3 Expressive, headless detents, shadcn roles/contrast traps, micro-interactions | Adaptive/headless/custom-sheet work |
| `references/jetpack-compose-flutter-pro.md` | Compose+Flutter pro implementation: tokens, modifiers, M3 components, animation/settling, semantics | Android/Flutter code work |
| `scripts/build_package.py` | Rebuilds single-file + zip in goal files/ deterministically | After any skill edit |
| `scripts/token_lint.py` | Lints CSS/TSX/JSX: 8pt spacing, radius set, duration set, linear easing, sub-44px interactive heights | Before shipping UI code |
| `evals/` | Output-quality evals + trigger evals, protocol in `evals/README.md` | Measuring skill impact |
| `PROGRESS.md` | 5-hour polish log (2026-12-21), gaps and honesty notes | Audit trail |

## Rules of the house

- Every rule carries definition + why + exact values + example + proof
  (screenshot filename or reference note). No social links in `SKILL.md`.
- Numbers marked unverified in references must not be quoted as official.
- `[S]` rules are anchored synthesis, not primary evidence — labeled as such.
- Motion frame strips: no video URL exists in the Instagram CLI surfaces used
  for research, so motion is specified as described start/mid/end sequences
  with duration/easing, not extracted frame strips. Stated honestly, not faked.

## Quick checks

```bash
python3 scripts/contrast.py --pairs          # palette must pass AA
python3 scripts/token_lint.py path/to/File.tsx
```
