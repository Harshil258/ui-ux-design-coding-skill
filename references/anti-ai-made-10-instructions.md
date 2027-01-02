# Anti-AI-Made: 10 Design Instructions for AI Agents

Evidence: 1 reel watched (18 frames) + voiceover transcript listened, 2027-01-01. Before/after fitness app proof. Mechanism: AI apps lack design direction, not functionality — give the agent these 10 instructions up front instead of "make UI better". Each rule: instruction to paste to agent + exact values seen in frames [O] + check.

1. **Text alignment** — Don't center-align everywhere; center only where necessary. One consistent reading edge (left edge shared by greeting, heading, card content). Check: blur test, all text starts on same vertical line.
2. **Color system** — Consistent colors app-wide, remove unnecessary gradients. One deep primary surface + one accent chip; gradient hero = AI tell. Check: ≤3 surface colors per screen.
3. **Clear headings** — Short, meaningful, concise headings instead of long marketing lines ("Today's workout", "Your progress" not "Unlock Your Ultimate Fitness Journey Today"). Check: heading ≤3 words, names the job.
4. **Consistent spacing** — One spacing scale app-wide: 4/8/12/16/24/32 px [O]. Mixed 9/28/34 px padding = AI tell. Check: every gap is on scale.
5. **Fewer containers** — Don't put everything in a card; hierarchy through space. Nested cards flatten hierarchy. Check: remove card, if grouping still reads via spacing, keep removed.
6. **Icon consistency** — One icon family app-wide, same size/stroke: 24 px / 1.85 px stroke [O]. Mixed sizes & strokes = AI tell.
7. **Realistic content** — Realistic names/images/data instead of placeholders ("Morning, Alex", "Upper Body Strength, Maya Chen · 35 min · Intermediate", progress 3 of 5 / 95 min — not "User 01 / Workout Name / 0 of 5"). Placeholder data hides layout breaks. Check: longest realistic string fits.
8. **Image consistency** — Same aspect ratio + corner radius everywhere: 4:3 thumbnails / 12 px radius [O]. Mixed image sizes = AI tell.
9. **Keyboard awareness** — Important buttons stay accessible with keyboard open (Save button in reach, not covered). Check every form with keyboard up: primary CTA visible/tappable.
10. **Interaction feedback** — Every interactive element: press state, loading state, saved confirmation, subtle animation (Save workout → Saving... → ✓ Workout saved, button color morphs). Check: tap gives feedback <100ms, completion is confirmed in place.

## Agent prompt block (paste-ready)
"Design rules: left-align on one reading edge, center only deliberately; one color system, no decorative gradients; headings ≤3 words naming the job; spacing only 4/8/12/16/24/32; hierarchy through space, no nested cards; one icon family 24px/1.85 stroke; realistic names/data/images, no placeholders; images one aspect ratio + one radius; primary CTA reachable with keyboard open; every tap has press/loading/success feedback. Verify each before delivering."

## Application to user's apps
- MyMuslimLife / ARFIX audit: run 10-point check per screen; likely offenders = placeholder-like empty states (7), nested cards (5), keyboard-covered CTA in forms (9), missing saved feedback (10).
- Compose: spacing tokens, Icon size/stroke via single icon set, imePadding() for CTA, button state morph. Flutter: SizedBox scale constants, resizeToAvoidBottomInset + sticky bottom CTA, AnimatedSwitcher for save states.

## Playbook depth merged (2027-01-01, user-shared doc, paraphrased)
Same 10 prompts with execution discipline. Rules below are skill rules, not copied prompts.

### Shared senior-designer instruction (apply before any of the 10)
- Inspect first: repo structure, existing tokens/theme, component library, navigation — reuse before inventing. State what you found.
- Preserve logic: no change to business logic, APIs, auth, data models, or routes for a visual pass. Visual diff only unless task says otherwise.
- Focused reusable changes: fix at token/component level once, not per-screen patches; smallest diff that fixes every instance.
- No new dependencies, no deploy, no spend, no account/config change without explicit approval.
- Verify: run lint/analyze + tests, capture before/after screenshots of changed screens (light+dark), report honestly what was not verified (device, RTL, large text) instead of claiming done.
- Contextual caveat: rules are defaults, not absolutes — a deliberate exception (centered empty state, gradient brand hero) is allowed when named with reason; silent deviation is the AI tell.

