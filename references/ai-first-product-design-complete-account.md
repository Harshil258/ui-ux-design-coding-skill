# AI-first product design — complete-account watch+listen (2026-12-24)

Coverage: 194 posts enumerated (181 video, 12 carousel, 1 image). 180/181 videos downloaded and watched via ~18-frame contact sheets [W]; 1 video was a story behind a login wall, not bypassed. 109 speech transcripts listened [L]; rest music-only/silent, 6 listen-gaps (speech present, transcript unavailable — frames only, never quoted as listened). Carousels read via stored media text only, marked weaker evidence. No 429 stops.
Honest scope: this is an AI-tools-first account, not a pure UI account. Only a minority of reels teach screen design directly; the rest is prompt/agent workflows and lead-magnet withholding. The transferable value is mined below and labelled. Marketing claims in frames (scores, prices, "in minutes") are unverified — teach the method, never the claim. Slash-"codes" for chatbots are prompt folklore, not product features.

## 1. Hierarchy by job, not completeness [W][L]
Requirement: a utility home (train booking) where 15 equal icons mean nothing stands out. User thought: "book my train / is it on time / where is my PNR — now."
Decision pattern, proven twice (train home, cinema booking home):
- Rank by frequency × urgency. The #1 job gets the biggest card and the only saturated accent; its constraint lives inside the label ("Tatkal opens 10 AM"), not in a banner.
- Status jobs become glanceable live cards: one-tap PNR, live train state on the card, "1 upcoming" on My bookings. The answer is on the card, before the tap.
- Destructive action carries its fear-answer in the label: "Cancel — see refund first".
- Long tail demoted to a monochrome "More services" grid; dead grey space deleted; floating pill tab bar.
- Cinema variant: job order on one screen — movie → nearest cinema → date → showtime availability (Available / Filling fast / 8 seats left) → seats; ads/events below the fold, honestly labelled "Promoted".
- Settling/build order mirrors priority order: hero job settles first, tail last.
- Tradeoff flagged: a hero photo can push the primary action down — cap hero height so job #1 stays above the fold.
Proof frames: `screenshots/ai-first-hierarchy-by-job.jpg`, `screenshots/ai-first-booking-job-order.jpg`.
Rule: audit any home screen by listing jobs in frequency×urgency order; if visual size/saturation order differs, the screen is wrong regardless of polish.

