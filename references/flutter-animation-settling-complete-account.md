# Flutter animation & element-settling system — complete-account study (80 reels)

Evidence base (snapshot 2026-12-21): all 80 reels of one Flutter UI-kit/demo account (@zeepalm.labs; 4,366 followers; 1,242,144 total plays; median 4,284; top reel 183,439), each read via caption + media-understanding narrative/on-screen text. No thumbnail/video URL is exposed by the available media surfaces, so there are no frame strips; anatomy and choreography are reconstructed from narrative + on-screen labels. Presentation is mostly split-screen simulator + Dart code with a "Comment CODE" caption — that format proves a flow was demonstrated, not how it eases.

Honesty marks: **[O]** observed/stated, **[S]** synthesis/reconstruction recipe, **ND** not described in evidence. No duration/easing/spring parameter below is observed unless explicitly marked [O]; the account almost never states ms/curves — named qualities ("spring", "elastic", "peek-&-settle", "rubber-band") appear in only ~4/80 reels, all sellable-kit showcases. Do not back-port overshoot-settle as a universal fact. Exact spacing, radius, and type sizes are ND throughout; any token value here is [S]. Per-reel evidence, chunk counts, and data-quality flags (caption/content mismatches, duplicate captions, missing kit labels, a few non-Flutter React/GSAP and icon-promo reels whose "Flutter technique" is an equivalent [S]) live in the detail files at the end — open one when a specific reel or count is needed, not by default.

## 1. The account's motion grammar (what repeats across 80 reels)

1. **Flow grammar [O, ~64/80]**: splash/onboarding or home/list → detail → commit action → payoff state change. Search is usually beat 2; sticky bottom CTA in roughly half; category chip row in roughly half; bottom-tab shell in roughly half. Onboarding ends populated — a dashboard or success state with real-looking data, never a blank home or empty form.
2. **Payoff = morphing CTA / in-place confirmation, not navigation [O, ~28/80]**: Reserve→Reserved/booked, Invest→Invested ✓, Nudge→Nudge sent, Mark taken→Dose logged, Added to bag, +50 XP. The button/label morphs inside fixed geometry; the user never leaves context to learn it worked.
3. **The return trip [O]**: detail action → visibly reconciled hub. Dose taken → adherence 92%→100% → home 12/12; sell → holdings update; check-in → recovery score 89→72. State change is shown twice: at the action site and back on the hub. This reconciled return, not the detail screen, is the satisfying beat — design for it.
4. **Selection = re-skin, not checkmark [O, frequent]**: mood/quest/plan/slider selection immediately changes face, color, score and copy of the hero object. Selected state propagates to the whole surface.
5. **Alive numbers [O, ~24/80]**: count-up / incrementing totals (cart steps, streak, score 56→73→78, scan 13→100%, countdowns) are the cheapest "smooth" signal. Numbers are animated objects, not static text. Tabular figures, fixed slots, zero layout jitter [S].
6. **Hero object first [O, ~40/80]**: one large animated object owns the screen (ring, orb, morphing face, candle, orbit cluster, pendulum, skyline, face mesh) — CustomPainter/shader-class in roughly a third of reels. One expressive carrier per screen; chrome stays fixed. Dense data screens get no ambient motion; hero/voice/success moments do.
7. **Celebration is rationed [O]**: confetti/heart-burst/sparkles only at commit moments (~6/80), never ambient, never on spend. Success also simplifies: density drops, one CTA remains, plus at most one ambient effect.
8. **Sheets are rare and purposeful [O]**: explicit bottom sheets in a small minority (plan choice, profile, medicine, ride tiers) — secondary commitment or summary, while primary flow stays full-screen. Confirmed transition grammar: push, tab, page, interstitial, in-place state flip. Hero/shared-element explicitly confirmed in only 1 reel (labelled); treat Hero as candidate technique [S], not observed habit. Exit choreography is almost never described — do not claim exit patterns as observed.
9. **Direct manipulation clusters on hero moments [O]**: scroll-scrub, slider, node graph, body avatar tap, bubbles — continuous/gestural input is rare (~6/80); discrete tap-driven state change dominates (~76/80). The gestural reels read as the most alive because input is continuous or spatial.
10. **Enumeration reels are the choreography source [O]**: ~7/80 kit showcases label "01/10…10/10" effects (self-drawing logo, liquid underline, 3D cover-flow, heart-burst, glass search, animated tab bar, parallax; 3D page swing, cloud wipe, pendulum/falling cards, photo iris, counter prices; shader orb, orb bloom, card-to-chat, streaming reply; morphing face, spring picker, scrub scale, swipeable word, fluid colour). These named effects are the account's marketed motion vocabulary. When showcasing a kit, label the effects the same way — numbered named transitions are legible to developers without narration.

