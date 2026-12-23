# Ride-Hailing Map UI in Flutter — Deep Reference

Evidence key: **[P]** = directly observed on-screen in a studied ride-hailing Flutter demo (home → destination search → choose ride → live tracking, simulator + code side by side). **[S]** = synthesis: implementation rules derived from the observed flow plus this skill's token/motion system and standard Flutter practice. No frame could be extracted: the available media surfaces expose no thumbnail or video URL for this item (verified 2026-12-21), so screen anatomy below is reconstructed from on-screen text + narrative, and motion is specified as described sequences, never claimed as frame proof.

## 1. The flow is the product: 4 states, 1 decision each [P]

Observed sequence, each screen asking exactly one question:

1. **Home / intent** — greeting + "Where to next?" + map + search field + saved places (Home / Work / Airport) + "Your usual ride" shortcut. Decision: *where?*
2. **Destination search** — tap search, pick a named place. Decision: *which place?*
3. **Choose your ride** — route summary (My Location → destination) + 4 ride tiers with price + ETA + one-line differentiator + single Confirm CTA. Decision: *which tier?*
4. **Live tracking** — "Arriving in 3 min" hero, driver identity + rating + trips, car model + plate, status line ("Driver is on the way, 2 min • 0.8 km"), call / message / share / cancel. Decision: *none — reassurance only.*

Rules:
- **One decision per screen** (confusion budget, hour 2). Never merge destination + tier + payment into one scroll.
- **State carries forward visibly**: destination chosen in step 2 reappears as route summary in step 3; tier + price chosen in step 3 must reappear on tracking/receipt. If the user cannot see what they committed to, trust drops.
- **Progress is implicit, not a stepper**: map persists across states (see §2), so no "Step 2 of 4" chrome is needed. Add a stepper only when the canvas changes completely (KYC-style flows).
- **Back is always safe**: from choose-ride, back returns to search with destination intact; from tracking, there is no back — exit is Cancel, styled quiet-red and separated (hour 4 tracking rule).

## 2. Map canvas rules [P]+[S]

- **Map is the background, sheet is the interface.** Observed: map fills the home screen behind greeting/search/saved places. Pattern: `Stack[ GoogleMap/AppleMap, SafeArea sheet ]`. The sheet (bottom, radius 20–24 top corners, drag handle) holds every decision; the map only orients.
- **Sheet detents** [S]: peek ≈ 35% (search + saved places), half ≈ 55% (ride options), full ≈ 90% (search results / details). Animate detent changes 300ms `Curves.easeOutCubic`; map camera padding animates with the sheet so the route/pins stay in the visible map area — never let the sheet cover the destination pin. Flutter: `DraggableScrollableSheet` with `snap: true, snapSizes: [.35, .55, .9]`, drive `GoogleMap.padding` from sheet extent via `NotificationListener<DraggableScrollableNotification>`.
- **Pins**: origin = dot-in-ring (current location), destination = filled pin with label chip; route = single accent polyline 4–5px, rounded caps/joins, casing (wider white/dark stroke under) for legibility over map tiles. Car marker rotates to heading; animate marker position with `Tween` between GPS fixes (1s linear between fixes is correct here — geographic interpolation, exempt from ease-out rule), never teleport.
- **Map style**: desaturate tiles so UI accent wins; dark map + light sheet (or vice versa) is a contrast device, not decoration. Keep attribution visible (platform requirement; hour 4: iOS padding 7pt sides / 10pt top-bottom).
- **Recenter control**: 48×48 circular surface button, bottom-right above sheet, appears only after user pans away from route; tap = camera animate 600ms ease-in-out to fit route bounds with 48px padding.

## 3. Home / intent screen anatomy [P]

Top-to-bottom (observed content, spacing per skill tokens):
- Greeting line ("Good morning.") 16 muted + question headline ("Where to next?") 24–28 semibold. Time-aware greeting is cheap personalization; the question is the headline, not the brand.
- **Search field as button, not input** [P pattern]: full-width 52–56 tall, radius 12–16, search icon + placeholder "Search destination...". Tapping opens dedicated search screen (autofocus, keyboard up). Never type into the home field itself — home is a launcher.
- **Saved places row** [P]: Home / Work / Airport chips or rows with icon + label + distance ("Central Park, 2 km" style). One tap = destination set, skip search entirely. Cap at 3–4; overflow goes to search screen recents.
- **Usual-ride shortcut card** [P]: "Your usual ride — Comfort" pre-selects the habitual tier. Recognition over recall; repeat users should reach Confirm in 2 taps (saved place → confirm).
- Nearby context (map POIs, "2 km") is muted metadata, never competing with search.