## 2. CTA state morphs with selection [W][L]
Disabled CTA carries the instruction, not silence: "Pick a time to continue" → on selection morphs in place to the named action "Choose seats for 10:40 PM". Same geometry, label = next verb + chosen object. Never a greyed "Continue" that makes the user guess what is missing. (Extends the sticky-bar rule in fashion-variant-picker: prompt, don't silently disable — here the label itself is the prompt.)

## 3. Discoverability is a design fix, not a feature [W][L]
Messaging "jump to date" existed but hid behind Search → tiny unlabelled icon (wrong mental model: users think per-contact, not global search). Fix: a verb-labelled row inside the object's own detail screen (Contact info → "Jump to date") opening a date sheet with one accent CTA.
Rule: before building a feature, check if the capability exists but is unfindable. Measure path length before/after (Profile>Search>icon → Profile>Jump to date). Promote existing capability as a labelled row where the object lives; unlabelled icons are where features go to die.

## 4. AI trust = permission + visibility + undo [W][L] (repeated 3×)
Requirement: agent acts while user is absent. User thought: "do I still feel in control?"
- Permission boundary set in advance: two tiers — do-alone vs ask-first — tiered by irreversibility, labelled by user verb ("You decide" card), not system nouns.
- Visible activity history: what was done, in order, speaker-labelled transcript chips for calls, outcome checklist ("Meeting moved / Apology done / 0 words said").
- Undo for every autonomous action. Ship the control surface before the capability; a feature list is not a trust interface.
- Design the "won't do" list and surface it: no over-engineering, never claim done unverified, never invent APIs; show verification state (checked / unchecked) on agent output.
- Session handoff spec: goal / done / failed-why / next; receiver echoes state back before acting — the echo is the trust moment.

## 5. Invisible cost must become a visible number [W][L] (repeated 4×)
Token/quota cost discovered after spending (a PDF = 3000 tokens, an image = 1200) makes users invent hacks. Rules:
- Show per-action cost before commitment, at the consuming surface (quota bar + "resets in 4h 54m" under the composer, not in settings).
- Translate units for non-technical users: tokens → "≈N chats"; show remaining + reset time + cheaper equivalent path (edit vs follow-up, fresh thread with summary).
- Same for any metered resource: credits, API calls, storage, data. Cost label sits beside its verb, like price beside Pay.

## 6. Uncertainty and stance are designed states [W][L]
Users paste custom instructions to force "admit when you don't know" and "challenge me, don't validate me" because products lack these controls.
- Uncertainty: sources/confidence as first-class UI, "I don't know" as a designed answer state, not a failure.
- Stance control: support vs critique mode picker with before/after preview; agreeable-by-default has a cost — weakest-point-first critique mode must be visible, not prompt-hidden.
- Persona/instructions belong in one persistent, inspectable place with teaching empty states and a single Add CTA; show what is remembered where (scoped context visibility).
- Buried settings fail: if a viral tutorial is needed to find a memory toggle 3 levels deep under a vague label, the IA label failed. Name settings by user verb.

## 7. Taste is the product when generation is free [W][L]
AI makes anything in seconds, so designer value = selection criteria: worth making / make better / why it hits. Generation UI without critique UI produces slop.
- Surface judgement: curated defaults, one recommendation, visible "what was removed and why".
- Critique-card anatomy: named problem / user cost / concrete fix / action item. (Onboarding input too heavy → split + pre-fill; dashboard overload → 2–3 metrics above fold; CTA inconsistency → small button system.)
- Design for the user's moment, price each feature's operational cost (food photos = photographer + CMS + daily updates), merge three features doing one job into one signal, never share admin and user surfaces. "Pretty is optional, clarity is not."
- Skill ordering for designers: psychology/research/IA → systems/WCAG/tokens/handoff → AI interfaces + audit AI output → ship + measure outcomes. AI skills sit after foundations, audit/measure last.
- Judge generated UI on system coherence, not hero shot: AI-default = dark + purple gradient + glow orbs + generic display type; better = cream ground, ink + one accent, type-as-visual, per-section layout variety.

## 8. Migration / deprecation UX [W][L] (repeated 2×)
For destructive platform changes, lead with loss, not new-feature benefits:
- Audience + deadline pill first frame; what-moves / what-stays ledger (✓ migrates / ✗ stays behind); explicitly name what does NOT move, export format, link breakage.
- One claim per card, operative words in one accent; verdict colour only on ✓/✕ chips.
- Setup/migration flows checkpoint-by-checkpoint including scary steps (permission dialog, file name/size, exact menu item zoomed). Hiding steps kills install trust. Enlarge only the make-or-break control.

## 9. Generated-report template [W] (repeated ~10×)
Personalised AI reports converge on one anatomy; reuse it, fix its gaps:
artefact visual (user's own photo/plan) → hero score/verdict → spatial callouts anchored to the artefact (dotted leader lines + side panel, never under-image captions) → labelled breakdown bars/cards → strengths before fixes → do/avoid lists (avoid-list as valuable as do-list) → priced action plan → verdict repeated.
- Score alone changes nothing: score + why + threshold + top-3 actions.
- Health-adjacent: disclaimer on the artefact itself ("not a diagnosis"), not only in the prompt; score → metrics → disclaimer → routine.
- Density = credibility texture in marketing, illegibility in product: headings/scores must read; dense body as proof texture only. Translucent text over photo fails blur test — scrim or solid panel.
- Reveal pacing: anticipation beat → hold finished artefact full-frame and still. Result screen, not chat bubble. Generation placeholder reserves final aspect ratio so layout never jumps.

## 10. Colour trios, applied or it didn't happen [W][L] (repeated 4×)
16 additional trios frame-verified with hex, each proven incrementally on a poster in spoken order (name + hex together, swatch stack → applied mockup → recap grid). Roles hold: light ground + saturated anchor + contrasting accent; accent small and repeated (badge, dots, one object). Examples: #16202E/#484F9C/#E2412C; #F2ECE0/#C47478/#8DB68C; #B2D1EA/#205AD6/#FEE45A; #8ECBEE/#D7281E/#FFFFFF; #E5DCC2/#293B8C/#7A1F2D; #6B5FC7/#F4EBC2/#A3D44A; #5F6236/#CDBEEB/#F4A9B1. Contrast must be computed before text use (see color-combinations catalog); swatches alone teach nothing — always show roles applied to a real artefact, added in application order.

## 11. Settling grammar: fixed anchor, accumulating evidence [W] (repeated ~15×)
Her core template, transferable to onboarding/checklists/catalogues/summaries:
fixed hook header settles frame 1 and persists → background/creator blurred and demoted → one frosted card in fixed geometry → rows stagger-append top-down into pre-numbered empty slots (chunk 3×8, ghost numerals, ≤6-word benefit per row, one moving highlight) → verdict/CTA in the same shell. Layout never moves; one token moves. Captions colour-highlight only pain words. Giant pale step numeral as background + small high-contrast pill = always know where/how many left.
Background vs text: photographic backgrounds always dimmed or text on pills before white text; one accent carries all emphasis; split face + evidence composition; proof/result settles before method, CTA last.

## 12. Anti-patterns — do not copy into product [W][C]
- Withholding: hook on screen, substance only in caption/DM/comment-to-unlock. Guidance outside the flow doesn't exist. In product: answer on the surface or it isn't designed.
- Static claim + unseen screen = dead frame; static works only when emotion/reaction is the product.
- Inconsistent proof numbers (voice vs frame mismatch), payoff typos, unqualified promises — verify every number on the artefact against its source before shipping.
- Redaction: screen recordings exposed personal email/phone/birth details unredacted. Share/export flows need a redaction preview; pixelate identity while keeping shape/structure legible.
- Headline overclaiming row state ("erased" vs "in process") — status lists: uniform ✓+name+state rows, headline must match the weakest row.

## Compose / Flutter notes [S]
- Job-ranked home: `LazyColumn`/`ListView` sections in frequency order; hero job card accent-filled, tail grid monochrome; live status via `StateFlow`/stream into fixed-height cards (no reflow on update).
- CTA morph: `AnimatedContent`/`AnimatedSwitcher` on label keyed by selection state; disabled-with-reason = enabled-looking container, muted label naming the missing choice, tap scrolls to picker.
- Permission tiers: enum `Autonomy { AUTO, ASK_FIRST }` per action type; activity log list + undo `Snackbar` with action; verification chip state on agent output.
- Cost label: quota state hoisted beside composer; `LinearProgressIndicator` + reset countdown tabular; cost chip on attachment before send.
- Accumulating list: pre-sized container, items `AnimatedVisibility`/`AnimatedList` append, single highlight index state; reduced-motion = instant append.
