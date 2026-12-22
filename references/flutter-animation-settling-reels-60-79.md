> Detail file for `flutter-animation-settling-complete-account.md` — reels #60–#79 by plays descending: chunk shape, compact per-reel index, cross-reel counts, and bottom line. Full per-reel evidence is in the two detail files under `## Detail Files`.

# @zeepalm.labs — Chunk 3 Analysis (Reels #60–#79 by plays)

## Evidence discipline

- **[O] Observed** = explicitly stated in `chunk3.md` narrative / on-screen text. **[S] Synthesis** = Flutter implementation or motion interpretation implied by the described UI; it is **not** evidence that the reel used that technique.
- The digest contains no frame timings, curves, velocities, or transition recordings, so **no duration or easing below is claimed as observed**. “Smooth,” “falling,” “pendulum,” “swirling,” and “bloom” are used only where the digest itself uses them [O].
- Most reels show an iPhone simulator beside source code [O]. That proves a flow was demonstrated; it does not by itself prove entry stagger, overshoot, Hero use, or exit choreography.
- Several items are not Flutter-source evidence: #63 and #67 show React/JSX (and GSAP in #63) [O]; #62/#73 advertise multiple frameworks [O]; #72/#79 are icon-pack promos [O]. For those, “Flutter technique” means a Flutter equivalent [S].

## Chunk-level shape

