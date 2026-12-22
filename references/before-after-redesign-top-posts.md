# Before/after redesign — top-liked older posts evidence

The 25 top-liked older posts behind `before-after-redesign-system-complete-account.md`. Open for dark-mode/accent exact values, the gyroscopic Figma technique, meme vs teachable performance, A-or-B mechanics, or the account's content system.

## Scope and evidence limits

**Observed:** 25 posts, 1,151–13,977 likes, median 1,644 likes; 5–2,443 comments, median 26. Formats: 11 video, 10 carousel, 4 image. Dates in the source span 2023–2026. The top post alone holds 21.8% of all likes in the set; the top 3 hold 39.7%.

**Synthesis / caution:** This is a top-liked selection, not a representative feed sample. There are no views, saves, shares, reach, follower counts, or posting-time controls, and account size presumably changed across the date range. So the analysis can identify mechanisms present among winners, not prove causation or estimate flop rates. Comment counts are especially non-comparable: keyword lead magnets and A-or-B votes manufacture comments by design.

### Primary-intent counts (mutually exclusive, analyst-assigned)

| Primary intent | n | Median likes | Median comments | Range of likes |
|---|---:|---:|---:|---:|
| Teachable: rule, tutorial, or redesign breakdown | 10 | 1,464 | 46.5 | 1,151–13,977 |
| Meme | 5 | 1,870 | 25 | 1,169–7,179 |
| Showcase / concept / product demo | 6 | 1,607 | 21 | 1,224–3,811 |
| A-or-B opinion poll, no answer given | 2 | 2,245 | 270.5 | 1,644–2,845 |
| Reference / inspiration collection | 2 | 1,407 | 12.5 | 1,233–1,581 |

Secondary tags overlap: the API analogy is teachable content in meme clothing; the pizza builder is both demo and lead generation; the sofa and pillbox carousels are teachable breakdowns that also sell studio services.

## What made the high performers

### 1. Gyroscopic 3D Figma effect — 13,977 likes, 80 comments

**Observed:** 1.95× the second post and 8.5× the set median. The hook is an apparent impossibility plus constraint removal: 3D motion in Figma, no code, no After Effects, three frames, one plugin. The proof is physical — the published link is opened on a phone, motion permission is granted, and tilting turns the character's head. One memorable secret carries the tutorial: move existing anchor points, never add new ones.

**Synthesis:** This stacks four advantages no other post combines: (a) a result that looks impossible in the named tool, (b) a tiny input cost (3 frames, 1 plugin, "two minute trick"), (c) proof on a real device rather than a mockup, and (d) replicability — the viewer can imagine doing it tonight. It is also legible to non-designers in the first seconds, widening the audience beyond the niche. Notably, comments are only 0.6% of likes: this is awe/save/share-shaped engagement, not discussion.

### 2. Wireframe → Mockup → Final Product meme — 7,179 likes, 28 comments

**Observed:** A three-row degradation joke using a universally recognized children's show: line drawing, polished original, messy adult party costumes.

**Synthesis:** Zero learning cost, instant before/after contrast, and an insider truth (the shipped product never matches the mockup) wrapped in familiar IP. Like the gyro post, likes vastly outrun comments — recognition and forwarding, not debate.

### 3. "Dark mode is not #000000" — 4,257 likes, 26 comments

**Observed:** The strongest pure-teachable carousel. Every claim carries a number: base #121212, elevation steps to #383838, text at 87/60/38% white with contrast ratios 14.2/7.2/3.6:1, accent softened from 2.5:1 to 7.1:1. Slide 6 is an explicit cheat sheet of all 10 hex codes; the CTA is "save it and send it to your dev."

**Synthesis:** Universal recurring pain + exact stealable values + a named recipient for the send. It teaches a system (lighter = higher because shadows have nothing to fall on), not a palette. That is why it beats the two color-collection posts by roughly 3.5×.

### 4. Build-your-pizza ordering demo — 3,811 likes, 2,443 comments

