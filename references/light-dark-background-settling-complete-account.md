# Light vs dark difference, background weight & element settling — complete-account study

Evidence: one Flutter agency account (6,544 followers, 135 posts on profile when studied), **140 posts fetched, media-understanding read for all 140 in 4 parallel passes** (5 returned empty narrative+caption and are excluded from UI counts; on-screen text empty throughout, so anatomy rests on narrative + caption). No thumbnail/video URL exposed by any media surface, so no new screenshots; [O]=observed in caption/narrative, [S]=synthesis/reconstruction for reproduction, never presented as observed. No social links in this file. The 140-post per-post deep read lives in the two detail files listed at the end; this document is the synthesis to apply.

## 0. The target post, read properly — caption vs image mismatch [O]

The user-sent post's **caption** frames a light-vs-dark skin-health comparison: "clean light mode with clear metrics" vs "immersive dark mode with profile details and pollen levels", both keeping navigation + daily scores front and center; visible calendar with day highlights, score rings/progress bars, prominent bottom navigation.
The **image itself** (media-understanding narrative) is a different comparison: a split-screen **"AI made" vs "Human made"** with a central V/S badge on a green gradient backdrop. Left: Marcus Chen, March 2027, acne care plan, Skin Health Score 78%, UV exposure, recommendation 7.8/10 (gentle cleanser + moisturizer), serum bottle. Right: Priya Nair, Austin Texas, April 2027, skin health score 78% with bar graph, pollen 42 moderate, recommendation 7.8/10 (niacinamide + moisturizer), serum bottle.
**Rule extracted from the mismatch itself [S]:** never cite a caption as proof of what a screen shows; a comparison is only valid when the same person, same data, same date appear on both sides. Here the two sides change person, month, city, metric (UV vs pollen) and advice while keeping the score identical (78%, 7.8/10) — so it proves layout grammar, not theme superiority and not AI-vs-human quality. Any light/dark or before/after claim in a skill, portfolio or A/B must hold data constant and change only the variable named. This account repeats the flaw: after-screens routinely change products/prices/names (posts 0–34 in the detail files), one caption says dark mode over a bright UI, one caption duplicates a neighbouring post. Extract component patterns; never efficacy claims.

## 1. What actually stays the same vs changes, light ↔ dark

From the target post + account-wide theme evidence (dark claimed in ~25/140 captions, light/white language ~37/140 [O]; which domains get which theme is in §4):

**Stays identical (the skeleton) [O/S]:**
- Information order: greeting/profile → calendar strip with today highlighted → hero score (ring or bar) → 2–4 metric cards (UV, pollen, hydration…) → today's recommendation card → bottom navigation.
- Geometry: same margins, card radii, card heights, ring centre, nav height, tap targets. Theme is a token swap, never a re-layout; if dark mode moves anything, it is a bug.
- Data and copy: same score, same recommendation sentence, same labels. Only colour tokens change.
- Navigation position and item set; selected state still icon+label, never colour-only.

