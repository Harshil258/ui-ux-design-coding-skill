> Detail file for `flutter-animation-settling-reels-60-79.md` — full per-reel evidence, reels #70–#79 by plays descending (1,810→234 plays). [O] observed/stated, [S] synthesis/reconstruction, ND not described; no duration/easing/spring is observed unless marked [O]. Open when a specific reel's screens, components, layout settling, or not-evidenced fields are needed; the main file holds the chunk system, cross-reel counts, and bottom line.

# @zeepalm.labs — Reels #70–#79 (per-reel evidence)

## #70 — Compass Care onboarding UI kit, labeled effects (1,810)
- **App/domain:** Care onboarding kit showcase; same product as #68/#75 but produced as an animation catalogue [O].
- **Screens/flow:** Welcome → medication scan → name entry → family sharing → mental-load question → who-you-care-for → falling appointment cards → parent photo → subscription ($3.19/wk monthly, $1.67/wk yearly in narrative) → “You're officially set up” confetti finish → Zee Palm Labs CTA [O].
- **Animation choreography [O labels]:** “Medication scan” 01/10, “Living compass” 02/10, “3D page swing” 03/10, “Cloud wipe” 05/10 (04 not captured in on-screen excerpt), plus narrative-listed “Pendulum cards,” “Falling cards,” “Photo iris,” “Counter prices,” “Confetti finish” [O].
  - Trigger: step advancement through onboarding [O].
  - Entry order/stagger: effects are sequenced by step number [O]; within-screen stagger not described.
  - From→to: page-to-page via 3D swing and cloud wipe [O as named transitions]; exact axes/paths not described.
  - Settle/overshoot/spring: pendulum/falling imply gravity-like card motion [O label]; overshoot/spring parameters not evidenced.
  - Exit: wipe/swing imply outgoing page treatment [O label]; details not evidenced.
  - Hero/shared: photo iris suggests a circular reveal of the parent photo [O label; S interpretation]; Hero not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: pendulum + falling appointment cards are the chunk's clearest card-motion evidence [O].
- **Layout settling:** Each step settles into the same onboarding scaffold after a distinct transition [S from repeated template + labels]. Counter prices settle on plan amounts [O label]; counting direction/range not described.
- **Components:** Scan frame, compass motif, family rows, question options, appointment cards, photo picker, plan cards, confetti finale [O].
- **Flutter technique implied [S]:** Custom `PageRouteBuilder`/`AnimatedSwitcher` transitions: perspective `Transform` for page swing, `ClipPath` cloud/iris reveals, rotation about a top pivot for pendulum cards, staggered falling cards with per-card delay, price `TweenAnimationBuilder`, confetti particle painter/package. All implementation choices [S]; no duration/easing observed.