**Observed:** Handheld phone, toppings dragged on one by one, price climbing $14.00 → $28.50 with each addition, then a "Fire it" flame payoff at 480°. The comment count is 64% of likes, driven by a comment-a-keyword CTA aimed at restaurant owners.

**Synthesis:** Direct manipulation with visible state change (topping appears, price moves, status copy reacts: "Looking extra cheesy") makes the product feel real in a way static screens do not. But the comment number is a lead-gen artifact, not organic discussion, and the buyer-targeted CTA narrows the audience even as it monetizes it.

### 5. Kotak Mahindra bank redesign — 3,549 likes, 32 comments

**Observed:** Sketchbook wireframes → digital screens → labeled BEFORE/AFTER pairs for login, home, and account activity, ending with a sketchbook product plug.

**Synthesis:** A named, locally familiar institution gives instant stakes; the hand-drawn-to-digital process shows craft, not just outcome; before/after pairs let viewers judge improvement without reading. The product plug rides along without being the content.

### The pattern across the top tier

**Synthesis:** Winners share (1) a first frame that states a contrast or impossibility, (2) a concrete artifact — phone in hand, hex codes, before/after pair, price ticker, (3) specificity with numbers or named brands/tools, and (4) an action matched to the content: replicate it, send it to a dev, vote, comment a keyword, forward the joke. Polished showcases without a decision or lesson sit at the floor of this set (Nike speed-UI 1,234; console store 1,224; signup screens 1,668) despite good craft. Reference collections without usage rules also sit low (color sets 1,233; app evolution 1,581) — pretty and nostalgic, but nothing to decide or steal.

## Domains

**Observed (primary subject, non-exclusive tags):**

- Generic UI systems and patterns: dark mode, navigation styles, cleaner-UI rules, accent/ink contrast, color sets — 5 posts, including the #3 performer.
- E-commerce / product pages: sofa, AR sneakers, Nike, console game store — 4, plus a rental listing A-or-B.
- Food ordering: pizza builder as primary; a food-delivery screen also backdrops one meme.
- Fintech: Kotak bank redesign — 1, but top-5.
- Health: medication reminder redesign — 1.
- Auth/onboarding: signup showcase and social-login correctness quiz — 2.
- Project management list-vs-grid, developer concepts (API analogy), famous-app evolution — 1 each.
- Figma craft itself: gyro tutorial, plugin roundup, prototype-wiring meme — 3.
- Workplace/process humor: the remaining memes.

**Synthesis:** Domain matters less than decision density. The same e-commerce domain produces both the pizza demo (3,811, interactive state) and the Nike/console showcases (~1,230, static polish). Generic system topics win when they ship exact values; named-brand redesigns win when the brand is familiar enough to create stakes. Health and furniture — unglamorous, high-consequence decisions (next dose, will it fit) — support the strongest breakdown format even at modest like counts.

## Flaws and fixes extracted

**Observed fixes taught in the posts:**

- **Dark mode:** Pure #000000 causes glare and kills depth. Fix: start #121212, lift each elevation layer lighter (#1E1E1E cards → #383838 dialogs), dim white text to 87/60/38%, soften the accent until it passes contrast on dark.
- **Sofa product page:** The deciding question (will it fit?) was buried in line three of 10px description text under a sale banner, caps title, and dropdown. Fixes: dimensions as four standalone numbers with View-in-Your-Room beside them, price led at 26px bold with struck-through original and one sale tag, color dropdown replaced by visible swatches, two caps buttons replaced by one sticky Buy/Add bar, delivery as a single row.
- **Pill reminder:** Six identical pale tiles with identical icons and identical PENDING chips hid the dose due now, under a gradient chart and a caps warning banner. Fixes: due-now doses first in one card with Skip/Take, overdue dose as one line above, 92% chart replaced by a week of rings so the missed day shows itself, medicines drawn as they actually look (white oblong, yellow softgel, tan oval), refill demoted to one quiet row.
- **Cleaner UI:** Too many colors → restrained three-color scheme; too many fonts/weights → two; cramped spacing → padding that also fixes touch targets; heavy shadows → borders; decorative background shapes → removed. Caption adds hierarchy and filter chips.
- **Accent color:** White text on amber sits at 2.9:1 and fails; the fix is dark ink on the amber, not a darker amber. Teal/cobalt/rose carry white at ≥4.9:1. Rule: an accent must survive the words placed on it; specify accent + ink + surface as a triad.
- **Social login:** Brand-colored buttons for each provider compete with each other and blur individual actions. Fix: neutral/white buttons with colored logos only.
- **Navigation:** Eight established patterns (grid, side menu, tab bar, FAB, sheet, overflow, rectangular, rudder); the stated flaw is inventing when best practice exists.
- **A-or-B trade-offs:** List = depth, one project at a time; grid = breadth, three previews. Rental card: price/button below the photo on white vs overlaid on a photo gradient with price as a top pill.