**Changes (tokens only) [S, anchored in account palettes]:**
| Token | Light | Dark | Why |
|---|---|---|---|
| bg | #F7F8FA / soft tint (pale green for skin/health) | #0E1116 near-black, never #000 | Dark bg carries immersion; pure black kills elevation steps |
| surface/card | #FFFFFF | #171C24 (lighter than bg) | Elevation in dark = lighter surface, not shadow |
| ink (primary text) | #14181F | #F2F4F7 | ≥12:1 on bg both ways for hero numbers |
| muted text | #6B7280 (≥4.5:1 on white) | #A0A6AE (≥4.5:1 on surface) | Muted must still pass AA; grey-on-grey is the #1 dark-mode failure |
| accent (ring, selected day, CTA) | saturated brand (e.g. #15803D green) | same hue lightened/desaturated ~10–15% (e.g. #4ADE80→use #34D399-class) | Saturated colour vibrates on dark; lighten, don't just reuse |
| chart/ring track | ink at 8% | white at 10–12% | Track must read as "remaining", not disappear |
| border | ink 8% | white 8% | Separation without shadow |
| shadow | soft 0 8 24 ink/8% | none → border + surface step | Shadows are invisible on dark |
| semantic (pollen moderate, UV high) | amber/red text ≥4.5:1 + label word | softened amber/rose + label word | Never colour-only; word ("Moderate") carries meaning in both |

**Health-data specifics [O/S]:**
- Score ring: one hero number (78%) + ring + one-line state sentence ("Improving · +4 this week"); ring arc = accent, track = token above; number tabular, fixed slot so count-up never reflows.
- Calendar strip: 7 days visible, today = filled accent pill + white/dark ink by contrast, completed = dot or check under date, future = muted; selected day ring distinct from today fill (two states, two treatments).
- Pollen/UV: value + unit + severity word + one action ("42 · Moderate — rinse face after being outdoors"); severity colour is decoration, word is data.
- Recommendation card: score 7.8/10 small, advice sentence large; product image right, text left; one card, one action.
- One viz per screen section: ring OR bars OR line, never stacked; goal/target labelled beside value; time-range switch (Week/Month) as chips.

## 2. How much background matters vs text vs everything else (visual weight budget)

The user asked explicitly: quantify background vs text vs other elements. Budget below is [S] — a reproduction recipe consistent with this account's screens and the skill's 60-30-10 rule — expressed as share of *attention*, not pixels. Background owns most pixels and must own the least attention.

| Layer | Pixel share | Attention share | Job | Failure mode |
|---|---|---|---|---|
| Background (bg + gradient/tint) | 55–70% | ~10% | Mood, grouping field, contrast floor | Gradient/pattern fights text; saturated bg steals accent's job |
| Cards/surfaces | 20–30% | ~15% | Grouping, elevation, tappable affordance | Card-on-card nesting >2 deep; shadows in dark |
| Text (hero number, titles, body, labels) | 5–10% | ~45% | The actual answer: score, price, ETA, advice | Muted grey for decision text; hero number same size as labels |
| Data-viz (ring, bars, sparkline) | 3–8% | ~15% | Shape of progress at a glance | Multi-series clutter; legend instead of direct label |
| Icons + imagery (product, avatar, illustration) | 3–8% | ~10% | Recognition, emotion, trust | Stock image bigger than the answer; icon-only nav |
| Navigation + CTA | 5–8% | ~5% at rest, 100% at commit | Orientation + the one action | CTA same weight as secondary; nav labels missing |

**Background rules [S]:**
1. Background sets mood in the first 200ms and then must disappear. Light health = calm pale tint (trust, cleanliness); dark finance = near-black (focus, premium). Emotion lives in bg + imagery; clarity lives in text. Never reverse them.
2. Contrast floor: every text token ≥4.5:1 on the exact bg/surface it sits on (≥3:1 only ≥18pt/bold 14pt+; hero numbers aim ≥7:1). Test on the gradient's lightest AND darkest stop, not the average.
3. Gradient budget: one hue family, ≤8–10% lightness travel across the screen behind text; stronger gradients only in header/hero zones with no small text, or behind a scrim (black 40–60% / white 70%+) before text.
4. Background groups, cards decide: tint zones separate sections; the tappable/decision surface is always a card with border or elevation step, in both themes.
5. Dark bg is not "light bg inverted": raise surface lightness for elevation, soften accent/semantic colours, replace shadow with border, increase muted-text lightness until AA passes.
6. If removing the background colour/gradient changes what the user understands, the background was carrying data — move that meaning into text/labels. Background may carry feeling, never facts.

**Text rules [S]:**
1. Hierarchy by size+weight first, colour second: hero 28–34 semibold → title 18–20 → body 14–16 → label 12–13 muted. Colour alone never creates a level.
2. Decision text (score, price, stock, ETA, severity word) = ink token, never muted. Muted is only for context the user may skip.
3. One hero number per screen; everything else is supporting. Two equal heroes = no hero.
4. Labels sit with their value (above or left, 4–8px gap); value right-aligned in rows; units attached to numbers, always.
5. Sentence case, specifics over categories ("Arrives Thursday", "Pollen moderate"), state sentence under every hero metric.

**Other elements [S]:** spacing is the cheapest hierarchy (8 inside group / 24 between; whitespace share ~30% of screen is healthy, not empty); icons 20–24px with labels in nav, icon-only only for universal actions (search, close, heart) with ≥44 tap target; imagery earns its size only when it identifies (product, person, place) — decorative image ≤25% of viewport height on data screens; navigation fixed, labelled, selected = filled icon + ink label + indicator, unselected = outline + muted.

**Balancing test [S]:** squint/blur test — at blur, you should see exactly: one hero blob (score), one CTA blob, nav strip. If background pattern, imagery or a promo banner is equally visible at blur, it is overweight; demote it (smaller, quieter, lower) before touching text.

## 3. How elements are set (settling / stacking order) — reproduce exactly

**Layer stack, back → front [S]:** 1) background token/gradient → 2) section tint zones → 3) cards/surfaces → 4) data-viz inside cards → 5) text/icons/imagery → 6) sticky elements (bottom nav, CTA bar) → 7) overlays (sheet, toast, dialog). Nothing in a lower layer may overlap text in a higher layer except scrims designed for it.