## 2. How elements settle (layout settling system)

- **Fixed geometry, swapping content [O/S]**: values/content swap inside fixed frames — ring centre, featured card, task rows, podium, same icon grid reskinned 6 ways with zero reflow. Layout never jumps when state changes; only fill, number, colour, label move. Layout stability is what makes continuous scrubbing and count-ups readable.
- **Hero → stat trio/quad → list [O]**: greeting header, hero number/object, 3–4 stat tiles, then card-stack/list. Progress ring/bar/% is the recurring status atom. The dense dashboard settle is score + streak/status + list.
- **Headline-first home [O]**: an oversized 2–3 line emotional headline before commerce ("Tonight, I'll eat something amazing", "Pick your future."), then search, category chips, cards. Cards carry price + rating/ETA inside the card itself; card anatomy repeats as image top → title → meta line (rating · time · fee) → price/badge across restaurant, stay, destination, and ride cards — one template reskinned.
- **One decision per screen, sticky commit [O]**: content scrolls, CTA pins bottom (52–56 [S]); secondary actions quiet. The CTA stays put while cards/content move — settling is mostly CTA anchoring. Onboarding pages repeat one template (eyebrow → headline → one sentence → visual centrepiece → Continue/Skip) so content, not chrome, carries progression; each page sells one mechanic with one object.
- **Chips/segmented replace content in place [O, ~18/80]** rather than navigating.
- **Spacing/alignment exact values: ND** in evidence. Apply skill tokens [S]: 16 margin, 8 inside group / 24 between, equal card padding 24, nested radius outer=inner+padding, 48 targets.
- **Mascot/character as state carrier [O, ~10/80]**: face/body morphs with mood/progress — emotion is data, not decoration.
- **Register [O/S]**: dark themes carry spectacle/kit reels; light, clean surfaces carry productivity/utility. Sentence-case human microcopy ("One to go", "A little over. Worth it.", "No drama") supports hierarchy in place of extra chrome.

## 3. Animation choreography recipes [S — reconstruction values, tune per app]

| Pattern | Trigger | From → To | Duration / curve [S] | Settle | Exit / reduced-motion |
|---|---|---|---|---|---|
| Screen entry stagger | route push / tab | opacity 0→1, translateY 16→0, order: hero → stats → list → CTA, 40ms stagger | 250–300ms easeOutCubic | no overshoot on text/data | fade only |
| CTA morph payoff | commit tap | label crossfade + icon draw, width fixed | 200ms easeOut; check draw 200ms + 400ms hold | scale 0.96 press → 1.0 | instant label swap |
| Count-up number | value change | old→new, tabular, slot fixed | 300–500ms easeOut | lands exact, no bounce | set final |
| Selection re-skin | chip/card tap | hero colour/face/score interpolate | 250ms easeInOut | selected = border+fill+icon, never colour-only | instant |
| Sheet detent | drag/tap | extent peek→half→full, snap | 300ms easeOutCubic | velocity-aware snap, scrim 40% | fade/slide down |
| Celebration burst | commit success only | particles from CTA/hero, gravity fall | 600–900ms, once | fades out, never loops | check morph only |
| Ambient hero (orb/candle/bubbles) | idle on hero screen | slow loop scale/translate ≤4px | 2–4s easeInOut alternate | pauses off-screen | static |
| Spring picker / peek-&-settle [O named, params S] | scroll/drag release | overshoot ≤6% then settle | spring damping ~20, stiffness ~180 | one overshoot max, never on dense lists | snap |
| Draw-on (logo/route/silhouette) | splash/detail entry | stroke 0→100% | 600–900ms easeInOut | wordmark/content fades after | show complete |
| Scan/progress sweep | analysis running | % 0→100 + ring fill synced | tied to real progress, min 500ms display | score count-up at end | static % text |

