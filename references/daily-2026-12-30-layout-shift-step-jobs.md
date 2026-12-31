# Daily 2026-12-30 — layout shift, delete ladder, step = job

Evidence: backlog redesign-studio retry 0/3, exact error now retained
(empty media response / login-wall, not bypassed; reels still 0/200).
New author account complete in one day: 30/30 reels downloaded, 30 sheets
/ 540 frames read visually, 30/30 usable voiceovers transcribed locally,
0 music/silent/gaps. Author-made A/B + tier-rank teaching; rankings are
argued opinion, not measured fact. Creator statistics in reels are
unverified claims — none adopted as numbers. GitHub/docs: no releases
since 2026-12-29 (pins stand); one repo pattern + one unverified item
retired. Marks: [W] watched frames, [L] voiceover, [V] official docs,
[O] repo-observed, [S] synthesis.

## 1. Layout shift: reserve space, append below [W+L]
Requirement: list tappable while content still loads — worst case
money/recipient lists, where a shifted tap is irreversible.
User thought: "I aimed at Mum" — target moved between aim and tap; the
app chose the recipient.
Decision: (a) every async element reserves its final footprint before
loading (aspect box, banner slot, badge row) — skeleton geometry must
match final geometry, not just look busy; (b) late items append below
the tappable region or wait for a safe moment, never insert above a row
under the finger; (c) unavoidable insertion above freezes row positions
until the interaction ends. Reserved slot sitting empty briefly is
cheaper than a wrong-recipient payment.
Compose/Flutter [S]: fixed-height/`aspectRatio` placeholders, stable
item keys, append-only updates during interaction, shimmer inside the
reserved box. Intentional geometry change as feedback (expanding tab
label) is the exception — change must be the signal, not a side effect.

## 2. Progress shape: late stall feels slowest [W+L]
Requirement: multi-step wait, total time fixed, perceived time
designable. Thought: "90% and frozen — broken."
Decision: run the slow/uncertain real step first while the bar is low,
name the current step in words, let the finish accelerate. Sequencing
honest work, never faking percentages — showing 90% for 10% of work
manufactures exactly the stall that feels like failure. Step list only
for waits long enough to need a bar.

## 3. Delete friction scales with loss [W+L]
Thought: generic "Are you sure? OK/Cancel" carries no information, thumb
answers on autopilot; an unseen 5s undo toast is not a safety net —
most deletions are noticed after it dies.
Decision ladder, pick one rung, never stack: reversible/small → undo;
single valuable item → named confirm (object + size + irreversibility,
verb buttons "Delete report"/"Keep report", never OK/Yes);
large/irreversible → type-the-name or press-and-hold. Named confirms
reserved for real loss or users autopilot them too. This demotes
undo-alone: undo beats confirm only when loss is small AND noticed
immediately.

