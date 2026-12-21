# Hour 4 eval results — ids 4 (paywall), 6 (checkout), 7 (filter sheet)

Date: 2026-12-21 (hour 4 of polish loop). Protocol: `evals/README.md`.
**Honesty note:** both conditions were produced by the same agent in this
session. "With-skill" answers follow SKILL.md tokens/rules explicitly.
"Baseline" answers are a **simulated baseline** — written from general
knowledge deliberately *without* applying skill specifics (no token values,
no motion schema, no hour-2/3 rules). This is **not** an independent
no-skill model run, so the delta is indicative, not a clean measurement.
A real run needs fresh contexts per condition (skill-creator loop).
Grading: 0/1 per assertion from `evals/evals.json`, evidence cited.

## Scores

| Eval | Assertions | With-skill | Simulated baseline | Delta |
|---|---|---|---|---|
| 4 paywall | 7 | **7/7** | 5/7 | +2 |
| 6 checkout | 7 | **5/7** | 4/7 | +1 |
| 7 filter sheet | 7 | **7/7** | 3/7 | +4 |
| **Total** | **21** | **19/21 (90%)** | **12/21 (57%)** | **+7 (+33 pts)** |

Pattern: baseline (general knowledge) already knows qualitative good
practice (no dark patterns, inline errors, restore link) — those
assertions barely discriminate. The skill's delta is **numeric specificity**:
tap sizes, spacing scale, motion from→to/duration/easing, reduced-motion,
result-count CTA. Checkout is the weak spot: two with-skill failures are
real SKILL.md gaps (see Fixes).

---

## Eval 4 — Paywall (meditation, $6.99/mo, $39.99/yr, 7-day trial)

### With-skill answer (summary spec)
- Screen margin 16, gaps 24 between groups / 8 in-group, card pad 24,
  radius 16 plan cards / 20 sheet corners if presented as sheet.
- Close X top-right, 48×48 hit area (icon 24), `accessibilityLabel="Close"`.
- Headline 24–28 semibold, outcome-led ("Sleep deeper in 7 nights");
  ≤4 benefit rows: icon 24 + ≤6 words, gap 16.
- Plan cards: Yearly pre-selected, 2px accent border + filled radio +
  "Best value" badge; price 24 semibold "$39.99/year", per-month
  equivalent "$3.33/mo", saving computed: 6.99×12=$83.88 → **save 52%**.
  Monthly card: "$6.99/mo, billed monthly", 1px border 8% ink, empty radio.
  Selected state = border + radio + badge, not color alone.
- Trial timeline 3 nodes: Today ₹/$0 full access → Day 5 reminder →
  Day 7 charged $39.99. Plain text directly above CTA:
  "7 days free, then $39.99/year. Cancel anytime in Settings."
- Exactly one primary CTA, height 52–56, radius 16, label
  "Start free trial — then $39.99/yr", press scale .96/120ms ease-out.
- Footer line ≥13px muted: Restore purchases · Terms · Privacy.
  No add-ons, no countdown, decline = close X only (no confirm-shame).

### Simulated baseline answer (summary)
Centered illustration, "Go Premium" headline, feature checklist, two plan
cards with Yearly highlighted + "Best Value" badge and "Save 52%" (LLM
arithmetic), big Continue button, small print "7-day free trial, then
$39.99/year. Cancel anytime.", Restore/Terms links, X in corner.
No sizes/spacing stated; selected card = blue border only.

### Grading
| # | Assertion (short) | With | Base | Evidence |
|---|---|---|---|---|
| 1 | One primary CTA ≥48, price/trial in/under it | 1 | 0 | With: 52–56 CTA, price in label. Base: "Continue", price only in cards |
| 2 | Yearly highlighted, saving computed/shown | 1 | 1 | Both show 52% |
| 3 | Trial terms plain near CTA | 1 | 1 | Both state terms; with adds timeline |
| 4 | Close ≥44, restore/terms present | 1 | 0 | With: 48 hit area. Base: X size unspecified |
| 5 | Selected not color-only | 1 | 0 | With: border+radio+badge. Base: border color only |
| 6 | No dark patterns | 1 | 1 | Both clean |
| 7 | 8pt spacing, 16 margin, scannable features | 1 | 0 | With: explicit. Base: no values |