Rules: ease-out entrances, never linear (except geo/loop interpolation); interruptible — retarget mid-flight, never queue; exit faster than entry (~70%); nothing moves that the user is reading; every animation has a reduced-motion equivalent.

## 4. Flutter implementation map [S]

- Implicit first: `AnimatedContainer` (selection re-skin, card expand), `AnimatedSwitcher` (CTA label morph, chip content swap — key by state), `AnimatedOpacity/Positioned`, `TweenAnimationBuilder` (count-up, ring, score).
- Explicit when choreographed: `AnimationController` + `Interval` curves for entry stagger (hero 0–0.5, stats 0.2–0.7, list 0.4–1.0 of one 300ms controller); `SpringSimulation`/`ScrollPhysics` for picker peek-&-settle; `PageView` onboarding with scroll-offset interpolation (parallax, 3D swing rotateY ≤10°). One controller per hero object is the account's signature move.
- Hero objects: `CustomPainter` (rings, orbit, skyline, face, candle) isolated in `RepaintBoundary`; shaders only for orb/glass heroes with low-end fallback; particles via painter, capped count, once. Scene-state morphing: one state change tweens gradient + scene + numeral together. Play layers (bubbles, particles) must not block taps — separate hit-testing.
- Sheets: `DraggableScrollableSheet` snap detents; map/camera padding follows extent (see ride-hailing reference).
- State: flow state machine per feature (intent→detail→commit→payoff); return-trip reconciliation = single source of truth, hub reads same state — never animate a number the data doesn't support.
- Semantics: payoff morph announced (`liveRegion` throttled), selection `Semantics(selected, inMutuallyExclusiveGroup)`, ambient/celebration decorative-excluded, 200% text, reduced-motion via `MediaQuery.disableAnimations`.

## 5. Anti-patterns seen / to avoid

- Caption/content mismatch and duplicate captions on different apps (evidence-quality flag; never copy demo copy).
- Same-app reposts decay sharply (166k → 35k → 23.5k plays) — motion novelty is the product; repeating a flow without a new motion idea underperforms. Clone-of-known-brand + full commerce flow outdraws pure-concept single screens in this account.
- Overshoot/spring marketed on kit reels but absent elsewhere — do not spring everything; dense/data surfaces settle flat.
- Ambient motion on data screens, celebration on spend, confirmation screens that navigate away instead of morphing in place — all absent from the successful grammar; keep absent.
- Over-claiming motion physics: the evidence shows *what changes* and *what triggers it* far better than *how it eases*. Stagger/spring/exit numbers need frame-level evidence from elsewhere; label any such value [S].

## Detail Files

Per-reel extraction for all 80 reels (domain, flow, choreography, settling, components, technique, [O]/[S]/ND marks, plays/likes/comments/dates), ordered by plays descending, plus each chunk's cross-reel counts and performance notes. Open with `muse.read` only when a specific reel, labelled effect, chunk count, or data-quality flag is needed:

- `references/flutter-animation-settling-reels-00-19.md` — reels #0–#19 (183,439→9,988 plays): commerce/travel clones, the Airbnb kit's labelled beats (#11), candle, photo spiral, voice UIs.
- `references/flutter-animation-settling-reels-20-39.md` — reels #20–#39 (9,569→4,330 plays): four labelled kits (#28 innur, #29 Nouriva, #36 GlowLens, #39 Keyward) — the named spring/elastic/rubber-band evidence.
- `references/flutter-animation-settling-reels-40-59.md` — reels #40–#59 (4,238→2,817 plays): CareCircle kit (#41), gift-box reveal (#47), icon-pack zero-reflow reskin (#53), mood kit scrub/spring picker (#59).
- `references/flutter-animation-settling-reels-60-79.md` — reels #60–#79 (2,661→234 plays): return-trip cases (#61/#67/#69), Compass and Aira labelled kits (#70/#77), scroll-scrub story (#63), bubbles (#78).

## Watched-evidence correction (2026-12-23)
82 reels listed, 80 watched frame-by-frame, 0 narration (music/silent).
Payoff grammar is two: in-place morph AND brand-colour flood. Sheets
are default, direct manipulation common, hero/shared-element frequent.
Kit reels are camera zoom, not app motion. ~45 unique designs; caption
mismatches confirmed. Settling order hero→headline→proof→CTA pinned.
See designer-mindset-requirements-user-thought.md §2.1–2.3.
