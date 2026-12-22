> Detail file for `flutter-animation-settling-complete-account.md` — chunk 1, reels #20–#39 by plays descending (9,569 → 4,330). This file holds the chunk's cross-reel system and counts; per-reel flow, content, components, file names, and labelled effects live in the detail files at the end. [O] observed/stated, [S] synthesis/reconstruction, [O-absent] not described.

# @zeepalm.labs — chunk 1 (#20–#39): animation & settling patterns

Source: a 20-reel digest (`/tmp/zeepalm/digest/chunk1.md` at extraction; provenance only), built **only** from its CAPTION / NARRATIVE / DETAIL / ON-SCREEN text — not from frame-by-frame video inspection.

## Evidence discipline — read this first

- **[O]** = observed / explicitly stated in the digest (including on-screen animation labels such as "Spring-in copy 01/10"). **[S]** = synthesis / inference (e.g. the Flutter widget that *would* produce the described effect). **[O-absent]** = the digest gives no evidence for that element; absence in the digest is **not** proof of absence in the reel.
- **No duration, curve, or spring parameter is observed anywhere in this chunk.** The digest names *qualities* ("spring", "elastic", "rubber-band", "bounce", "morph", "peek & settle") in the UI-kit reels, but never gives ms values, `Curves.*`, damping, or stiffness. Any such value a downstream skill adopts is a design choice, not a recovered fact.
- **Labelled choreography exists in only 4/20 reels** (#28, #29, #36, #39, the UI-kit reels enumerating ten named animations "01 / 10" … "10 / 10"); in the other 16, choreography is inferred from flow alone (presentation format and counts under Cross-reel patterns).
- **Data-quality flags:** #34's caption says "Duolingo Redesign" but the described app is "Google Maps – Explore the World" [O] — treat the caption as erroneous and analyse the Maps content. #36 and #37 both show plays=4,402 [O] — possible coincidence or scrape duplication; contents differ, so both are analysed. Several file names in ON-SCREEN are OCR-grade (`src_header.dart` vs narrative `arc_header.dart` in #23; "Boja Trip" vs "Baja Trip" in #25; "Cheesy Comander" in #29), so file-name-based technique inference is [S], weighted lower.

## Reel index

| # | Reel | Plays | Signature observed motion / payoff |
|---|---|---|---|
| 20 | Netflix clone | 9,569 | Hero + trending carousel → detail → profile; transition style undescribed |
| 21 | "Suna" splash + sign-up | 7,074 | Morph/moon splash, "Replay splash" loops the hero animation |
| 22 | AI-identity orbital splash | 6,776 | Centre logo expands, six icons orbit continuously (CustomPainter + blur [O]) |
| 23 | Fitness "Today" dashboard | 6,097 | Swipeable workout carousel over card-stack dashboard |
| 24 | "Repday" gym-tee shop | 5,979 | Colour/size selectors; CTA flips to "Added to bag" in place |
| 25 | Travel/social map | 5,963 | Photo pins over map; tab switch to post-card feed |
| 26 | "REPLINE" workout logger | 5,791 | Countdown interstitial 3→2→1→Go; set rows fill as logged |
| 27 | Weather, dotted skyline | 5,207 | Whole-scene morph: temperature + label + gradient + skyline change together |
| 28 | Step Tracker UI Kit "innur" ★ | 5,089 | 10 labelled: self-drawing mark, swept rings, staged entrance, count-up, rubber-band pull, numbers bounce… |
| 29 | Nutrition "Nouriva UI Kit" ★ | 4,943 | 10 labelled: spring-in copy, elastic paging, morphing dots, spring press, peek & settle… |
| 30 | "Streak RPG" fitness gamification | 4,942 | XP/level/streak/coins HUD; "+50 XP" on set completion |
| 31 | Screen-time paywall | 4,856 | No interaction described; promise → timeline → anchored plans → CTA |
| 32 | ClickUp redesign | 4,736 | List/Board/Calendar/Gantt toggle; progress 60%→100% as subtasks check |
| 33 | "Focus" pendulum timer | 4,632 | Drag the bob to set time; continuous pendulum physics |
| 34 | Google Maps redesign (caption mismatch) | 4,577 | "Saved to your places" toast; Continue/Pause flip; gallery paging |
| 35 | "Pillora" medication app | 4,474 | Next-dose card; Taken → timestamp + notification; AI thinking → summary |
| 36 | "GlowLens" skincare UI Kit ★ | 4,402 | Labelled 01–07: face mesh, laser scan, circular reveal, score ring… (08–10 cut off) |
| 37 | "Momo" food diary | 4,402 | Animated peach mascot; one-decision-per-screen logging funnel |
| 38 | Slack redesign "Zeepalm Labs" | 4,400 | Send message → reply appends; reactions added (animation undescribed) |
| 39 | "Keyward UI Kit" habit/vault ★ | 4,330 | Labelled: 3D gold key, gold-dust morph, coin drop, forge a streak, dial bloom… (03/07/09 missing) |

★ = labelled-animation kit reel; full labelled inventories are in the detail files.

## Cross-reel patterns (counts over 20 reels)

### Presentation & format

- **20/20 [O]** are a Mac screen recording: iPhone 17 Pro / 17 Pro Max simulator on the left, Flutter/Dart code in an editor on the right, scrolled in sync with the interaction. Caption formula is near-constant: "Comment CODE for Code" + superlative ("INSANE / UNREAL / TOO SMOOTH / SO CLEAN / PREMIUM / PURE MAGIC") + hashtags.
- The 4 labelled kit reels (#28, #29, #36, #39) additionally cut to floating phone mockups / title cards ("Pure Flutter · every pixel animated") and are the only reels where settle quality is named (spring/elastic/rubber-band/bounce/peek-&-settle).

### Domain mix

- Fitness/health/wellness/nutrition/medication/skincare/habit: **11/20** (#21, #23, #26, #28, #29, #30, #33 focus, #35, #36, #37, #39) [O/S categorisation].
- Media/commerce/travel/maps: **4/20** (#20, #24, #25, #34). Productivity/messaging/AI-identity/paywall/weather: **5/20** (#22, #27, #31, #32, #38).
- Redesigns of known products: **4/20** named (Netflix #20, ClickUp #32, Slack #38, Maps-in-fact #34; Pillora #35 also "Redesign") → **5/20** counting #35 [O].

### Flow structure

- Splash or onboarding as the opening beat: **9/20** (#21, #22, #26, #28 splash handover, #29, #30, #31 paywall-as-onboarding, #35, #39) [O].
- Personalised greeting header ("Good Morning Zeepalm/maya/Robert Fox", "Hello Wilson", "Good evening Maya", "Hey Legend"): **6/20** (#20, #23, #30, #35, #36, #37) [O].
- Bottom tab bar / tab shell: **8/20** (#20, #23, #25, #30, #34, #35, #36, #38) [O]; segmented view switchers additionally in #32 (List/Board/Calendar/Gantt) and filters in #28/#36.
- List/card → detail drill-in: **8/20** (#20, #24, #26, #32, #34, #36, #38, + #35 plan) [O].
- Single-screen instrument/scene demos (no navigation): **3/20** (#22, #27, #33) — each bets everything on one animated object (orbit cluster, weather scene, pendulum) [O/S].
- Confirmation micro-state in place of navigation (Added to bag / Saved to your places / Dose taken / +50 XP / comment posted / message+reply / set logged): **7/20** (#24, #26, #30, #32, #34, #35, #38) [O]. The demo always *closes the loop* visibly.
- Search field or filter chips near the top: **8/20** (#25, #27, #28, #29 tags, #32 priority, #34, #35, #36) [O].

### Animation choreography

- Explicitly named spring/elastic/rubber-band/bounce/peek-&-settle: **2/20 reels** (#28: rubber-band pull, numbers bounce; #29: spring-in copy, elastic paging, spring press, peek & settle) [O]. Overshoot-settle is therefore a *marketed* quality of the kit reels, not an observed universal — do not back-port it as fact to the other 18.
- Staged/staggered entrance named: **1/20** (#28 staged entrance), with centre-out reveal also described in #22 (logo → orbiting icons) and spring-in copy in #29 [O]. Stagger is plausibly widespread [S] but only evidenced thrice.
- Count-up / live-changing numerals: **6/20** (#27 temperature cycle, #28 count-up + numbers bounce, #30 timer/reps, #32 progress 60→100%, #33 countdown, #36 live %/score ring) [O]. Numbers are treated as animated objects, not static text.
- Progress ring/bar/chain as hero or supporting element: **8/20** (#23 macro bars, #28 week rings, #30 XP bar, #32 progress, #35 adherence, #36 score ring, #37 kcal totals, #39 chain) [O].
- CustomPainter-class visuals (named files or described painted scenes): **9/20** (#21 morph/moon, #22 cluster, #23 arc header, #27 scene/chart, #28 self-drawing mark/rings, #29 brush underline/backdrops, #33 pendulum/painter, #36 face mesh/laser, #39 dust/chain/dial) [O filenames/labels; painter implementation S]. This is the account's signature technique bet.
- Morph/dissolve transitions named: **3/20** (#21 morph.dart, #29 morphing dots, #39 gold-dust morph) [O]. Reveal/clip transitions named: **2/20** (#36 circular reveal, #39 dial bloom) [O]. Draw-on (stroke/path) entrances named: **2/20** (#28 self-drawing mark, #29 brush underline) [O].
- Carousel / horizontal paging: **4/20** explicit (#20 trending, #23 workouts, #24 shirts, #29 elastic paging), gallery paging in #34 [O]. Snap physics never described.
- Hero/shared-element transition: **0/20 confirmed [O-absent]**; candidates in #20, #24, #34, #36 [S]. #28 "splash handover" is the closest named relative. A skill must present Hero use here as a recommendation, not a recovered pattern.
- Bottom sheet/modal: **0/20 confirmed [O-absent]**; possible in #32 create-task, #34 place detail, #37 capture options [S]. Full-screen pushes and tab switches carry every confirmed transition. This is a notable negative: the chunk's grammar is *push, tab, page, interstitial* — not sheets.
- Exit animations: **0/20 described [O-absent]** beyond "returns to home/board". Entrances and in-place state changes get all the choreography budget; exits are cuts/pops in the digest record.
- Ambient/looping motion: **4/20** (#22 orbit loop, #27 scene, #29 living backdrops/floating ingredients, #33 pendulum swing; mascot in #37 possibly) [O].

### Layout settling

- **Hero-number-or-object first:** dominant numeral/object above the fold in **10/20** (#22 cluster, #23 carousel card, #26 giant 6/kcal, #27 temperature, #28 steps, #30 XP/level, #33 pendulum+time, #35 next dose, #36 score, #37 kcal result) [O/S].
- **Card-stack dashboard** (eyebrow label → big value → meta → bar/chips, repeated): **7/20** (#23, #28, #30, #32, #35, #36, #37 diary) [O/S]. No bordered-everything grids; cards separate by fill/spacing (exact radii/spacing unrecoverable [O-absent]).
- **One-message-one-action onboarding page** (eyebrow → headline → one sentence → visual → Continue/Skip): **5/20** (#21, #22, #29, #35, #39; #31 paywall variant) [O].
- **Sticky bottom action** (Continue / Let's go / Add to bag / Start My Transformation / Log set / Get Started): **9/20** (#21, #22, #24, #26, #29, #30, #31, #35, #39) [O/S]. Primary CTA is full-width and bottom-anchored; secondary is Skip/outline/text.
- **Sentence-case, human microcopy** as hierarchy support ("One to go", "A little over. Worth it.", "No drama", "Tap to skip"): **8/20** prominent (#21, #23, #26, #28, #31, #35, #37, #39) [O].
- Dark presentation/theme explicitly: **7/20** (#20, #26 splash, #27, #28, #29, #36, #39) [O]; light/clean dashboards in #23, #32, #35, #37, #38 [O]. Dark = spectacle/kit; light = productivity/utility [S].
- Exact spacing, radius, type sizes: **0/20 recoverable** from the digest [O-absent]. Any token values in a downstream skill are [S] design decisions.

### Components that recur

- Segmented control / filter chips: **6/20** (#28, #29 tags, #32, #34, #35, #36).
- Avatar/name/handle rows (social proof): **5/20** (#25, #28 leaderboard, #32 comments, #35 greeting, #38 messages).
- Streak/chain/XP gamification: **4/20** (#30, #35 12-day streak, #39 chain/coins, #28 rank).
- AI-assistant surface: **3/20** (#22 AI identity, #35 Pillora AI, #37 photo recognition implied).
- Toast/confirmation + timestamp: **3/20** explicit (#24, #34, #35).

### Flutter technique summary [S unless noted]

1. One `AnimationController` per hero object, painted with `CustomPainter` (orbit, pendulum, skyline, mesh, rings, dust) — the chunk's defining move, evidenced by filenames/labels in 9/20.
2. Staggered interval entrances and spring-settle copy/press in kit reels (#28/#29 labels [O]); parameters are implementer's choice.
3. `PageView`/horizontal lists for carousels and onboarding, with morphing dot indicators (#29 [O label]).
4. Tweened numerals and progress (count-up, rings, bars) synchronised with the hero object.
5. Tab shell + pushed detail routes; in-place button/card state machines for confirmation; no evidenced sheet/Hero grammar.
6. Scene-state morphing: one state change tweens gradient + scene + numeral together (#27; #22 cluster; #36 scan states).
7. Gesture-as-input instruments: drag the bob (#33), turn the dial (#39), flick pages (#29), pull with rubber-band (#28).

### Gaps a downstream skill must not paper over

- No durations, curves, spring constants, stagger intervals, spacing, radii, or type sizes are observed anywhere in this chunk.
- Hero/shared-element and bottom-sheet usage are unconfirmed (0/20); exits are undescribed (0/20).
- #36 labels 08–10 and #39 labels 03/07/09 are missing from the digest — do not invent them.
- 16/20 reels have no labelled choreography at all — their motion quality ("TOO SMOOTH") is a caption claim, not evidence.

## Detail Files

Per-reel evidence for all 20 reels — domain, full screen/flow with on-screen copy and numbers, choreography (trigger, entry, from→to, settle, exit, Hero, sheet, list motion) with [O]/[S]/[O-absent] marks, layout settling, components, Flutter technique, and file names. Open with `muse.read` when a specific reel, labelled effect, or data-quality flag is needed, not by default:

- `~/workspace/custom-skills/ui-ux-design-coding/references/flutter-animation-settling-reels-20-29-detail.md` — reels #20–#29 (9,569→4,943 plays): Netflix, Suna splash, orbital AI splash, fitness Today, Repday shop, travel map, REPLINE logger, weather skyline, innur step-tracker kit's ten labelled animations (#28), Nouriva kit's ten labelled animations (#29).
- `~/workspace/custom-skills/ui-ux-design-coding/references/flutter-animation-settling-reels-30-39-detail.md` — reels #30–#39 (4,942→4,330 plays): Streak RPG, screen-time paywall, ClickUp, pendulum Focus, Maps redesign (caption mismatch), Pillora, GlowLens kit's labelled scan animations (#36), Momo food diary, Slack redesign, Keyward kit's labelled vault animations (#39).