**Synthesis — flaws in the posts themselves:**

- Showcase posts (signup, Nike, console, color sets, app evolution) show no rationale, states, errors, accessibility, or outcomes; the signup carousel still carries lorem ipsum, and color sets give hex grids with no roles or contrast guidance — the exact weakness the dark-mode and accent posts correct.
- The Kotak video displays realistic account numbers and balances; the rental card shows a full street address. Even if fabricated, realistic financial/personal data in mockups is a bad habit to model.
- The gyro trick depends on an external publish step and a gyroscope permission prompt; no fallback is shown for denied permission, desktop, or reduced-motion users.
- The API analogy labels the actors but never shows a request, response, auth, or error — memorable, but shallow.
- The pizza demo never addresses quantity, half-and-half toppings, allergens, or drag alternatives for motor accessibility; the price nearly doubles without any friction cue.
- Redesign breakdowns assert improvement without metrics, user testing, or edge cases (long medicine names, out-of-stock sizes, dose conflicts).

## Motion and Figma techniques

**Observed:**

- **Gyroscopic morph:** Three frames of one character (head left/center/right), anchor points nudged but never added so paths correspond, interpolated by the Shapelax plugin, published as an embed, driven by device orientation. The technique is correspondence-based morphing, not 3D.
- **Direct-manipulation state animation:** Drag toppings onto the pizza; each drop updates the visual stack, the price, and status copy; a final "Fire it" state triggers flame animation — motion as feedback for a transaction.
- **Process timelapse:** Hand sketch → screen build → before/after (Kotak); blank frame → duplicated product cards → detail view (Nike speed-UI). Speed itself signals fluency.
- **Prototype-wiring pan:** A dense web of blue prototype connectors across dozens of screens, used as a visual punchline about complexity.
- **AR overlay:** Real-time 3D shoe models floating over changing virtual backgrounds on a held phone, ending on a question CTA.
- **Diagonal split reveal:** Console store design shown half "see it in action," half hero robot/controller, with design-tool UI overlaid mid-transition.
- **Plugin stack tutorial:** Blobs for abstract shapes + heavy blur for gradient backgrounds; a component tile with variants run through Simple Randomizer for non-repeating patterns; corner smoothing + border + Beautiful Shadows for mockup depth; Use Contrast to check, step, and flip colors to accessible values.
- **Static motion substitutes in carousels:** Component-by-component isolation of before/after (sofa, pillbox), a cheat-sheet slide, and palette-then-applied-card alternation (accent colors).

**Synthesis:** Motion earns its keep when it proves something — tilt response, price/state feedback, process fluency, AR presence. Motion as decoration (console store, meme audio over a static design) lands at the floor. The teachable recipe format is consistent: name the constraint removed, keep inputs countable (3 frames, 1 plugin, 4 changes, 10 hex codes), state one secret rule, and end with proof on a real device or a stealable artifact. Figma is the default stage; the one Adobe XD post is a static showcase, reinforcing that the account's craft identity is Figma-native.

## A-or-B mechanics

**Observed:** 3 comparison posts total. Two are open opinion polls with no answer (list-vs-grid 2,845 likes / 375 comments; rental card 1,644 / 166). One is an answered quiz (social-login buttons 1,265 / 65, answer revealed on slide 2 with check/X and rationale). Open polls average a 10–13% comment-to-like ratio versus a set median near 1.6%; the answered quiz sits at 5.1%.