## 4. Errors persist until acknowledged [W+L]
Thought: no visible error = it saved. Silence after a tap reads as
success; a timed toast glanced away from is a false confirmation.
Decision: failure lives inline at the failed control, persists until
retry/dismiss, keeps entered data, names the next step ("You're
offline. Your changes are kept." + Retry). Timed toasts carry
confirmations only, never the sole failure signal. Blocking popup only
when the action cannot be undone. Raw error codes are a security leak,
not just bad copy. Extends Dec 29 copy contract with persistence +
placement.

## 5. Sign-in ranking [W+L]
Requirement: primary + fallback auth. Thought: password = memory test;
magic link strands me in the wrong browser ("link expired"); typed code
keeps me in control of where it lands.
Decision: passkey primary where platform supports it, always with a
non-passkey backup; social login offered, never forced; typed code over
magic link when the link crosses app/browser boundaries; email-first
merged flow stays the base. Ranking is UX-only — passkey recovery/
implementation cost is real, flag it. Compose/Flutter [S]: Android
Credential Manager passkeys + email-code fallback.

## 6. Empty-state boundary + success triad [W+L]
Empty: why it's empty + exactly one named next step (verb+object, not
bare "Create"). Illustration-only is a dead end unless nothing is left
to do (all-done states). Never spinner for known-empty, never bare
table headers.
Success (post-payment/signup): fixed order — what you got ("You're on
Premium"), what comes next ("Next charge $39 on 17 Dec 2027. Cancel any
time."), first step as single CTA ("Plan your first week"). Dumping the
user on home with a 1s Success chip answers none of the four anxieties
(did it work / what did I buy / when charged again / where start).
Next-charge + cancel line is trust, not fine print.

## 7. Smaller sharper items [W+L]
- Total invariant: full price + every named fee on the first screen;
  total never changes through checkout (stricter than visible-before-pay).
- Load-more contract: "Showing 24 of 312" count, exact scroll-spot
  restore after detail→back, footer stays reachable; page numbers only
  for giant catalogues.
- Post-purchase account offer: guest first, then offer account after
  payment with email pre-filled — one password, done.
- Number chunking by locale: group digits, two decimals for money,
  account numbers in fours — but grouping is locale-owned (Indian
  12,34,567 ≠ Western 1,234,567); never hard-code Western grouping.
- Dropdown reopening shows tick on picked row (recognition), floats
  over form (no layout shift), chevron rotates, grows from trigger.
- Risky-action separation: destructive (Freeze) moved away from primary
  (Send) so a stray thumb cannot land on it — adjacency is a hazard.
- Pricing who-for line per plan + one Recommended.
- Charts: comparing values → sorted bars + number on every bar + direct
  labels; donut part-to-whole glance only; never tilted/3D pie.
- Safe-triangle submenu: hover surfaces only (desktop/tablet), not a
  mobile pattern. Sound-per-tab/state rejected as mobile default:
  phones are silent; distinct haptic at most, never sole feedback.
- Rotating placeholder examples rejected: moving text, placeholder≠label,
  screen-reader noise. Static example hint only.

## 8. Colour scale: step = job [O]
Requirement: one hue supplies background, component states, borders,
solid, text in light and dark; a non-designer/agent must pick correctly
without eyeballing contrast per screen.
Decision: 12 steps per hue, each step a named job — 1–2 backgrounds,
3–5 component normal/hover/active, 6–8 borders, 9–10 solid (9 highest
chroma), 11–12 low/high-contrast text. Light/dark share step names;
code names the job, never a lightness. Pairings are the contract:
text 11/12 on bg 1–2 only (computed blue11-on-blue1 4.67:1 light,
8.72:1 dark; blue12 12.38:1 / 14.02:1 — holds by construction, verify
once per hue/mode then trust).
Cautions: solid step ≠ readable — white on solid blue `#0090ff` =
3.26:1, fails AA normal text; filled buttons need large/bold or dark
label, or a darker solid, verified per hue. Touch remap: pressed/
selected = step 5, focus ring = step 8 + 2dp; hover steps are
desktop-only. Do not mix a fixed 12-step scale with M3 dynamic colour
per component — one scale logic per surface family.
Compose/Flutter [S]: `HueScale` token object / ThemeExtension with
role fields (bg1, compPressed5, ring8, solid9, text11, text12,
onSolid verified per hue); components ask for the job, not a hex.

## 9. Skill-engineering verified [O]
Skill-creator internals now read at source: metadata ~100 words always
in context, SKILL.md <500 lines ideal with depth in references,
reference files >300 lines get a table of contents, description carries
all when-to-use. Description optimisation: 20 trigger queries (8–10
each side), 60/40 train/held-out, 3 runs per query. Benchmark:
pass_rate/time/tokens mean±stddev, with/without-skill delta. This
skill's SKILL.md stays under 500 lines; cite these numbers, not mirrors.

## 10. Honesty notes
Caption ≠ reel again: one reel's caption duplicates the next reel's
chart text while frames+voiceover teach delete friction — caption-only
learning loses §3. Synthetic demos: one intermediate total is
arithmetically wrong; adopt no dp/% from frames. All creator statistics
(percentages, study claims, speed multipliers) rejected until verified
against named sources; mechanisms do not depend on magnitudes.
Pins stand: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter
3.50.4/Dart 3.14.4, material_ui 1.14.0 (weekly cadence paused >2 weeks),
WCAG 2.2 AA.
