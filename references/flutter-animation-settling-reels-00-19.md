> Detail file for `flutter-animation-settling-complete-account.md` — chunk 0, reels #0–#19 by plays descending (183,439 → 9,988). This file holds the chunk's cross-reel system; per-reel flow, content, components, file names, and source discrepancies live in the detail files at the end. [O] observed/stated, [S] synthesis/reconstruction, ND not described.

# @zeepalm.labs — chunk 0 (#0–#19): animation & settling patterns

Source: a 20-reel digest (`/tmp/zeepalm/digest/chunk0.md` at extraction; provenance only). Reel dates and the 2026-12-21 plays/likes/comments snapshot are in the detail files.

## Evidence discipline — read this first

- **[O] Observed** = stated in narrative/detail or present in on-screen text/caption. **[S] Synthesis** = the choreography, spacing, or Flutter technique that *would* produce the described flow. **No [S] duration, easing, stagger, offset, radius, or padding was observed**; the digest almost never describes timing.
- The digest's detail field duplicates its narrative verbatim; there is no frame-by-frame description. Only **#11** enumerates animations by name (labels 01–09 plus a title card; the narrative says ten). Others name single animated elements (confetti #5, blobs #7, growing chain #8, voice #9/#19, candle #13, spiral #14; full list under Animation grammar). For the rest, entry order, stagger, settle, and exit are **not in evidence** — the detail files mark them "not described [O-absent]" with an [S] recipe beside them. Never cite a recipe as what the reel does.
- Presentation [O]: 18/20 sustained split-screen — iPhone simulator left, Dart/Flutter code right, code pane scrolling to the matching file. Exceptions: #11 (dark bokeh stage, code only in first frames, labelled showcase) and #16 (branded framework intro, then split-screen). 20/20 are code-adjacent showcases; 19/20 carry a "Comment CODE" CTA in caption or on-screen (except #2, caption empty).

## Reel index

| # | Reel | Plays | Signature observed motion / payoff |
|---|---|---|---|
| 0 | Uber Eats redesign | 183,439 | Cart total increments; tracking payoff |
| 1 | Airbnb travel clone | 166,540 | Carousel; Reserve animates on press; search panel |
| 2 | FoodBear delivery | 75,403 | Cart count/total steps; tracking payoff |
| 3 | Spotify Premium paywall | 61,050 | "Choose your plan" sheet; Welcome to Premium |
| 4 | Lyft rideshare | 53,545 | Cursor highlights each ride option in turn |
| 5 | Booking.com clone | 52,448 | Green confirmation with confetti; "Reserved" |
| 6 | Stayora rentals | 47,557 | Book Now animates to "Reserved" |
| 7 | NEXORA AI agents | 45,513 | Animated blobs on loading; agent profiles cycle |
| 8 | Rewards/vault onboarding | 42,847 | Streak chain link grows 0→6 |
| 9 | Puddle AI assistant | 41,668 | Booking card confirmed; "My day" sheet; voice mode |
| 10 | Uber rideshare (Dubai) | 38,453 | Ride selection → live driver tracking |
| 11 | Airbnb UI-kit showcase | 35,375 | 9 labelled beats (below) — chunk's only inventory |
| 12 | Uber Eats v2 | 33,780 | Favourite toasts; tracking payoff |
| 13 | EMBER candle focus timer | 28,491 | Candle burns while timer runs, out at completion |
| 14 | Travel-memory photo spiral | 24,933 | B/W spiral by year → colour drag-to-spin carousel |
| 15 | Telegram glass redesign | 24,043 | "Glass" is a caption claim; no motion described |
| 16 | Airbnb + framework promo | 23,529 | Reserve animates; same app as #1/#11 |
| 17 | "Welcome to the West" invest cards | 20,829 | Swipeable cards; Invest → "Invested" ✓ |
| 18 | Medication reminder + Pillora AI | 17,500 | Dose marked taken; "Pillora AI is typing…" |
| 19 | AI agent chat (orange gradient) | 9,988 | Voice input animation with live transcript |

## Format, domains, repeats