**Synthesis:** The one-letter vote is the lowest-effort comment in the set, and it lets viewers signal expertise publicly — that, not the design content, drives the comment counts. The list-vs-grid poll is the cleaner instrument: one structural trade-off, depth vs breadth. The rental poll changes several variables at once (price position, button color, overlay treatment), so votes measure taste, not a testable hypothesis. Neither poll supplies context — user task, device, accessibility needs — so results cannot support a design decision, and no follow-up answer post appears in this set. The answered quiz trades raw engagement for teachability and save-worthiness: it is the only A-or-B that leaves the viewer knowing something. Best use of the format, by this evidence: poll for reach, then close the loop with a rationale post; or skip the poll and teach the rule directly as the login quiz does.

## Memes vs teachable (kept separate)

**Observed:**

- Memes: 5 posts, all carrying the FridayMeme label. Median 1,870 likes, median 25 comments, and no meme exceeded 28 comments — including the 7,179-like Teletubbies post. Formats: three-stage degradation, split-screen contrast (electricians vs Figma wiring; food app vs bungee platform; empty site vs deadline timelapse), and a four-slide meme dump.
- Teachable: 10 posts. Median 1,464 likes, but that is skewed by the gyro outlier; excluding it, the teachable median is 1,265. Median comments 46.5, inflated by two keyword-CTA redesigns (232 and 269 comments).
- Hybrids: the API analogy (1,954 likes) and a layout-grid shortcut joke inside the meme carousel show meme wrappers carrying one usable fact.

**Synthesis:** Memes are the reach and identity layer: insider pain (tangled prototypes, deadline procrastination, designer-vs-developer blame, shipped-vs-mockup gap) recognized in under two seconds, forwarded rather than discussed. They build community belonging but transfer no skill, depend on borrowed IP/formats, and carry brand-safety risk — the top meme's payoff is revealing party costumes, and two memes lean on designer/developer stereotypes. Teachable posts are the authority and utility layer: lower median likes, but they produce the saves, sends-to-dev, file downloads, and studio leads that memes cannot. Judging memes by comments or teachables by likes misreads both; the set's healthiest pattern is the hybrid — a joke or impossible demo on the surface, one stealable rule underneath.

## The recurring system

**Observed:**

- Credit-and-community era: 19 of 25 posts carry a "Brain By" creator credit; 13 use a "find your way into our community" hashtag invitation and 5 a "catch my attention" variant. Older captions stuff 20–30 hashtags; the 2026-dated posts use 0–10 and replace hashtag volume with long teaching captions.
- Keyword lead magnets: 4 posts (pizza, sofa, pillbox, accent colors) trade a comment keyword for a file, kit, or link; their median is 1,224 likes but 250.5 comments. Two of them add an explicit studio-services pitch.
- Save/send CTAs appear on the system-teaching posts (dark mode, navigation, sofa, pillbox); vote CTAs on A-or-B; follow-for-hacks on the gyro tutorial.
- Repeated structures: before/after pairs, exactly-four-changes breakdowns, cheat-sheet slides, palette-then-applied-example alternation, split-screen meme contrast, sketch-to-screen process.

**Synthesis:** The account runs a three-layer system. (1) **Curation with credit** supplies volume and community goodwill — most of this set is other designers' work, reposted under a consistent credit + community-hashtag frame. (2) **Memes and polls** supply reach and comment volume on a predictable cadence (Friday memes; A-or-B whenever a binary trade-off exists). (3) **Original teachable breakdowns** supply authority and revenue: a pain-named hook ("Your sofa page hides the size in a paragraph"; "Your pill app lists six pills when people need the next one"), four numbered fixes, a component-built Figma file as the lead magnet, and a studio pitch. The newer posts show the center of gravity shifting from layer 1 to layer 3 — fewer hashtags, longer captions, owned artifacts. The risk in that shift is visible in the numbers: lead-gen posts trade likes for comments, so reach must still be fed by the meme/poll/impossible-demo layer or the funnel starves.