## #71 — Nouriva nutrition onboarding loop (1,706)
- **App/domain:** Food/nutrition onboarding, 3 screens looping [O].
- **Screens/flow:** “Good Food, Good You,” floating vegetables around salad bowl → “Healthy choices, made simple,” High Protein/Low Sugar/Rich in Fiber icons swirling above phone mockup → “Nourish Every Day” dashboard (1,800 kcal, 2.5L water, Weekly Goal Achieved) → arrow advances/loops [O].
- **Animation choreography:**
  - Trigger: green arrow click [O]; ambient motion is continuous [O: floating/swirling].
  - Entry/stagger: not evidenced.
  - From→to: hero food scene → benefit icons → dashboard proof [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit/page transition: not described.
  - Hero/shared: bowl/phone/dashboard are successive focal objects [O]; shared element not evidenced.
  - Sheet/modal: none.
  - List/card motion: benefit chips and dashboard cards [O]; entrance motion not evidenced.
- **Layout settling:** Centered illustration, headline, body, next arrow/Skip chrome repeated across pages [O].
- **Components:** Floating food imagery, benefit icon chips, phone mockup, calorie/water/goal cards, page arrow [O].
- **Flutter technique implied [S]:** `PageView` onboarding; ambient float via repeating `AnimationController` + sine offset per item with phase offsets [S]; dashboard cards as static proof panel. Phase/stagger values are synthesis only.

## #72 — Icon Packs promo, style catalogue (1,498)
- **App/domain:** Design-asset marketing, not an app flow [O].
- **Screens/flow:** Animated app icons, “Every style. One standard.” → style systems (Liquid Glass, Sculpted 3D, Machined Metal, Cyber Neon, 16-bit Pixel, Isometric 3D, Neo-Brutalist, Swiss Minimalist) → use-case packs (AI Copilot, Fintech, Crypto, iOS/Android, CarPlay, Travel, Gaming, Wellness) → stats 61 packs/2,928 icons/SVG → icon grid → brand/URL [O].
- **Animation choreography:**
  - Trigger: timed promo sequence [O as fast-paced cycling]; user trigger none.
  - Entry/stagger: styles cycle [O]; per-icon stagger not described.
  - From→to: one visual system → next; catalogue → grid → brand lockup [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: cut/transition style not described.
  - Hero/shared/sheet: none evidenced.
  - List/card motion: icon grids [O]; motion not evidenced beyond “animated app icons” [O].
- **Layout settling:** Big style name + representative icons, then dense grid proof, then centered brand/CTA [O].
- **Components:** Icon tiles, style labels, pack categories, stat blocks, CTA [O].
- **Flutter relevance [S]:** Asset-catalogue pattern only: `GridView` of `SvgPicture`s, theme/style token swap, `AnimatedSwitcher` keyed by style. Do not treat promo editing as app motion evidence.

## #73 — Spotify Premium paywall (1,313 plays)
- **App/domain:** Music subscription paywall clone; multi-framework promo intro [O].
- **Screens/flow:** Framework intro → dark paywall “Go Premium. Enjoy more,” benefit list → tap Go Premium → bottom sheet Choose your plan (Individual $11.99/Duo $16.99/Family $19.99/Student $5.99) → select/confirm → full-screen bright-green Welcome to Premium, animated musical notes, Start listening [O].
- **Animation choreography:**
  - Trigger: Go Premium tap, plan selection, confirm [O].
  - Entry/stagger: benefit rows present [O]; stagger not evidenced.
  - From→to: dark benefit page → plan sheet → green success page [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit: sheet dismissal route not described; success replaces flow [O].
  - Hero/shared: none evidenced.
  - Sheet/modal: plan bottom sheet explicitly [O]; drag/dismiss behavior not described.
  - List/card motion: plan option rows [O]; selection motion not described. Musical notes animated on success [O]; path not described.
- **Layout settling:** Paywall settles headline → benefits → dual CTA (Go Premium/View Plans); sheet settles title → 4 plans → Continue with price; success simplifies to message + one CTA [O].
- **Components:** Headphones imagery, benefit rows, plan radio cards, price CTA, success notes [O].
- **Flutter technique implied [S]:** `showModalBottomSheet` with selectable plan state; CTA label price binding; route replacement to success; notes as particle/custom-painter overlay [S].

## #74 — ADHD mood check-in (1,114)
- **App/domain:** Mood tracking, yellow/orange interface [O].
- **Screens/flow:** “How are you feeling right now?” → cycle OKAY → ENERGIZED → OVERWHELMED → FOCUSED → DRAINED, face graphic + color change each time → Add note → type “Three deadlines, skipped lunch” → save/submit → “Logged - drained.” confirmation at bottom [O].
- **Animation choreography:**
  - Trigger: mood taps, Add note, save [O].
  - Entry/stagger: not evidenced.
  - From→to: mood state A→B with face + color + descriptor swap [O]; interpolation vs cut not described.
  - Settle/overshoot/spring: not evidenced.
  - Exit: confirmation appears at bottom [O]; form exit not described.
  - Hero/shared: face is the persistent focal element across states [O]; shared-element transition N/A/not evidenced.
  - Sheet/modal: note entry presented [O]; sheet vs page not specified. Bottom confirmation resembles toast/snackbar [S].
  - List/card motion: mood options [O]; motion not evidenced.
- **Layout settling:** Single-question layout holds still while face/color/copy carry state [O]. [S] This is layout settling by restraint: chrome fixed, expressive element morphs.
- **Components:** Large face graphic, mood label/descriptor, mood selector, note field, save CTA, confirmation bar [O].
- **Flutter technique implied [S]:** `AnimatedSwitcher`/`AnimatedContainer` for color + face swap; face as layered `CustomPainter` paths if morphing [S]; `SnackBar` for logged confirmation [S].

## #75 — Care setup onboarding finale (1,091)
- **App/domain:** Compass/Care setup questionnaire → plan → completion [O].
- **Screens/flow:** Three questions (mental load, finding things, emergency readiness) with Continue/Back → name Alex Rivers → add parents → add Patricia Rivers, Mother, photo/avatar → reminder channels (Push/SMS/Email) → plan choice ($3.24 monthly / $1.91 yearly in narrative; on-screen excerpt truncates) with 30-day trial → “You're officially set up for better care,” benefit list, dashboard CTA [O].
- **Animation choreography:**
  - Trigger: answer selection, Continue/Back, save, plan select [O].
  - Entry/stagger: not evidenced in this reel.
  - From→to: question → question → identity → family → reminders → paywall → success [O].
  - Settle/overshoot/spring: not evidenced. Do not import #70's confetti/counter labels here.
  - Exit: Back affordance evidenced [O]; reverse transition not described.
  - Hero/shared: none evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: answer/plan option cards [O]; motion not evidenced.
- **Layout settling:** Consistent question template: Back, headline, options/fields, Continue [O]. Finale settles into checklist + single CTA [O].
- **Components:** Option cards, text fields, relationship selector, photo placeholder, reminder toggles/rows, plan cards, success checklist [O].
- **Flutter technique implied [S]:** Wizard state machine; selected-option `AnimatedContainer`; validation-gated CTA; success route replacement [S].

## #76 — LULL mood states + slider (1,072)
- **App/domain:** Wellness/mood dashboard with cute animated characters [O].
- **Screens/flow:** Four states cycle: Energy 88, Endurance 46, Balance 76, Sleep Ready 74, each with character + advice copy → cursor drags slider (values later shown 52 Endurance, 87/88 Energy) and taps Today/Home/Insights tabs [O].
- **Animation choreography:**
  - Trigger: slider drag and tab taps [O]; state changes follow slider position [O as sequence].
  - Entry/stagger: not evidenced.
  - From→to: numeric score + label + character + copy change together as slider moves [O].
  - Settle/overshoot/spring: not evidenced; direct manipulation implies value follows finger [O drag], release behavior not described.
  - Exit: none evidenced.
  - Hero/shared: character persists as state carrier [O]; shared element not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: focus-task/metric cards [O]; motion not evidenced.
- **Layout settling:** Score/label/copy/character occupy fixed slots while values swap; bottom tabs Today/Home/Insights [O].
- **Components:** Big score numeral, state label, character illustration, advice copy, slider, task/metric cards, bottom nav [O].
- **Flutter technique implied [S]:** `Slider`/`GestureDetector` bound to state; threshold mapping score→mood; `AnimatedSwitcher` for character/copy; numeral tween only if not directly scrubbed [S]. Key lesson [S]: continuous input → discrete emotional states with hysteresis would avoid flicker at boundaries (not observed).

## #77 — Aira AI Agent Kit, labeled effects (1,036)
- **App/domain:** AI agent chat/voice UI kit, dark/orange gradient [O].
- **Screens/flow:** “What are we building today?” prompt cards → voice listening with shader orb → live transcript of deploy command → orb bloom → model picker (Opus 4.8/Sonnet 4.8/Haiku 4.5) → card-to-chat → smart alerts → voice-to-chat → streaming reply → auto follow-up chip → prompt cards → title/CTA [O].
- **Animation choreography [O labels]:** Shader orb 01/10, Live transcript 02/10, Orb bloom 03/10, Model picker 04/10, Card to chat 05/10, Smart alerts 06/10, Voice to chat 07/10, Streaming reply 08/10, Auto follow-up 09/10, Prompt cards 10/10 [O].
  - Trigger: prompt-card tap, voice input, model selection, alert arrival, reply streaming [O as sequence].
  - Entry order/stagger: catalogue order numbered [O]; within-screen stagger not described. Alerts listed as a stack of 3 [O]; arrival stagger not evidenced.
  - From→to: prompt card → chat thread (“Card to chat”) [O label]; voice orb/transcript → chat message (“Voice to chat”) [O label]; partial → full streamed reply [O].
  - Settle/overshoot/spring: “bloom” implies orb expansion/glow [O label; S interpretation]; spring/overshoot not evidenced.
  - Exit: Close chat affordance [O]; exit motion not described.
  - Hero/shared: Card-to-chat is the chunk's strongest shared-element-like transition [O label; S classification as Hero]. Exact geometry continuity not described.
  - Sheet/modal: model picker presented [O]; sheet/menu/popover form not specified.
  - List/card motion: prompt cards and alert cards [O]; motion beyond labels not described.
- **Layout settling:** Home settles prompt headline + suggestion cards + composer; chat settles transcript/reply + follow-up chip + composer [O]. [S] Composer persistence anchors mode changes.
- **Components:** Shader orb, prompt cards, composer, transcript bubble, model rows, alert cards, streaming text, follow-up chip [O].
- **Flutter technique implied [S]:** Fragment shader (`FragmentProgram`) or `CustomPainter` orb; speech transcript state updates; Hero/`OpenContainer`-style card→chat; token-by-token text reveal; alert insertion via `AnimatedList` [S]. “Pure Flutter, every pixel animated” is the reel's claim [O], not independently verified.

## #78 — Vita health onboarding, bubbles (921)
- **App/domain:** AI health companion onboarding [O]; code files `wabi.dart`, `bubbles.dart` [O].
- **Screens/flow:** “A new era of health is here,” swipe up to enter → liquid-like bubble animation at bottom → “Meet Vita. Your health, understood,” sleep/heart/meds/habits, Continue with Apple/Google → drag central bubble → dozens of colorful translucent bubbles float upward, can be popped/moved [O].
- **Animation choreography:**
  - Trigger: swipe up, central-bubble drag, bubble pop/move interactions [O].
  - Entry/stagger: bubbles release as a group and float up [O]; per-bubble stagger not quantified.
  - From→to: splash text → liquid bubble rise → auth/value screen; central bubble → dispersed floating bubbles [O].
  - Settle/overshoot/spring: liquid-like quality stated [O]; spring parameters/overshoot not evidenced.
  - Exit: splash exits via upward gesture [O]; exact exit transform not described.
  - Hero/shared: central bubble dispersing into many bubbles is a continuity motif [O]; Hero not evidenced.
  - Sheet/modal: none evidenced.
  - List/card motion: none; particle/bubble field instead [O].
- **Layout settling:** Minimal text + auth CTAs settle over/under the bubble field [O]. [S] Play layer must not block auth taps — hit-testing separation is the implementation risk.
- **Components:** Headline, swipe hint, bubble canvas, value copy, Apple/Google buttons, login link [O].
- **Flutter technique implied [S]:** `CustomPainter` particle system with per-bubble position/velocity/radius/opacity, `Ticker` update, gesture hit-testing for drag/pop; swipe-up via `GestureDetector` velocity/offset threshold [S]. Physics model is synthesis.

## #79 — Icon Packs, one icon six styles (234)
- **App/domain:** Icon asset promo [O].
- **Screens/flow:** One heart icon → six styles (caption: Swiss hairline, 3D clay, neo-brutalist, liquid glass, cyberpunk neon, champagne gold) → folder-path swap `assets/icons/neon/` → gold/swiss/glass/clay/brutalist → 16-icon grid per style → “48 icons in every style, 6 styles, 24×24, SVG + Flutter” → brand/URL [O].
- **Animation choreography:**
  - Trigger: timed promo sequence / path change as narrative device [O].
  - Entry/stagger: grids shown per style [O]; stagger not described.
  - From→to: same icon set re-skinned style→style [O].
  - Settle/overshoot/spring: not evidenced.
  - Exit/transition: not described.
  - Hero/shared: same glyph identity across styles is conceptual continuity [O]; shared-element motion not evidenced.
  - Sheet/modal/list: icon grid only [O].
- **Layout settling:** Fixed grid positions while style tokens change [O grid repeated; S that positions are identical]. This is the promo's argument: layout constant, skin variable.
- **Components:** Heart hero icon, path label, 16-icon grids, spec block, CTA [O].
- **Flutter relevance [S]:** Theme/asset-folder swap, `SvgPicture.asset` with style-prefixed paths, keyed `AnimatedSwitcher` per tile if animated. Lowest plays in chunk (234) [O] — asset-catalogue content underperforms app-flow demos here, though one reel is not a causal test [S].
