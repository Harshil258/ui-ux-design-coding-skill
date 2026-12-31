# Daily 2026-12-29 — polish is not proof, preview staging, mode-set axes

Evidence: [W] watched frames, [L] listened/transcribed voiceover, [V] opened
official page, [O] repo-observed, [S] synthesis. Captions index only, never
evidence. No social links in this file.

## Coverage
- Backlog: redesign-studio account download retry 0/3 (rc=1 each, no file;
  consistent with prior login-wall, exact error string not retained today —
  not bypassed). Reels watched stays 0/200; 100/100 redesign covers read
  2026-12-25. This is the only remaining backlog item.
- Author account started 2026-12-28 finished today: indices 48–91,
  44/44 downloaded sequentially (1 transient retry OK, no 429), 44 contact
  sheets / 787 frames read visually, 43 usable voiceovers transcribed
  locally, 1 music-only (frames are evidence), 0 silent/gaps/unavailable.
  Account complete 92/92 across two days. Synthetic-demo caveat stands:
  principles stated, mock screens illustrative, adopt no dp/% from frames.
  Account mix: 82 teaching / 9 meme speech / 1 music of 92.
- GitHub/docs: nothing released since 2026-12-28 (Compose 1.13.1/m3 1.5.0/
  BOM 2026.12.00, Flutter 3.50.4/Dart 3.14.4, material_ui 1.14.0, HIG last
  tracked change 2026-12-17, WCAG 2.2 AA; WCAG 3 still draft). Pins stand.

## 1. Polish masks usability failure — separate gates [W][L]
Requirement: judge whether a finished-looking screen works before shipping.
User thought (reviewer): "it looks premium, so it must be easy" — visual
quality is read as usability evidence (aesthetic-usability effect); beauty
masks genuine usability issues until real testing.
Decision: score looks and task success as separate gates. A screen passes
only on observed task completion (first tap correct, time, error recovery),
never screenshot approval. Deliberately review the ugly paths polish hides:
error, empty, offline, long content, 200% text, permission-denied.
Tradeoff: slower review vs shipping beautiful-but-broken flows.
Compose/Flutter [S]: keep preview/screenshot review, but gate "done" on a
task test for the primary verb + one failure path (Compose UI test /
integration_test), at 200% text.

## 2. Preview is a staging state, not a confirm dialog [W][L]
Requirement: significant, hard-to-visualise change (theme/layout/bulk edit),
reversible in principle, costly to undo blindly.
User thought: "if I tap Apply I can't picture the result or how to get
back" — fear of clicking stops exploration.
Decision: stage in a preview surface with explicit Back / Apply; nothing
commits until Apply. Three distinct tools, pick by test: preview (outcome
visual/spatial, unpredictable from label), confirm dialog (irreversible,
outcome predictable — permission only), undo (cheap reversal after fact).
Compose/Flutter [S]: draft state separate from committed state
(`draftSettings` vs `settings`); preview renders draft, Apply commits,
Back discards.

## 3. Carry the earlier choice forward to the decision point [W][L]
Requirement: multi-step flow; later step depends on an earlier choice/value.
User thought: "what did I pick two screens ago? Guess wrong, I pay."
Decision: review/commit re-shows the carried value in the user's terms
("Shipping: Express — ₹199") with a change affordance; never a memory test
at the commitment moment (recognition > recall). Carry only price/outcome
values; quiet the rest so review stays scannable.
Compose/Flutter [S]: one flow state holder across steps; review reads the
same state the picker wrote — a separate copy means the state model is wrong.

## 4. Copy contract [W][L]
Status copy = user's moment + outcome ("Uploading your file…" → "File
uploaded"), never system language ("process initiated"). Error copy = what
happened, no blame (never "You entered an invalid…") + exact fix, with an
example format where format is the issue ("Enter a valid email address.
Example: name@example.com"). Localisation keeps both halves.

## 5. Missing-state set extended [W][L]
Per data screen, named states: loading, empty, error, offline (distinct —
retry won't help until connectivity returns, say so), permission-denied
(with the route to grant). Extends the 2026-12-28 edge-case sweep; check
per screen, not per flow.

## 6. Bounded AI critique [W][L] (process)
Ask AI for a bounded critique (named lens, fixed number of findings,
actionable) and validate against the screen; open-ended "make it better"
and context-free instructions produce literal, unusable output. Same
discipline as "AI clusters, human validates", applied to screen review.

## 7. Mode sets: axes, not themes [O]
Repo pattern (Adobe Spectrum design-data, spec 1.0.0-draft — pattern
evidence, not shipped API): appearance × density × contrast declared as
independent mode sets, each `{name, modes[], default}` (colorScheme
light/dark default light; scale desktop/mobile default desktop — legacy
names; contrast regular/high default regular), resolved by combination.
Rules: omission = default (not wildcard); only non-default modes add
specificity (no specificity arms race); no Cartesian inference (explicit
combination token only for proven cross-axis interaction); coverage
validation (dark requires light peer — build error, not runtime surprise);
platform restrictions pre-filter before tie-breaking and must leave every
token resolvable. Flaws not to copy: draft spec, desktop/mobile density
names (name axes by user meaning: density regular/large), wireframe
tool-mode inside a runtime axis, silent light fallback if coverage lint
is not actually wired.
Skill rules [S]: (1) axes, not whole themes — never "dark-large theme" as
a separate theme; components read resolved tokens only, never branch on
modes. (2) Default earns no specificity. (3) Coverage is a lint.
(4) Density scales type + target together as one axis (proposal example
14→17px, +21% — proposal, do not quote as shipped token).
Compose [S]: `AppModes(dark, density, highContrast)` resolved once at
theme root into colorScheme (incl. high-contrast schemes) + typography.
Flutter [S]: ThemeExtension carries resolved axis values; widgets read,
never branch; text scale stays system-owned.

## 8. Verified: Live Activity payload budgets (U05 retired) [V]
Static attributes ≤4KB at start or start fails (`attributesTooLarge`);
each APNs push payload ≤4096 bytes (VoIP 5120). Budget separately [S]:
static identity in attributes (set once), dynamic state in pushes (deltas/
ids, asset references by name, no images/base64); handle start failure with
fallback to a plain notification, never retry the same payload.
Still unverified: U01, U03, U06–U09, U11–U13. Do not quote those.

## Corrections / honesty
- Caption ≠ reel again (one index: colour-joke caption, reel is Hick's
  law) — caption-only learning records the wrong topic. Frames trusted.
- Synthetic-demo inconsistencies in mocks (duplicated step labels, label
  flips); no numbers adopted from frames. Prior 24×24 target rejection
  stands; skill 44/48 minimums win.
- Most of this account half restated covered rules (placeholder≠label,
  disabled-explains, hierarchy, focus/keyboard, colour+icon+text,
  left-align, verb labels, progress, preserve-input, component reuse) —
  deduped, not re-added. Repeated patterns strengthen existing rules.