**Vertical setting order on a dashboard/health home [O skeleton, S values]:**
1. Safe-area + 16 margin; header row: avatar+greeting left, notification/profile right (44 targets).
2. Calendar strip (health) or search+chips (commerce) — the "where/when am I" anchor, directly under header.
3. Hero card: score ring left or centre, state sentence under/beside; fixed height so count-up/state change never reflows below content.
4. Metric row: 2–4 equal cards (UV, pollen, hydration, sleep), equal heights, 8–12 gap, value+unit+word each.
5. Recommendation/list section: title row (18 semibold + quiet "See all"), then rows/cards 8 apart inside, 24 from previous section.
6. Bottom navigation fixed (56–64 + safe area), 4–5 labelled items; content scrolls under with bottom padding = nav height + 24 so last card never hides.
7. Commitment CTA, when present, sticky above nav or replacing it in flow screens (52–56, verb+object).

**Anchoring/alignment [S]:** one left margin line (16) for header, section titles, card content; card padding 16–24 equal all sides; nested radius outer = inner + padding; right-aligned values in rows; ring centre, hero number slot and CTA position are fixed geometry — content swaps inside, frame never moves (settling rule from the 80-reel study, confirmed here: paired screens keep identical frames, only content/theme changes).

**Entrance settling [S, durations reconstruction — source states none]:** background instant (no fade) → header fade 150ms → hero card fade+rise 8px, 250ms ease-out → metric cards stagger 40ms → list rows stagger 30–40ms, max 6 animated → nav/CTA present from frame 1 (never animate navigation in). Count-up hero number 300–500ms tabular. Theme switch: cross-fade tokens 200–300ms, geometry frozen, no element re-enters. Reduced motion: all fades ≤100ms or instant, no rise, no count-up.

**Fixed vs swaps [O/S]:** fixed = nav, header frame, calendar strip position, hero card frame, CTA position. Swaps in place = score value, severity word/colour, recommendation text, list content under chips, selected day pill. A state change that moves a fixed element is a defect.

**Light vs dark settling:** identical order, geometry, stagger and resting positions; only tokens cross-fade. Test both themes at 200% text: metric cards wrap to 2×2 before truncating values; severity word never truncates.

## 4. Account-wide system (140 posts)

- **Format [O]:** paired two-phone mockups dominate (home+detail, before/after, A-vs-B, AI-vs-human, three-tool comparisons); caption template in most image posts: pain hook ("Struggling…?" ~62/140) → app definition → screen walkthrough → 3-word style line ("Calm palettes. Clear hierarchy. Consistent navigation.") → exactly 3 checkmark features → friction question → "Save this for your next…". Agency tagline baked into creatives; carousels end on contact/QR slide.
- **Two home skeletons [S from counts]:** commerce = greeting/location → search → category chips → promo → card list; dashboard = greeting → hero metric → 2–4 quick actions/metric cards → recent list. Domain changes the hero metric (balance, score, ETA, dose, amount due), never the skeleton.
- **Never-scroll-away set [O]:** bottom nav (named ~half of captions), search, cart, price/Add, sticky commitment CTA. Repeat actions shrink (circular +, preset chips, one-tap reorder); only the commitment action is enlarged.
- **Data-viz vocabulary [O]:** one hero number + one viz (ring=goal/readiness, bar=status/period, line=time, scale=risk, map=route) + metric cards; direct labels, goal beside value, time-range chips; dense multi-series charts essentially absent — that absence is the anti-clutter lesson.
- **Theme follows domain [O]:** dark = finance/crypto/audio/utility (premium/focus); light-soft = health/beauty/real-estate/commerce (calm/trust). Dark is a positioning choice, not a default; ~1 true light+dark pair of the same screen in the whole account, so token rules above are [S] built on the skill's verified dark-mode section.
- **Trust microcopy adjacent to money/health [O]:** masked cards, balance visibility toggle, verified badges, ratings with denominators, severity words — beside the value, never buried in settings.
- **Asset reuse [O]:** same concept reposted as still → walkthrough video → alternate-CTA repost; comparisons often uncontrolled (data changes between sides). Learn layout grammar; do not inherit comparison method or engagement claims. Top post overall is a real-estate before/after (2,324 likes vs ~75 median); AI-vs-human target post 686 — observed only, no causal claim.
- **Gaps not to inherit [O]:** no empty/error states (only scan/analyze intermediates), no accessibility evidence, no motion durations/easing, no controlled theme pairs. Design those from this skill's other sections.