- **20 reels**, plays descending from 2,661 (#60) to 234 (#79) [O].
- **Health / care / wellness / fitness / nutrition / mood / journal:** 13/20 — #60, #61, #64, #65, #66, #68, #69, #70, #71, #74, #75, #76, #78 [O].
- **Onboarding / setup / paywall-first flow:** 9/20 — #60, #61 welcome, #64, #68, #70, #71, #73, #75, #78 [O]. **Dashboard or hub reached/shown:** 8/20 — #60, #61, #64, #66, #67, #69, #71, #76 [O].
- **Simulator + code side-by-side:** 17/20 — all except the more produced kit/promo pieces #70, #72, #79 [O].
- **Explicit on-screen animation labels:** 2/20 — #70 and #77, each enumerating 10 named effects [O]. These are the strongest choreography evidence in the chunk.
- **Repeated product families, not independent designs:** Compass/Care setup #68/#70/#75 (3), Aira #64/#77 (2), Icon Packs #72/#79 (2) [O]. Cross-reel counts must be read with that duplication in mind.

## Per-reel index

One line per reel: flow, evidenced motion, and the implied Flutter route [S]. Screens, components, layout settling, and every not-evidenced field are in the detail files.

- **#60 HealthQuest gamified fitness (2,661):** cosmic hero (LEVEL UP YOUR HEALTH, 4 pillars) → START JOURNEY, LVL 01→02 → CREATE YOUR HERO form → CHOOSE YOUR MAIN QUEST (Hydrate + WARRIOR) → dashboard Aria, Level 12, score 87, 7-day streak, quest progress [O]. Pillars “appear” [O]; stagger/settle/exit/Hero not evidenced. [S] Step state machine, `AnimatedSwitcher`, selectable `AnimatedContainer` cards, progress tween; keep CTA anchored while content swaps.
- **#61 CareCircle family health (2,627):** welcome → Sara dashboard, 5-member circle → Grandpa Joe (78, vitals, timeline, missed Metformin, Nudge) → Meds 11/12, 92% → Metformin detail → mark taken → 100% → home 5/5 well, 12/12 meds [O]. “SMOOTH” is a caption claim only [O]; no settle/Hero evidence. Bottom nav persists [O]; the settle is data reconciliation across detail, tab, and home [S]. [S] Shared state so mark-taken propagates, status `AnimatedSwitcher`, progress-ring tween; do not infer Hero from tap navigation.
- **#62 Uber Eats redesign, multi-framework (2,557):** framework intro → home/search/categories → Pizza → Katsu Sando menu → cart $29.48/$46.96 → checkout → tracking “On the way! 24/25 min,” courier Alex, map animation [O]. Sticky “View cart” bar [O]; sheet/Hero not evidenced. [S] Slivers for collapsing header, sticky bottom bar, cart `AnimatedSwitcher`, map polyline/marker interpolation. Motion is not framework-specific proof [O].
- **#63 Ember steakhouse, scroll story (2,519):** React/GSAP code, not Flutter [O]. Single scroll narrative: hero → “Scroll to book” → Table 7 card → steak over flame, grill ~463°, internal 18.0→43.0°C → copy beats → stats (14 hours, 45 days, 1 flip) [O]. Trigger is scroll; scroll-scrubbed progression is the evidenced model [O] — the chunk's clearest **scroll-as-timeline**. Pinning is [S], not evidenced. [S] `CustomScrollView` + scroll-offset interpolation; frame-accurate video scrubbing needs care.
- **#64 Aira Health AI assistant (2,488):** assistant-avatar carousel → Jenny Wilson dashboard (Wellness Score 87, metrics, weekly chart, reminders) → Voice screen with animated listening orb [O]; orb mechanics ND. [S] `PageView` carousel with offset-based scale/opacity, sliver dashboard, orb via `CustomPainter`/shader or layered rings.
- **#65 Journal random-question app (2,429):** depth tabs Surface/Personal/Honest/Raw, “Shake your phone” prompt (shake instructed [O], triggering not evidenced) → prompt swap → answer, feeling emoji, Add to Journal → calendar + entries → Ava Moreau profile sheet (5-day streak, 3 entries, 1,284 words) → return [O]. Sheet explicit [O], presentation ND. [S] Prompt-keyed `AnimatedSwitcher`, `showModalBottomSheet`, accelerometer shake if implemented.
- **#66 Meal planner / fitness progress (2,375):** meal schedule May 2025 → Progress Daily (65% step goal, 1,024 Cal, 65.0/75 kg) → Calendar Nov 2026 → Statistic (4,336 avg steps) [O]. “TOO SMOOTH” is a caption claim only [O]. Repeated header + date/tab selector + summary + list [O]; stable selector position makes swaps feel like one instrument panel [S]. [S] `TabBar`/`IndexedStack`, date-bound `AnimatedSwitcher`, custom-painter charts.
- **#67 Aurum AI wealth network (2,368):** React/JSX, not Flutter [O]. Bitcoin-centered node graph → panels → asset detail (AI sentiment 38%) → sell 0.09 BTC (25%/50%/Max, proceeds $8,983) → “Sold” → detail updates (sentiment 53%, holdings/value/return) [O]. Graph physics is **not** evidenced by a network visual; panel form unspecified. [S] `CustomPainter` + hit-testing, camera transform, overlay panels, numeric tweens; springy node physics would be added synthesis.
- **#68 Compass Care onboarding, long form (2,354):** Welcome Alex → medication scan (Lisinopril auto-fill) → family invite → Crisis Mode → calendar → “Who are you organizing care for?” [O]. No motion evidenced in this reel; do not back-port #70's labels. Repeated template (card cluster, headline/body, Continue) [O] — template stability lets content carry progression [S]. [S] Step machine with `PageView`/`AnimatedSwitcher`.
- **#69 Reforma movement & recovery (2,175):** home Alex, Recovery 89 → Body Check-in 3D avatar, tap shoulder/knee, pain High, save → home Recovery 89→72 → shoulder session with avatar preview (Wall Slides/Shoulder Rolls/Band Pull Aparts) [O]. “Check-in saved” form ND; shared-element transition not evidenced. [S] Avatar asset with positioned tap targets/markers, score tween; do not claim real-time 3D rendering.
- **#70 Compass Care onboarding UI kit, labeled effects (1,810):** welcome → scan → name → family → mental-load question → who-you-care-for → falling appointment cards → parent photo → subscription ($3.19/wk monthly, $1.67/wk yearly) → confetti “You're officially set up” [O]. Labels [O]: “Medication scan” 01/10, “Living compass” 02/10, “3D page swing” 03/10, “Cloud wipe” 05/10 (04 not captured), “Pendulum cards,” “Falling cards,” “Photo iris,” “Counter prices,” “Confetti finish.” Pendulum/falling are the chunk's clearest card-motion evidence; spring parameters not evidenced. [S] Perspective `Transform`, `ClipPath` cloud/iris reveals, top-pivot pendulum rotation, staggered falling cards, price tween, confetti painter.
- **#71 Nouriva nutrition onboarding loop (1,706):** floating vegetables around salad bowl → benefit icons swirling above phone mockup → dashboard (1,800 kcal, 2.5L water, Weekly Goal Achieved) [O]. Arrow trigger; ambient float/swirl continuous [O]. [S] `PageView` + repeating `AnimationController` sine offsets with phase offsets (values synthesis only).
- **#72 Icon Packs promo, style catalogue (1,498):** not an app flow [O]. Animated icons → 8 style systems (Liquid Glass, Sculpted 3D, Machined Metal, Cyber Neon, 16-bit Pixel, Isometric 3D, Neo-Brutalist, Swiss Minimalist) → use-case packs → 61 packs/2,928 icons/SVG → grid → brand [O]. Timed promo cycling; per-icon stagger ND. [S] Catalogue pattern only (`GridView`, token swap, style-keyed `AnimatedSwitcher`); promo editing is not app-motion evidence.
- **#73 Spotify Premium paywall (1,313):** multi-framework intro → dark benefits page → Go Premium → plan bottom sheet (Individual $11.99/Duo $16.99/Family $19.99/Student $5.99) → bright-green Welcome, animated musical notes, Start listening [O]. Sheet explicit [O], drag/dismiss ND. [S] `showModalBottomSheet` with bound CTA price, route replacement to success, notes particle overlay.
- **#74 ADHD mood check-in (1,114):** “How are you feeling right now?” cycles OKAY → ENERGIZED → OVERWHELMED → FOCUSED → DRAINED, face + color + descriptor swapping together [O]; interpolation vs cut ND. Note “Three deadlines, skipped lunch” → “Logged - drained.” bottom confirmation [O] (toast/snackbar [S]). Layout settling by restraint: chrome fixed, expressive element carries state [S]. [S] `AnimatedSwitcher`/`AnimatedContainer`, layered-painter face if morphing, `SnackBar`.
- **#75 Care setup onboarding finale (1,091):** three questions → name Alex Rivers → add parents (Patricia Rivers, photo) → reminder channels Push/SMS/Email → plan ($3.24 monthly / $1.91 yearly, 30-day trial) → “You're officially set up” checklist + dashboard CTA [O]. No motion evidenced; do not import #70's confetti/counter labels. [S] Wizard state machine, selected-option `AnimatedContainer`, validation-gated CTA, success route replacement.
- **#76 LULL mood states + slider (1,072):** Energy 88, Endurance 46, Balance 76, Sleep Ready 74, each with character + advice; slider drag (later 52 Endurance, 87/88 Energy) and Today/Home/Insights tabs [O]. Score, label, character, and copy change together in fixed slots [O]; release behavior ND. [S] Slider bound to state, threshold mapping to mood, character/copy `AnimatedSwitcher`; hysteresis at boundaries would avoid flicker (not observed).
- **#77 Aira AI Agent Kit, labeled effects (1,036):** labels [O] 01–10: Shader orb, Live transcript, Orb bloom, Model picker (Opus 4.8/Sonnet 4.8/Haiku 4.5), Card to chat, Smart alerts (stack of 3), Voice to chat, Streaming reply, Auto follow-up, Prompt cards. Card-to-chat is the chunk's strongest shared-element-like transition [O label; S classification as Hero]; exact geometry ND. Composer persistence anchors mode changes [S]. [S] Fragment shader or painter orb, Hero/`OpenContainer` card→chat, token-by-token reveal, `AnimatedList` alerts. “Pure Flutter, every pixel animated” is the reel's claim [O], not verified.
- **#78 Vita health onboarding, bubbles (921):** code files `wabi.dart`, `bubbles.dart` [O]. Swipe up to enter → liquid-like bubble rise → “Meet Vita” with Apple/Google auth → drag central bubble → dozens of translucent bubbles float up, can be popped/moved [O]. Liquid quality stated [O]; spring parameters not evidenced. [S] `CustomPainter` particle system with `Ticker` update and gesture hit-testing; the play layer must not block auth taps.
- **#79 Icon Packs, one icon six styles (234):** heart icon → six styles (Swiss hairline, 3D clay, neo-brutalist, liquid glass, cyberpunk neon, champagne gold) → folder-path swap `assets/icons/neon/` → 16-icon grid per style → “48 icons in every style, 6 styles, 24×24, SVG + Flutter” [O]. Fixed grid, swapping skin [O grid; S identical positions]. [S] Theme/asset-folder swap, style-prefixed `SvgPicture.asset`. Lowest plays in chunk [O]; asset-catalogue content underperforms app-flow demos here, though one reel is not a causal test [S].

## Cross-reel patterns (counts)

### Flow architecture
- **Onboarding → proof/dashboard:** #60, #64, #70, #71, #75, #78 end or culminate in dashboard/success/auth proof [O] (6). #68 ends mid-setup question [O]; #61 welcome → dashboard [O]. Pattern: promise → personalization → populated result, never ending on an empty form [S].
- **Hub-and-detail with state reconciliation:** #61 (mark dose → home 12/12), #67 (sell → holdings update), #69 (check-in → recovery 89→72) [O] (3 clearest). #62 cart→tracking and #65 add→journal are looser versions [O] (5 total). The satisfying beat is the **return trip showing changed state**, not the detail screen itself [S].
- **Single-screen state toy:** #74 mood face, #76 mood slider, #78 bubbles, #63 scroll story [O] (4). One expressive element carries the whole reel.
- **Catalogue of effects:** #70, #77 numbered 10-effect tours [O] (2); #72/#79 style catalogs [O] (2). Labels make motion legible to developers even without narration [S].

### Triggers
- **Tap CTA / Continue:** near-universal in app demos — #60, #61, #62, #64, #65, #66, #67, #68, #69, #70, #71, #73, #74, #75, #77 [O] (15).
- **Selection that instantly re-skins/re-scores:** #60 quest, #62 category, #64 avatar, #65 depth/mood, #66 date/tab, #67 node, #69 body part, #73 plan, #74 mood, #75 answers, #76 slider, #77 model [O] (12). Selection feedback is content-level (color/face/score/copy), not just a checkmark [S].
- **Direct manipulation beyond tap:** #63 scroll-scrub, #67 node tap-to-focus, #69 avatar tap targets, #76 slider drag, #78 swipe/drag/pop [O] (5). These are the most “alive” demos because input is continuous or spatial [S].
- **Ambient/idle motion explicitly described:** #62 map, #64 listening orb, #71 floating/swirling, #73 musical notes, #77 shader orb, #78 bubbles [O] (6). Ambient motion clusters on hero/voice/success moments, not on dense data screens [S].

### Entry, stagger, settle, exit — evidence limits
- **Explicit stagger:** 0/20 described with order or delay [O absence]. Falling/pendulum cards (#70) and bubble release (#78) imply sequenced items [S], but no stagger is evidenced.
- **Explicit overshoot/spring:** 0/20 [O absence]. “Pendulum,” “falling,” “liquid,” “bloom,” “swirling” name motion qualities [O]; none proves a spring curve.
- **Named page transitions:** #70 3D page swing + cloud wipe [O] (1 reel, 2 transitions). All other page changes are navigation facts without transition description [O].
- **Exit choreography:** almost never described; exceptions are implied by wipe/swing (#70), swipe-up entry (#78), and bottom confirmation (#74) [O]. A skill built from this chunk must not claim exit patterns as observed.
- **Hero/shared element:** 0/20 explicitly evidenced. Strongest candidate: #77 card-to-chat [O label]. Candidates by structure: #61 avatar/med detail, #62 restaurant header, #64 avatar, #67 node→panel [S].

### Sheets, modals, overlays
- **Explicit bottom sheet:** #65 profile sheet, #73 plan sheet [O] (2). **Panels/pickers/confirmations of unspecified form:** #67 panels/overlays, #69 saved confirmation, #74 bottom confirmation, #77 model picker [O] (4).
- Pattern [S]: sheets are used for **secondary commitment** (choose plan) or **summary** (profile stats), while primary flow stays full-screen.

### List/card motion and layout settling
- **Cards as the universal unit:** quest, family, restaurant, menu, dashboard metric, medication, workout, appointment, plan, prompt, alert cards across #60–#77 [O] (at least 15/20). **Card motion explicitly named:** only #70 pendulum/falling cards and #77 prompt cards/card-to-chat [O] (2); elsewhere cards are layout, not evidenced motion.
- **Sticky action bars:** #62 view-cart, #73 sheet Continue, onboarding Continue CTAs #68/#70/#75 [O]. [S] The CTA stays put while cards/content move — layout settling is mostly CTA anchoring.
- **Fixed chrome, swapping content:** bottom nav #61/#62/#69/#76 [O] (4); onboarding scaffold #68/#70/#71/#75 [O] (4); fixed expressive slot #74/#76 [O] (2); fixed grid, swapping skin #79 [O] (1).
- **Dense dashboard settle:** score + streak/status + list is the recurring final composition — #60, #61, #64, #66, #69, #71 [O] (6).
- **Success simplification:** #70 confetti finale, #73 green welcome, #75 checklist [O] (3) — density drops, one CTA remains. [S] Celebration = subtraction + one ambient effect.

### Components recurring
- Score/percent hero numeral: #60 87, #61 92→100%, #64 87, #66 65%, #69 89→72, #76 88/46/76/74 [O] (6).
- Avatar/character as identity anchor: #60, #61, #64, #68/#70/#75 family, #69 body avatar, #76 characters [O] (8 counting Compass family rows).
- Segmented/tab selector: #60 difficulty, #61 nav, #65 depth, #66 tabs/filters, #67 buy/sell, #76 nav [O] (6). Progress bar/ring: #60 quests/XP, #61 adherence, #66 step goal [O] (3 explicit).
- Price/plan cards: #70, #73, #75 [O] (3) — paywall appears inside care onboarding twice, standalone once.

### Flutter technique synthesis [S]
- Default stack implied across chunk: step/wizard state machine + `AnimatedSwitcher` for content swaps; `IndexedStack`/`NavigationBar` for hubs; selectable `AnimatedContainer` cards; `TweenAnimationBuilder` for scores/prices/progress; `showModalBottomSheet` for plan/profile; `CustomPainter`/shader for orb, bubbles, graph, confetti; scroll-offset interpolation for #63-style stories; Hero/`OpenContainer` only where card→detail continuity is designed (#77 pattern).
- **Not evidenced anywhere:** specific durations, easing curves, spring constants, stagger intervals, Hero flights, drag-to-dismiss sheets, list insertion animations. Any skill rule giving numbers for these is synthesis and must be labeled as such.

## Bottom line for the skill

1. **Sell the return trip:** action in detail → visibly reconciled hub (#61/#67/#69) [O pattern].
2. **One expressive carrier per screen:** face, orb, bubbles, avatar, graph, steak [O]; chrome stays fixed [S].
3. **Selection = re-skin:** mood/quest/plan/date changes alter color, copy, score, or imagery immediately [O] (12/20).
4. **Onboarding ends populated:** dashboard/success with real-looking data, never a blank home [O] (6+).
5. **Label the effects** when showcasing a kit (#70/#77) [O] — numbered named transitions are the chunk's most transferable presentation device [S].
6. **Do not over-claim motion physics:** this chunk evidences *what changes* and *what triggers it* far better than *how it eases*. Stagger/spring/exit rules need frame-level evidence from elsewhere [S].

## Detail Files

- `references/flutter-animation-settling-reels-60-69-detail.md` — full per-reel evidence for #60–#69 (2,661→2,175 plays): screens/flow, animation choreography with every not-evidenced field, layout settling, components, and implied Flutter technique. Open with `muse.read` when a specific reel in that range, its component list, or its evidence limits are needed.
- `references/flutter-animation-settling-reels-70-79-detail.md` — full per-reel evidence for #70–#79 (1,810→234 plays), including the labeled-effect catalogs #70/#77, mood/slider/bubble state toys, and icon-pack promos. Open with `muse.read` when a specific reel in that range, a labeled effect, or its evidence limits are needed.