- **Known-brand clones 10/20** (#0 #1 #3 #4 #5 #10 #11 #12 #15 #16); **original/unnamed concepts 10/20** (#2 #6 #7 #8 #9 #13 #14 #17 #18 #19), with #2 FoodBear an original brand built on the clone-like food-delivery template.
- **Same app reposted:** Airbnb ×3 (#1 #11 #16), Uber Eats ×2 (#0 #12) — 5/20 reels are repeats of another reel in the chunk.
- **File names shown 8/20** (#1 #2 #3 #4 #5 #13 #14 #19): screen files plus extracted feature widgets.
- **Domains:** travel/stays 7 (#1 #5 #6 #11 #14 #16 #17) · food delivery 3 (#0 #2 #12) · AI assistant/agent 3 core (#7 #9 #19) plus an AI feature in #18 · rideshare 2 (#4 #10) · paywall 1 (#3) · gamified onboarding 1 (#8) · focus timer 1 (#13) · messaging 1 (#15) · health 1 (#18).

## Flow grammar [O sequences]

1. **Home/list → detail → commit action → payoff state** in 15/20: tracking (#0 #2 #10 #12), Reserved/booked (#5 #6 #11), Invested ✓ (#17), Welcome to Premium (#3), reservation confirmed (#9), session complete (#13), dose marked taken (#18), agent deployed (#19), chat starting (#7), missions live (#8). The reel lands on a *state change*; it rarely ends browsing. The other five end on browse/CTA: #4 (ride list), #14 (Relive CTA), #15 (return to chat), #1/#16 (Reserve press animation, then search/tabs — no booked state shown).
2. **Onboarding/welcome first** in 8/20 (#4 #6 #7 #8 #14 #15 #17 #18). Both pagers repeat one template per page: #6 (4 pages) full-bleed photo → headline/sub lower third → CTA, Skip top; #8 (6 pages) eyebrow → headline → sub → interactive visual → Continue, Skip + Continue throughout.
3. **Search on home** in 10/20 (#0 #1 #2 #4 #5 #6 #10 #11 #12 #16): pill/field on home, with a suggested-destinations/places panel or page in the flow, often price-anchored.
4. **Return coda** explicit in #0 #6 #15 #17 — back to shop/home, home, or chat (#15), making the reel loopable [S].

## Component & layout grammar [O content; S spacing]

- **Category chip/tab row** under search/header: 9/20 (#0 #1 #2 #5 #6 #11 #12 #15 #16).
- **Price-anchored cards:** listing/destination/ride/plan cards carry price in the card itself, usually with rating or ETA (#1 #4 #5 #6 #10 #11 #16 #17; plans #3). Card anatomy repeats — image top → title → meta line (rating · time · fee) → price/badge — one template reskinned across restaurant, stay, destination, and ride cards [S].
- **Bottom action bar** on detail/shop (sticky where described), 10/20: cart total (#0 #2 #12), price + Reserve (#1 #5 #6 #11 #16), Invest (#17), Confirm ride (#10).
- **Bottom tab bar** named/shown 7/20 (#0 #1 #2 #6 #11 #15 #16); animated in #11.
- **Map + tracking panel + driver/courier card** 4/20 (#0 #2 #10 #12), map also on ride home #4. Status stepper in #0 #2 #12, always 3–4 steps with the current step highlighted [O labels].
- **Headline-first home** 8/20 (#0 #2 #5 #6 #10 #12 #17 #19): oversized 2–3-line emotional headline before commerce — "Tonight, I'll eat something amazing", "Good food / Delivered fast.", "Find your perfect stay", "Pick your future."
- **Section header + "See all"** (#0 #1 #2 #5 #6 #11 [O text]).
- [S] settling defaults consistent with the above: 16–20px page padding, 12–20px card radius, 8–16px intra-card gaps. Reconstruction defaults, **not measurements**.

## Animation grammar — what is actually evidenced

- **Labelled motion is rare.** #11's beats are the only inventory [O labels]: 01 self-drawing logo, 02 liquid underline, 03 3D cover flow, 04 heart burst, 05 Hero transition, 06 Reserve → booked, 07 glass search, 08 animated tab bar, 09 parallax nearby. Entry order is the numbered sequence [O]; durations/easing/overshoot are not given. Per-beat [S] recipes are in the #10–#19 detail file. Do not back-port #11's labels as observations of #1 or #16, the same app unlabelled.
- **Single named motions elsewhere [O]:** confetti confirmation (#5), Reserve animates (#1 #16), Book → Reserved (#6), animated blobs (#7), growing chain (#8), voice animation (#9 #19), candle burn/extinguish (#13), photo spiral + drag-to-spin (#14), swipeable cards (#17), typing indicator (#18), toasts/notification (#7 #12).
- **Button payoff, 7/20:** Book Now animates to "Reserved" (#6), Reserve → booked is a labelled morph (#11), Invest → Invested ✓ (#17), and #5 lands on a "Reserved" confirmation; plus label/state flips Book → confirmed (#9), dose → taken (#18), Start → Pause → Complete (#13). The reel ends or pivots on the CTA or its confirmation changing state in place.
- **Incrementing totals** carry the "alive" feeling where element motion is undescribed [O]: cart count/total steps (#0 #2 #12), streak 0→6 (#8), years/places counters (#14), countdown (#13).
- **Sheet/modal/overlay 7/20 [O]:** plan sheet #3, My-day sheet #9, search panel/overlay #1 #11 #16, model selector #19, attachment menu #15.
- **Hero/shared-element:** only #11 labels it [O]. It is implied [S] in every card → detail push (#0 #1 #2 #5 #6 #12 #16 #17) but not observed there.
- **Entry stagger / overshoot / spring / exit: 0/20 described.** Any such numbers in a skill built from this chunk are [S] house style and must be labelled as such. Defensible [S] defaults: entry fade + rise 12–24dp, 280–420ms easeOutCubic, stagger 40–70ms, press scale 0.97, success pop overshoot ~1.05–1.15, sheet slide-up 320–450ms. None were observed.
- **Celebration particles 2/20** — confetti #5, heart-burst #11 — both at the commit/favourite moment, never ambient.

## Flutter technique implied (aggregate)

- [O] File architecture: screen files (`home/shop/track`, `welcome/home/search/ride/shell`) plus extracted feature widgets (`hero_carousel`, `plans_sheet`, `candle`, `scene_painter`, `glyphs`) and view/controller files (`voice_view`, `director`).
- [S] Core toolkit implied by the flows: `PageView` (onboarding #6 #8, carousel #1 #11, cards #17), `Hero` (#11 [O]; elsewhere [S]), `showModalBottomSheet` (#3 #9), `AnimatedContainer`/`AnimatedSwitcher` (CTA morphs, selection states), `CustomPainter` (logo draw, liquid underline, blobs, chain, candle, spiral, confetti, waveform), `BackdropFilter` (glass #11 [O label], #15 [S]), `Transform` + `PageController` (cover-flow/parallax #11 [O labels]), `ListWheelScrollView` (vault dial #8 [S]), `AnimationController` repeat loops (blobs, flame, voice pulse [S]).

## Performance notes (numbers [O]; interpretation [S])

- #0 Uber Eats has the most plays (183k) but only 403 likes — reach without endorsement [S]. #1 Airbnb (166k plays, 3,152 likes, 1,289 comments) has the chunk's strongest engagement and most comments; "Comment CODE" bait works best on the travel clone [S].
- Same Airbnb app decays with reframing: #1 clone demo 166k → #11 labelled-animation showcase 35k → #16 framework promo 23.5k (27 likes). Reposting the same app decays; promo framing decays most [S].
- Food template ×3 all rank in the top 13 (#0 #2 #12); ride template ×2 sits mid-pack (#4 #10); the single-screen concept (#13 candle, 28k) ranks lower and AI chat (#19, 10k) lowest — clone-of-known-brand plus a full commerce flow outdraws concept UI in this chunk [S].

## What this chunk cannot support (do not claim)

Exact durations, easings, spring parameters, stagger intervals, pixel spacing, font sizes, or that Hero/stagger exists in any reel except #11's labelled beats. The digest proves *flow, content, component inventory, and named motion types*; choreography timing must be authored as [S] house style and labelled accordingly.

## Detail Files

Per-reel evidence for all 20 reels — domain, full screen/flow with on-screen names and prices, animation choreography ([O] vs [O-absent] vs [S] recipe), layout settling, components, Flutter technique and file names, plays/likes/comments/date, and source discrepancies (e.g. cart totals that differ between narrative and on-screen). Open with `muse.read` when a specific reel is needed, not by default:

- `~/workspace/custom-skills/ui-ux-design-coding/references/flutter-animation-settling-reels-00-09-detail.md` — reels #0–#9 (183,439→41,668 plays): Uber Eats, Airbnb, FoodBear, Spotify paywall, Lyft, Booking.com confetti, Stayora, NEXORA blobs, rewards/vault chain, Puddle.
- `~/workspace/custom-skills/ui-ux-design-coding/references/flutter-animation-settling-reels-10-19-detail.md` — reels #10–#19 (38,453→9,988 plays): Uber Dubai, Airbnb kit's labelled beats (#11), Uber Eats v2, EMBER candle, photo spiral, Telegram glass, framework promo, invest cards, Pillora AI, voice-agent chat.