## 5. Flutter implementation [S]

Where §1's table gives ranges/examples, the token values below are the concrete instance to copy.

```dart
// Tokens: one ThemeExtension, two instances. Geometry never branches on brightness.
class AppTokens extends ThemeExtension<AppTokens> {
  final Color bg, surface, ink, muted, accent, track, border;
  final Color warn, danger, success; // always paired with a text label
  const AppTokens({required this.bg, required this.surface, required this.ink,
    required this.muted, required this.accent, required this.track,
    required this.border, required this.warn, required this.danger, required this.success});
  @override AppTokens copyWith({...}) => ...;
  @override AppTokens lerp(AppTokens? other, double t) => AppTokens(
    bg: Color.lerp(bg, other!.bg, t)!, /* ...lerp every token: theme switch cross-fades 250ms, geometry frozen */);
}
const lightTokens = AppTokens(bg: Color(0xFFF2F7F2), surface: Colors.white,
  ink: Color(0xFF14181F), muted: Color(0xFF5B6472), accent: Color(0xFF15803D),
  track: Color(0x1414181F), border: Color(0x1414181F),
  warn: Color(0xFFB45309), danger: Color(0xFFB91C1C), success: Color(0xFF15803D));
const darkTokens = AppTokens(bg: Color(0xFF0E1116), surface: Color(0xFF171C24),
  ink: Color(0xFFF2F4F7), muted: Color(0xFFA0A6AE), accent: Color(0xFF34D399),
  track: Color(0x1FFFFFFF), border: Color(0x14FFFFFF),
  warn: Color(0xFFFBBF24), danger: Color(0xFFFB7185), success: Color(0xFF34D399));
```
- `MaterialApp(theme:, darkTheme:, themeMode:)`; read tokens via `Theme.of(context).extension<AppTokens>()!`; no `if (isDark)` in layout code — if a widget branches on brightness for anything except token choice, refactor.
- Score ring: `CustomPainter` arc + `TweenAnimationBuilder<double>` 400ms easeOut, centre `Text` tabular (`FontFeature.tabularFigures()`), `Semantics(label: 'Skin health score 78 percent, improving')`, wrapped in `RepaintBoundary`.
- Calendar strip: horizontal `ListView` of 7 day cells (48 wide), today = filled accent, selected = 2px ink ring, completed = dot; semantics include state words ("Today, completed").
- Severity: `Row[icon, Text('42 · Moderate')]` — colour from token, meaning from word; never a coloured dot alone.
- Entrance: one `AnimationController` + `Interval` stagger hero→metrics→list (40ms offsets), nav/CTA outside the animation; respect `MediaQuery.disableAnimations`.
- Verify: contrast script on every token pair both themes; screenshot light+dark at 360×800 and 390×844, 200% text; blur test (§2) both themes.

## 6. Review checklist
- [ ] Same data/geometry/copy in light and dark; only tokens differ
- [ ] Every text token ≥4.5:1 on its actual surface/gradient stop, both themes
- [ ] Background ≤10% attention: blur test shows hero + CTA + nav only
- [ ] One hero number, state sentence attached, tabular fixed slot
- [ ] Severity/status always word + colour, never colour-only
- [ ] Calendar: today fill ≠ selected ring ≠ completed dot
- [ ] Fixed frame: state/theme change moves nothing
- [ ] Nav labelled, CTA verb+object, content padding clears nav
- [ ] Comparison claims hold data constant; caption never cited as screen proof

## Detail Files

- `~/workspace/custom-skills/ui-ux-design-coding/references/light-dark-background-settling-posts-00-69-detail.md` — per-post deep read for posts 0–69 (chunks 1–2: method, all 70 entries, chunk synthesis counts). Open with `muse.read` when you need the evidence behind a rule above, a specific post pattern, or chunk-level counts.
- `~/workspace/custom-skills/ui-ux-design-coding/references/light-dark-background-settling-posts-70-139-detail.md` — per-post deep read for posts 70–139 (chunks 3–4: method, all 70 entries including the 5 empty posts 73–77, chunk synthesis counts). Open with `muse.read` for the same reasons.

## Watched-evidence correction (2026-12-23)
144 posts, 136 downloaded+read visually. Three backgrounds
(presentation/app/photo) must be budgeted separately; blur lands on
headline/photo/CTA. Theme follows mode not domain; hybrid norm;
token-swap rarely demonstrated. Empty/error states exist; OST 24/29
videos; totals ignoring toppings/qty and ~19 uncontrolled
before/afters found in frames. See designer-mindset reference §2.2.