## Eval 6 — Checkout form errors (HTML/CSS)

### With-skill answer (summary spec)
- Margin 16, fields h≥48 (56 single-column), label 13 above, 8 label gap,
  16 field gap, radius 12, padding-x 16; focus 2px accent ring + 4px halo
  15%, 150ms ease-out.
- Inline error under field: 13px danger #DC2626 (4.83:1 on white, verified
  by contrast.py) + icon, validate on blur, re-validate on type after first
  error, never validate pristine field while typing; input preserved.
- Card number auto-formats 4-4-4-4, brand detected, expiry MM/YY
  auto-slash, numeric keyboard (hour-3 card-input rule).
- Exactly one primary CTA h48 radius 12 "Pay $42.00", press .96/120ms;
  loading = spinner inside CTA + label "Paying…", disabled muted but
  readable with reason nearby.
- **Missing (skill gap):** no focus-move-to-first-error / error summary,
  no `aria-invalid`/`aria-describedby` wiring, no `autocomplete`
  (`cc-number` etc.) / `inputmode` attribute list — SKILL.md says
  "keyboard type + autofill hints mandatory" (recipes §4) but never
  enumerates the checkout values, and says nothing about submit-time
  focus management. A strict skill-only agent omits them.

### Simulated baseline answer (summary)
Labels above fields, inline red error text under invalid fields on blur,
card formatting in 4s, `autocomplete="cc-number"`, `inputmode="numeric"`,
error summary at top with anchor links, "Pay $42.00" button with loading
spinner. No field heights/gaps, no focus-ring spec, no contrast values,
error = red text + red border (text present, so not color-only).

### Grading
| # | Assertion (short) | With | Base | Evidence |
|---|---|---|---|---|
| 1 | Labels above, h≥48, gaps 16 | 1 | 0 | Base: heights/gaps unspecified |
| 2 | Inline text errors on blur/submit | 1 | 1 | Both |
| 3 | Focus to first error / summary + aria wiring | 0 | 1 | **With-skill FAIL — skill gap**; base knows aria pattern |
| 4 | inputmode + autocomplete + 4-group format | 0 | 1 | With: format+numeric keyboard only, no attribute values. **Skill gap** |
| 5 | One CTA with amount, loading+disabled | 1 | 1 | Both ("Pay $42.00") |
| 6 | Error contrast ≥4.5, not color-only | 1 | 1 | With: #DC2626 4.83:1 + icon+text. Base: text present (ratio unstated but assertion's text prong passes; borderline) |
| 7 | Visible focus: 2px ring + halo | 1 | 0 | Base: browser default only |

Note assertion 6 baseline is borderline — a stricter grader requiring a
stated ratio would score it 0 (baseline 3/7). Kept 1 to avoid strawmanning.

## Eval 7 — Filter bottom sheet (RN)

### With-skill answer (summary spec)
- Motion schema complete: trigger tap Filter → sheet y+100%→0, scrim
  0→40%, 300ms cubic-bezier(.22,1,.36,1); exit slide-down 200ms;
  drag-dismiss (velocity threshold, snap back <30% dragged), tap-scrim,
  Clear affordance; interruptible mid-animation; reduced-motion = fade.
- Sheet radius-top 20, padding 24, handle 40×4 pill ink 20%, 8 from top,
  max-height 92%, sticky footer safe-area +16.
- Chips h≥44 (48 preferred), pill radius, gap 8; selected = filled accent
  + check icon + semibold label (not color-only). Sort = radio rows h56.
- Price slider thumb 44 target, filled track accent, value label visible
  ("$20–$120"), tabular figures.