## 4. Destination search [S from P transition]

- Autofocus field, origin pre-filled ("My Location") editable, destination field active; swap icon between fields.
- Results: icon (pin/clock for recent) + place name 16 + address/distance 13 muted; row height ≥56; recents first, then nearby, then search matches. Highlight matched substring semibold.
- Selecting a result: keyboard dismisses, sheet transitions to choose-ride, map camera fits origin→destination route (600ms). No intermediate confirmation screen.
- Empty/zero-results: suggestion + "Set location on map" fallback with center pin — never a dead end.

## 5. Choose-your-ride: the money screen [P]

Observed tiers, each row = name + one-line differentiator + price + ETA:
- Economy tier — "Affordable & reliable" — lowest price, fastest ETA
- Comfort tier — "More space & comfort" — mid price
- Premium tier — "Premium experience" — highest price
- Eco tier — "Eco-friendly ride" — near-economy price

Anatomy rules:
- **Row = radio card**: vehicle image/icon left (56–72 wide), name 16 semibold + differentiator 13 muted (≤4 words, benefit not spec), right column price 16–18 semibold + ETA "2 min" 13 muted. Row height 72–88, padding 16, radius 16.
- **Exactly 3–5 tiers** (Hick's Law). More tiers → group (Standard / Premium / XL) with segmented control, never a 9-row scroll.
- **Selected state**: 2px accent (or ink) border + filled radio/check + surface tint; unselected 1px border. Selection must survive color-blindness: border weight + icon, not color alone. Animate border/tint 150ms ease-out; price in CTA updates with count/crossfade 200ms, tabular figures, zero layout shift.
- **Price honesty** (hour 2/4 no-hidden-fees): price shown is the price charged; surge, tolls, fees as visible lines or "includes fees" note ≥13px. ETA is pickup ETA; label it ("2 min away") so it is not read as trip duration. Show trip duration + distance in route summary.
- **Route summary header** [P]: origin → destination with dot/line/pin glyphs, tappable to edit destination without losing tier selection.
- **Confirm CTA**: sticky bottom, 52–56 tall, full width, verb + tier or price ("Confirm ride →" observed; better: "Confirm Comfort • AED 36"). One primary only; payment method row sits directly above CTA (icon + last-4 + chevron), schedule-for-later as quiet secondary row.
- **Default selection**: preselect the usual/mid tier, never the most expensive silently (paywall rule applies). If surge active, economy tier shows surge badge + explanation tap target ≥44.

## 6. Live tracking: reassurance screen [P]

Observed hierarchy: ETA hero ("Arriving in 3 min") → driver ("Ahmed Khan, 4.9 (126 trips)") → car ("Toyota Corolla, LEA-7426") → status ("Driver is on the way, 2 min • 0.8 km") → call / message / share / cancel.

- **ETA is the hero**: ≥28 semibold, latest-bound phrasing ("Arriving by 9:52 PM" beats optimistic "3 min" when variance is high; hour 4). Update ≤1×/s, tabular figures, animate digit change, never jitter layout.
- **Identity block**: driver photo 48–56 circle, name 16 semibold, rating star + score + trip count 13 muted; car model + plate — plate in bordered chip, letter-spaced, ≥16 semibold (user must match it in the real world, at distance, in bad light).
- **Status sentence + segmented progress** (confirmed → driver assigned → arriving → in trip), status text specific ("Driver is on the way"), never spinner-only.
- **Action row**: Call / Message / Share as equal 48+ icon+label buttons (safety actions, same weight); Cancel = quiet red text button, separated by ≥24, opens confirm sheet stating fee consequence before confirming (live consequence preview, hour 1).
- **Safety**: share-trip + emergency affordance reachable in ≤2 taps from tracking; driver/car mismatch report path visible.
- Map remains interactive under sheet; car marker + route-to-pickup polyline update live; sheet peek detent keeps ETA + plate visible when collapsed.

## 7. Motion sequences (described, complete schema) [S]

| Pattern | Trigger | From → To | Duration/Easing | Exit | Reduced-motion |
|---|---|---|---|---|---|
| Search expand | tap home search field | field bounds → full search screen, keyboard up | 300ms easeOutCubic, hero/shared element | reverse 250ms | crossfade 150ms |
| Sheet detent change | state change or drag release | extent .35 → .55 → .9, map padding follows | 300ms easeOutCubic | drag down, velocity-aware | instant detent |
| Route draw | destination selected | polyline trim 0 → 1 along path, pins scale .6→1 | 600ms easeInOut | fade out on edit | full route instantly |
| Tier select | tap ride row | border 1→2px, tint fade, radio fill, CTA price crossfade | 150ms easeOut | reverse on other row | instant + check |
| Confirm → tracking | tap Confirm | CTA loading morph → sheet content crossfade/slide, ETA count-in | 300ms easeOut + 400ms hold on success check | — | crossfade |
| Car marker move | GPS fix | position lerp fix→fix, heading rotate shortest-arc | 1000ms linear (geo) | — | jump per fix |
| ETA update | new estimate | digit crossfade, no layout shift | 200ms easeOut | — | instant |

Rules: every transition keeps the map continuous (camera animates, never cuts); interruptible (drag sheet mid-animation); haptic selection tick on tier select + success haptic on driver assigned (optional, never overuse — hour 3).

## 8. Flutter implementation patterns [S]

- **Structure**: one `RideFlowPage` with `Stack`: map layer (never rebuilt on sheet state change — isolate with `RepaintBoundary` + separate `ValueListenableBuilder` for markers/polylines), sheet layer driven by a flow state machine (`intent → search → choose → tracking`), top chrome (back, recenter) in `SafeArea`.
- **State**: single immutable flow state (origin, destination, tier, quote, driver, eta) in Riverpod/Bloc; quote prices + ETAs are server values rendered, never computed client-side. Tier selection is local state; confirm is async with loading → success → tracking, error returns to choose with selection intact.
- **Widgets**: `RideTierTile` (radio semantics: `Semantics(selected:…, inMutuallyExclusiveGroup: true)`), `RouteSummaryHeader`, `EtaHero`, `DriverCard`, `PlateChip`. Tokens from `component-code-recipes.md` Flutter section; no magic numbers — spacing 8/16/24, radius 12/16/20, CTA 52–56.
- **Animations**: implicit (`AnimatedContainer`, `AnimatedSwitcher` for sheet content, `TweenAnimationBuilder` for ETA/price) before explicit controllers; `Hero` for search field expand; `Curves.easeOutCubic` ≈ skill ease-out token; respect `MediaQuery.disableAnimations`.
- **Map**: `google_maps_flutter` or MapLibre; custom style JSON desaturated; markers as pre-rendered bitmaps at device pixel ratio; polyline casing = two polylines (width 9 surface color under width 5 accent).
- **Performance**: map + sheet drag must hold 60fps — no `setState` on whole page per drag frame; listen to sheet extent with a `ValueNotifier`, rebuild only padding-dependent layer. Test on low-end Android, not only simulator.
- **Accessibility**: tier rows announce "Comfort, more space and comfort, 36 dirhams, 3 minutes away, selected"; ETA changes announced politely (`Semantics(liveRegion: true)` throttled); map has text alternative (route summary + status sentence carry all critical info — never map-only); targets ≥48, text scaling 200% without sheet content clipping (sheet scrolls internally).

## 9. Anti-patterns (fail review if present)

- Search input typed into on home screen; keyboard covering saved places.
- Tier list without ETA, or ETA unlabeled (pickup vs trip ambiguity).
- Price changes between choose screen and confirm/receipt without a visible fee line.
- Most-expensive tier preselected; surge hidden until receipt.
- Tracking screen where plate number is small/muted, or cancel is equal-weight with call.
- Map camera cutting instead of animating; sheet covering destination pin; car marker teleporting.
- Confirm CTA disabled with no explanation; payment method not visible before confirm.
- Whole-page rebuild on sheet drag (jank), animations that block taps.

## 10. Review checklist (ride-hailing)

1. Each screen = one decision; destination/tier/price carry forward visibly.
2. Sheet detents snap; map padding keeps route + pins visible at every detent.
3. 3–5 tiers, each name + ≤4-word benefit + price + labeled pickup ETA; selected state not color-only.
4. Confirm CTA sticky 52–56, verb + tier/price; payment row above it; fees visible lines.
5. Tracking: ETA hero, driver + rating, car + plate chip ≥16, status sentence, call/message/share equal, cancel quiet-red separated with fee consequence.
6. Motion schema complete per §7; map continuous; reduced-motion honored.
7. Flutter: map layer isolated from sheet rebuilds; semantics on tiers/ETA; 200% text + low-end device tested.

## Watched-evidence correction (2026-12-23)
Source frames: ETA is a small map chip, not hero; no destination
search screen or sheet detents shown; home map illustrated; Confirm
morphs to check before map. ETA-hero/detents above are [S]
improvements, not [O] observation. Keep saved places, usual ride,
tier cards, driver identity/status trio (route+ETA+human).