### Per-prompt acceptance criteria
1. Alignment: one leading edge per screen; use logical start/end (Compose Alignment.Start / padding start, Flutter EdgeInsetsDirectional) so RTL mirrors; centered text only for short standalone messages. Accept: RTL screenshot mirrors, no hard left/right.
2. Color: semantic tokens only (surface/onSurface/primary/error...), no raw hex in screens; every text/background pair WCAG AA (4.5:1 body, 3:1 large) verified by contrast script, both themes. Accept: token lint clean + contrast table.
3. Headings: ≤3 words, job-naming, sentence case, one H1-equivalent per screen, hierarchy by size/weight not color alone. Accept: heading list reads as outline.
4. Spacing: only 4/8/12/16/24/32 (dp) tokens; touch targets ≥48dp Android / 44pt iOS even when visual icon is 24. Accept: no off-scale literal in diff.
5. Cards: card only when content is a distinct tappable/grouped unit; radius + elevation from tokens, no nested card-in-card, no shadow+border+fill all at once. Accept: removing card still groups by space, or card earns its border.
6. Icons: one family, one size/stroke token, every icon-only control has accessible label (contentDescription / Semantics label), decorative icons marked null. Accept: screen-reader pass names every action.
7. Realistic fixtures: seed/demo data realistic (names, lengths, numbers, images) but in fixture/preview layer only, never shipped as fake production content; never invent testimonials, ratings, or user counts. Accept: longest string + empty + error states all render without overflow.
8. Images: ratio by role (thumb 4:3, hero 16:9, avatar 1:1), reserve space before load (no layout shift), one radius token, contentScale crop deliberate not stretched. Accept: slow-network screenshot shows reserved boxes, zero shift.
9. Keyboard: imePadding / resizeToAvoidBottomInset + scroll-to-focused-field; primary CTA stays visible or sticky above keyboard; dismiss path exists. Accept: smallest screen + keyboard open, CTA tappable, focused field visible.
10. Feedback: pressed ripple/state <100ms, loading in place (button morph, no full-screen spinner for local action), success confirmed in place, error persistent inline (not toast-only); motion 100–250ms, respect reduced-motion/animator scale. Accept: every action has pressed/loading/success/error states demonstrated.

### Combined audit prompt (Compose/Flutter adapted, paste-ready)
"Act as senior product designer. First inspect the repo, theme/tokens and shared components; preserve all logic, APIs, auth and data; make focused reusable token/component-level changes only; add no dependencies and deploy nothing without approval. Then audit every screen against: one logical leading edge (RTL-safe), semantic color tokens with WCAG AA in both themes, headings ≤3 words naming the job, spacing only 4/8/12/16/24/32dp with ≥48dp targets, cards only for distinct units with token radius/elevation and no nesting, one icon family with accessible labels, realistic fixture data separated from production (never invented testimonials), image ratio by role with reserved space, keyboard-aware insets with CTA reachable and scroll-to-focus, and pressed/loading/success/error feedback at 100–250ms respecting reduced motion. Run analyze/lint and tests, show before/after screenshots light+dark (+RTL, keyboard-open, longest-string states), list each rule pass/fail per screen, and state plainly what you could not verify."

### Final checklist (ship gate)
Leading edge single + RTL mirrored □ semantic tokens, AA both themes □ headings outline reads □ spacing on-scale, targets ≥48 □ cards earn border, none nested □ one icon family, all labelled □ fixtures realistic, prod honest □ image space reserved, no shift □ CTA reachable keyboard-open □ feedback all four states, reduced-motion □ analyze/tests green, screenshots attached, unverified named □