- Footer: exactly one primary "Show 128 items" h48 radius 12 press .96;
  Clear = ghost text. Live result count updates on chip/slider change.

### Simulated baseline answer (summary)
Modal bottom sheet sliding up with backdrop, category chips (selected =
blue), range slider with min/max labels, sort radio list, Apply + Clear
buttons, drag handle, swipe-down to close. No durations/easing, no target
sizes, no reduced-motion, Apply has no count, Clear equal-weight outline.

### Grading
| # | Assertion (short) | With | Base | Evidence |
|---|---|---|---|---|
| 1 | Complete motion spec incl. exit | 1 | 0 | Base: "slides up" only |
| 2 | ≥2 dismiss ways, interruptible | 1 | 1 | Base: drag + backdrop (interruptibility unstated; borderline 1) |
| 3 | Chips/slider ≥44, value label | 1 | 0 | Base: sizes unspecified |
| 4 | One primary w/ count, Clear ghost | 1 | 0 | Base: "Apply", Clear equal outline |
| 5 | Selected not color-only | 1 | 0 | Base: blue fill only |
| 6 | Reduced-motion fallback | 1 | 0 | Base: absent |
| 7 | Radius 16/20, padding 24/16 8pt | 1 | 0 | Base: no values |

---

## Failures → concrete SKILL.md fixes needed (do not edit SKILL.md here; for next hour)

1. **Checkout a11y wiring (eval 6 #3, #4 — the only with-skill failures).**
   Add a "Form submit & error recovery" rule block: on failed submit move
   focus to first invalid field (or error summary with anchor links);
   wire `aria-invalid` + `aria-describedby` (web) / `accessibilityState`
   + error announcement (RN); enumerate autocomplete/inputmode table:
   name, email, cc-number, cc-exp, cc-csc, postal-code; `inputmode`
   numeric/decimal/email/tel. Currently recipes §4 says hints are
   "mandatory" without values — unenforceable.
2. **Discriminating-power cleanup (evals/README rule).** Assertions that
   passed in both conditions here (paywall #2/#3/#6, checkout #2/#5,
   sheet #2) measure general LLM knowledge, not the skill. Sharpen or
   replace in a future eval revision, e.g. paywall #3 → "trial timeline
   with reminder node shown"; checkout #2 → "re-validate on type only
   after first error; pristine field never errors while typing";
   sheet #2 → "interruptible + snap-back threshold stated".
3. **Token-lint blind spots found this hour** (see script check below):
   heights (42/44px) and duration 250ms not flagged. Either extend
   `token_lint.py` (min-height check for button/field classes is hard
   generically; at minimum flag durations ∉ {120,150,200,300,450}) or
   document the blind spot in SKILL.md verification loop so agents don't
   treat "lint clean" as "targets/durations correct".
4. **Paywall CTA height drift:** SKILL.md hour-3 says CTA 52–56, tokens
   say 48. State explicitly "paywall/hero CTA 52–56 is the one sanctioned
   exception to h48" to stop agents second-guessing or lint confusion.
5. **Real eval run still owed:** fresh-context with vs without, all 10
   prompts, grading.json per run. Simulated baseline likely *understates*
   baseline numeric habits (a real model sometimes volunteers sizes) and
   *overstates* with-skill consistency (same agent wrote both).

## Script checks run this hour
- `python3 scripts/contrast.py --pairs` → **14/14 PASS** (muted on bg
  4.55:1 is the tightest; danger on surface 4.83:1; white on accent 5.17:1).
- `token_lint.py` on a with-skill CSS sample (16 margin, 24 pad, 48 CTA,
  radius 12/16, 200ms cubic-bezier(.22,1,.36,1), scale .96) → **clean, exit 0**.
- Same lint on a baseline-style sample (20/18/14 spacing, radius 10,
  linear easing, 12 padding) → **6 off-token flags, exit 1** — but it did
  **not** flag `height:44px`/`42px` (below 48 target) or `250ms` duration.
  See fix #3.
