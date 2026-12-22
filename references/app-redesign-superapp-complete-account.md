# App redesign system — super-app, travel, food, fashion, fitness (complete-account study, 2026-12-23)

Evidence: 137 posts fetched (97 video / 22 carousel / 18 image), media-understanding for all; design-bearing subset = 44 redesign captions, ~19-25 narrated/carousel case studies (same app often video+carousel = one decision, not independent proof). Concept redesigns, no usability/metric data, no frames/measurements exposed: [O]=observed in caption/transcript/on-screen text, [S]=synthesis/buildable spec. Guide only, no source links.

Core in one line: diagnose equal-weight competition, demote before adding, separate verbs/state/records, promote personal (favourites/recents/repeat), give the worker element (map/restaurant/service) the background and first fixation, promo last.


# Digest C — Super-App Home / Map-First Rides / Food Discovery + Tail-Post Lessons

> Evidence key: **[O]** = directly observed in the supplied caption / media-understanding text. **[S]** = synthesis: a buildable rule, size, or order inferred from that evidence — treat numbers as starting specs to validate, not as measured pixels from the source screens. No post links or handles are included; posts are cited only by their index in the supplied set (~#100–#136, plus the named super-app carousel).

## 0. Coverage and honesty limits

- **[O]** The super-app carousel is a 5-part argument: (1) problem — a do-everything app where too much competes for attention on open; (2) Home fix; (3) Rides fix; (4) Food fix; (5) recap — "clearer Home, bigger map, restaurants sooner." That recap is itself a design rule: a redesign (and a home screen) must be summarisable in one line per surface. **[S]** If you cannot state each tab's job in ≤6 words, the IA is not settled yet.
- **[O]** Posts ~#100–#136 are mostly older business / talking-head / podcast content, not screen redesigns. Only 6 of 37 (#101, #114, #124, #130, #131, #132) carry narrative/transcript/on-screen-text understanding; the rest are caption-only. **[S]** Therefore: do **not** mine the tail for visual tokens (colour, radius, spacing). Mine it only for product/process rules (MVP scoping, one-tap shortcuts, game-loop settling) in §7, and mark everything visual in §§1–6 as derived from the carousel's stated changes.
- **[O]** No frames, screenshots, or measurements were supplied for the carousel screens. **[S]** All dp / % / type values below are recommended specs that operationalise the stated changes; they must be re-checked against real screens before being quoted as "what the redesign did."

---

## 1. The core diagnosis: competition for first fixation

- **[O]** Stated Home problem: two sideways-scrolling rows of services, with wallet Balance and a toll account sitting *amongst* the services, and "nothing tells you where to look first."
- **[O]** Stated Rides problem: the map — the element that should do most of the work — feels small; the header takes more space than it needs.
- **[O]** Stated Food problem: plenty of categories and filters, but no restaurant visible; the user must scroll before seeing anywhere to order from; a promo occupies the top.
- **[S] Unifying rule — every surface has exactly one "worker" element and everything else is support.** Home's worker = the service the user came for (usually a favourite or a repeat). Rides' worker = the map + pickup point. Food's worker = an orderable restaurant card. If the worker is not visible, largest, and first-fixated in the initial viewport, the screen fails regardless of how complete its filters/categories are.
- **[S] First-fixation test (apply to any screen):** squint / blur the screen to ~10% detail. One element must still read as "start here." If two or more elements tie in size + saturation + contrast, demote all but one (smaller, greyer, lower, or behind a section header). This is the measurable form of "nothing tells you where to look first."
- **[S] Competition budget:** in the first viewport allow at most **1 saturated hero element + 1 primary CTA**. Promos, balances, category chips, and filter rows are all "loud" by default; each additional loud element must pay for itself by removing or quieting another.

## 2. Super-app Home IA — services vs balance vs favourites vs recents

### 2.1 Separate kinds, not just sections
- **[O]** Fix applied: Balance + toll account were given **their own section**, removed from inside the service rows; a **Your Favourites** section was added for most-used services; **previous activities** were brought onto Home.
- **[S] Rule — never interleave unlike object types in one rail.** A service tile is a *verb* ("book, order, pay"); a balance is a *state* ("you have X, top up"); a recent activity is a *record* ("you did Y, repeat/track"). Mixing state tiles into a verb rail breaks scanning because the eye must re-classify every tile. Group by kind, label each group, and keep tile anatomy constant inside a group.
- **[S] Rule — money state is persistent context, not a destination competing with destinations.** Balance/toll belong in a compact, always-in-the-same-place strip (see order below), visually quieter than services: neutral surface, one number, one small action (Top up / View). It should be *glanceable*, not *tappable-looking* at hero weight — unless balance is low/negative, in which case it temporarily earns alert weight (colour + action) and then settles back.

### 2.2 Recommended Home order [S, built from the observed fix]
1. **Header (quiet):** location/address selector + avatar/notifications. One line, no hero banner. The address is context for every service below it, so it sits above them and stays small.
2. **Your Favourites (first, loudest service block):** the 3–4 services this user actually uses, as large tiles. **[O]** This is the carousel's explicit addition. **[S]** Cap at 4; a 5th favourite is just the full catalogue again. Order by personal frequency, stable across sessions (do not re-sort daily — muscle memory beats freshness; re-rank only on explicit edit or a sustained usage shift).
3. **Balance + toll strip (compact, neutral):** two half-width cells or one row: label (12–13sp, muted) → amount (17–20sp, semibold) → chevron/small action. **[S]** Place it *below* favourites if the user's dominant intent is booking/ordering; place it *above* only for wallet-first products. Either way it is its own labelled section, never inside the service grid.
4. **All services (complete catalogue, calm grid):** fixed grid (e.g. 4 columns), **not** two sideways-scrolling rows. **[O]** The two horizontal rows were named as part of the problem. **[S]** Horizontal rails hide inventory and force a second scroll axis before the user knows what exists; a super-app's catalogue is small enough (typically 8–16 services) to show in a 2–4 row grid with "See all" only beyond ~12. If a rail must exist, show a peek of the next tile (≥16dp) and a section header with "See all" — never a rail that looks complete but isn't.
5. **Previous activities / recents (repeat & track):** last 2–3 activities as full-width rows: service icon, one-line summary (route / restaurant / item), time or status, and a **Repeat / Reorder / Track** action. **[O]** Bringing these onto Home was an explicit fix. **[S]** Recents convert Home from a launcher into a *continuation* surface; the repeat action must be one tap to a pre-filled flow, not a deep link to the service's own home.
6. **Promo / discovery (last, or interleaved only after recents):** one promo card maximum in the first two viewports. **[S]** See §4 — promo-above-content is the Food mistake; do not repeat it on Home.

### 2.3 Favourites vs recents vs catalogue — who wins
- **[S]** Favourites = *declared/habitual intent* (stable, user-controlled). Recents = *situational intent* (decays with time). Catalogue = *exploration*. Visual weight must follow that order: favourites largest, recents medium rows, catalogue smallest tiles. Inverting it (big catalogue, buried favourites) is the original sin this redesign corrects.
- **[S] Cold start:** with no favourites/recents, do not show empty labelled sections. Show catalogue first with a one-line "Pin your most-used services" affordance (long-press / edit), and let favourites/recents sections *appear* once they have ≥1 real item. Empty-state sections teach the user to ignore section headers.
- **[S] Editability:** favourites need an obvious edit path (Edit button in the section header, not buried in Profile). A favourites row the user cannot change becomes just another catalogue row within a month.
- **[S] One service, one home:** a service may appear in Favourites *and* in All services (duplication for speed is fine), but it must have identical icon, name, and destination in both places. Renaming or re-iconing per section destroys recognition.

## 3. Map-first rides

- **[O]** Fix applied: map given more room, header shrunk, **current pickup location** added, **recent and favourite destinations** placed right there on the rides surface.
- **[S] Rule — the map is the background, the canvas, and the primary input; chrome floats on it, it does not frame it.** Target: map occupies **≥55–65% of viewport height** in the idle/booking state [S spec]; header collapses to a floating back button + compact title pill, or disappears into the sheet. Every dp given to a static header is taken from spatial understanding (where am I, where is the car, how far is the pin).
- **[S] Pickup is a fact to confirm, not a field to fill.** Show current pickup as a labelled pin + a one-line address row ("Pickup: <street> · Change"). Pre-fill from GPS, make correction one tap, and never open rides with an empty "Where from?" field when location permission exists. **[O]** Adding current pickup was an explicit fix; **[S]** the generalisation is: pre-answer every question the device already knows (location, home/work, last destination) and ask the user only to confirm or override.
- **[S] Destinations before typing:** recent + favourite destinations (Home, Work, last 2–3 places) as tappable rows/chips directly under the "Where to?" field, above the keyboard's usual position and visible *before* the keyboard opens. Typing is the fallback for new places, not the default path for habitual ones. This is the rides instance of the Home rule: favourites/recents outrank catalogue/search.
- **[S] Sheet settling:** booking controls live in a bottom sheet with 2–3 detents (collapsed = destination search + saved places; mid = vehicle options + price; full = details/payment). The map must remain visible at every detent except full; when the sheet rises, re-centre the map's focal point (pin/route) into the *remaining* visible map area — a pin hidden under the sheet is a broken screen even if the layout is "correct."
- **[S] Price/ETA honesty at the choice point:** vehicle rows show ETA + price range together, same baseline, no tap-to-reveal. **[S, general]** In rides, time and money are one decision; splitting them across screens manufactures abandonment at the confirm step.
- **[S] State continuity:** searching → driver assigned → arriving → in-trip should keep the same map, same pin language, and a sheet whose content swaps in place. Do not navigate to a new screen per state; the user is watching a place, not browsing pages.

## 4. Food discovery order

- **[O]** Fix applied: promo moved **down**, cuisines brought **up under the search bar**, **Favourites added to the filters**, featured restaurants moved **much higher** so orderable places are visible without scrolling.
- **[S] Canonical food-home order:**
  1. **Delivery context line** (address + ETA promise) — quiet, one line.
  2. **Search bar** — the known-item path, always second, never below a promo.
  3. **Cuisine / category rail** directly under search — the browse-by-craving path, icon + label chips, one row with peek.
  4. **Filter row including Favourites** — **[O]** favourites as a *filter*, not only a section. **[S]** This is a distinct, reusable move: personalisation as a filter chip ("Favourites", "Ordered before", "Offers") composes with cuisine/sort instead of competing with them for a whole section. Keep ≤5 visible filter chips; the rest behind "Filters."
  5. **Featured / nearby restaurants — first card fully or mostly visible in the initial viewport.** **[S spec]** At least one complete restaurant card (image, name, rating, ETA, fee) above the fold on a ~700dp-tall viewport; if filters + categories + promo push the first card below the fold, the screen is a directory, not a food app.
  6. **Promo** — below the first restaurant block. **[O]** Explicitly demoted. **[S]** A promo is an interruption of intent; it may borrow attention only after the user has seen something orderable. One promo per viewport, never a promo carousel above content.
  7. **Full restaurant list** with consistent card anatomy (see §6).
- **[S] Categories are a means, restaurants are the end.** Any discovery surface (food, shopping, services) fails if its taxonomy is visible but its inventory is not. Audit rule: *time-to-first-orderable-item* — count scrolls/taps from tab open to a tappable real item; target **0 scrolls** on food home.
- **[S] Favourites in food = reorder speed.** Favourite restaurants should expose "Reorder" / last-order summary on the card or one tap deep. A favourite that still requires rebuilding the basket from the menu is a bookmark, not a shortcut.

## 5. Background vs text weight

- **[O]** The carousel's complaints are all weight complaints in disguise: services/balance competing (equal weight), header too heavy vs map (chrome outweighing canvas), promo/categories outweighing restaurants (marketing/taxonomy outweighing inventory).
- **[S] Weight hierarchy (assign every element one level; only one Level-1 per viewport):**
  - **L1 — the worker:** favourite tiles / map+pin / first restaurant card. Largest area, full saturation or photography, boldest type.
  - **L2 — the decision data:** prices, ETAs, ratings, balance amount, destination names. Semibold, primary text colour, tabular numerals.
  - **L3 — labels & taxonomy:** section headers, cuisine names, filter chips. Medium weight, secondary colour, small caps or 13–15sp — present for scanning, never louder than L2.
  - **L4 — chrome & marketing:** headers, promos, badges, dividers. Quietest surfaces; promo gets colour only after L1 is established (§4).
- **[S] Background does the grouping; text does the naming.** Use surface tint / card elevation / spacing to show "these belong together" (balance section, favourites block) so section-header text can stay small and muted. If a header must be large and bold for the grouping to read, the background/spacing has failed — fix the container, not the type.
- **[S] Photography/map is background that must not fight text:** restaurant images and maps carry detail, so text over them needs a scrim/gradient or a solid chip behind it, and only L2 data (rating, ETA, fee) may overlay imagery. Body text, descriptions, and addresses belong on solid surfaces below the image. Map labels are the map's job; app text floats in pills/sheets with solid fills, never bare over streets.
- **[S] Colour budget:** one brand colour for L1/CTA, one semantic set (success/warning/error) used sparingly, everything else neutral. Balance/toll, filters, and catalogue tiles stay neutral so the favourite/CTA colour actually signals "start here." If every service tile is a different saturated colour, colour stops carrying hierarchy and becomes noise — differentiate services by icon + label, unify by container.
- **[S] Type scale [starting spec]:** screen title 20–22sp semibold (or absent when the tab bar already names the surface); section header 15–17sp semibold; tile label 13–14sp medium, max 2 lines; card title 16–17sp semibold, 1 line truncated; meta (rating/ETA/fee) 12–13sp regular secondary; amount/price 16–20sp semibold tabular. Line-height ≈1.25–1.4×; never shrink type below 12sp to fit more taxonomy on screen — cut taxonomy instead.

## 6. Element settling (how elements come to rest on screen)

- **[S] Definition used here:** settling = where an element finally rests (position, size, neighbours) and whether the eye accepts it without re-scanning. The carousel's fixes are all re-settling: balance settles into its own section, promo settles below restaurants, destinations settle onto the map surface, recents settle onto Home.
- **[S] Settle by frequency × urgency:** daily + urgent (favourite service, pickup, reorder) rests in the first viewport, thumb-reachable lower-middle for primary actions; weekly (catalogue, filters) rests one scroll or one tap away; rare (settings, full history, help) rests in Profile/overflow. Re-audit when usage data changes — settling is a data decision, not a taste decision.
- **[S] Stable anchors:** elements the user reaches for blindly (search bar, favourites row, balance strip, bottom nav) must rest at identical coordinates across sessions and across tabs where shared. Personalisation may change *content* inside an anchor, never the anchor's position/size. Moving anchors to promote new features taxes every existing user for a minority gain.
- **[S] Card anatomy settles once, repeats everywhere:** restaurant card = image (fixed aspect, e.g. 16:9 or 4:3 [S]) → title row (name + rating) → meta row (cuisine · ETA · fee) → optional offer line. Activity row = icon → summary → time/status → action. Service tile = icon → label. Same anatomy in favourites, featured, search results, and recents — the eye learns one pattern and scans by position, not by re-reading.
- **[S] Spacing rhythm [starting spec]:** 16–20dp screen margins; 24–32dp between sections; 12–16dp between cards; 8dp icon-to-label; section header 12dp above its content, 24dp+ above the header (headers belong to what follows — proximity must say so). Inconsistent gaps make equal elements look unequal and break the L1–L4 weight system.
- **[S] Motion settling:** sheets/cards animate to rest with a short ease-out (≈200–300ms) and no overshoot on data surfaces; the map camera eases to frame pin+destination, then stops — continuous drift reads as instability. Elements must not shift after load (reserve space for images, balances, ETAs with skeletons of final size); layout shift after first paint is unsettled design, and on Home it directly recreates "nothing tells you where to look first."
- **[S] Thumb & reach:** primary CTA (Book, Order, Repeat, Top up when alerted) rests in the bottom third or as a sticky bottom bar above the nav; destructive/rare actions rest top or in overflow. Search and filters rest top (they are *starting* tools, read first); commitment actions rest bottom (they are *finishing* tools, tapped last). Do not invert this.

## 7. Tail posts (~#100–#136): transferable product rules

- **[O] Lean MVP (#131, #114):** build the minimum feature set that satisfies early adopters, launch fast, learn from real users; the planning sequence runs write-it-down → vision → audience → revenue model → MVP features → sketch → pitch → validate with users. **[S] UI translation:** a super-app home is an MVP problem — favourites + recents + catalogue is the minimum; every extra rail/promo/banner must argue its way in against the competition budget (§1), and validation = observed first-tap behaviour, not stakeholder preference.
- **[O] One-tap shortcuts/widgets (#124):** stacked glanceable widgets (calendar, journal prompt, reminders, news) plus custom one-tap actions (create note, new meeting, play playlist) that open a single prompt instead of the full app. **[S] UI translation:** this is the same principle as favourites/recents/reorder — the best interface to a habitual action is a pre-filled prompt, not a home screen. Design every repeat action as: one tap → confirm/edit pre-filled values → done. If your "shortcut" lands on a generic home, it is not a shortcut.
- **[O] Single-mechanic game loop (#101):** one target number, a small set of playable numbers, four operators, level progression with rising difficulty; menu = level + one PLAY button. **[S] UI translation:** a focused surface shows one goal, the exact inputs needed, and one primary action — the rides sheet and food card should be equally legible. Progression (levels / order tracking / trip states) is shown as "current + next," not as a full map of everything.
- **[O] Caption-only tail (#100, #102–#113, #115–#123, #125–#129, #133–#136):** business tips, podcast promotion, hiring/cost/agency topics, a fitness-app and a coffee-brand redesign mentioned by caption only, with no usable screen detail in the supplied data. **[S]** Recorded here so the gap is explicit: no visual rules should be attributed to these posts. In particular, the two caption-only redesign mentions must not be cited as evidence for any layout claim until frames/understanding are supplied.

## 8. Implementation notes (Compose / Flutter) [S]

- Model Home as a single lazy list of typed sections (`Favourites`, `BalanceStrip`, `Catalogue`, `Recents`, `Promo`) so order is data-driven and A/B-testable; render a section only when it has content (cold-start rule, §2.3).
- Keep tile/card composables/widgets anatomy-identical across sections; pass content, not layout variants. Reserve fixed aspect ratios for images and fixed heights for balance/ETA rows to prevent layout shift (§6).
- Rides: map as full-bleed background layer; header and sheet as overlays; on sheet detent change, animate map camera padding so the pin stays in the visible region.
- Food: search + cuisine rail + filter row may pin/stick on scroll **only after** the first restaurant card has been seen; a sticky taxonomy block that permanently eats 30% of the viewport recreates the original problem in miniature.
- Persist favourites order locally + server-side; never silently re-sort. Log first-tap target on Home/Food/Rides to validate settling against real frequency.

## 9. QA checklist [S]

1. Blur test: one L1 element per viewport (§1).
2. Home: balance/toll in own section, not in service rail; favourites ≤4, editable, stable; recents show Repeat/Track; catalogue is a grid or a peeked rail with "See all."
3. Rides: map ≥55% of viewport; pickup pre-filled; recent/favourite destinations visible before keyboard; pin never under sheet.
4. Food: search → cuisines → filters (incl. Favourites) → restaurant card above the fold; promo below first restaurants; 0 scrolls to first orderable item.
5. Weight: one saturated hero + one primary CTA per viewport; headers quieter than decision data; no bare text over map/photo.
6. Settling: anchors at fixed coordinates; identical card anatomy everywhere; no layout shift after load; primary CTA in thumb zone.
7. Cold start: no empty labelled sections; catalogue-first with pin affordance.

## 10. One-line summary

**[O→S]** Separate kinds, promote the habitual (favourites/recents) over the complete (catalogue/categories), give the worker element (service, map, restaurant) the space and weight, demote marketing below inventory, and let background/spacing group while text only names — so the first fixation is always the right one.


---

# App-Redesign UI/UX Digest — Home, Hierarchy, Background Weight & Element Settling

> **Evidence marking:** **[O]** = directly observed in a caption, spoken transcript, or on-screen text in the fetched data. **[S]** = synthesis/generalisation by the analyst (including visual details known only from media-understanding narrative summaries, marked conservatively as [S]). No post links or handles are included; app/brand names are used only to identify the pattern source.

## 0. Scope and evidence base

- [O] Corpus: 137 posts (97 video, 22 carousel, 18 image), spanning 2021–2026 in the fetched set; 44 captions mention a redesign.
- [O] Media-understanding covered the first 50 posts. Of those, the design-bearing set is posts 1–14 (detailed before/after carousels with per-slide caption text) and 41–50 (narrated redesign videos with transcripts + on-screen text). Posts 15–40 are mostly personal/business/entrepreneur content and were excluded from rule extraction.
- [O] Apps with usable redesign evidence: Careem (super-app), Domino's, Letterboxd, Emirates, Starbucks, PureGym, Tesla, Vinted, UNIQLO, Trainline, British Airways, Zara, Avios (×2 parts), Premier League, Vitality, TfL Go, Nando's, Formula 1 (×2 parts), Hilton Honors.
- [O] Several apps appear twice — once as a narrated video, once as a before/after carousel with the same changes (e.g. Careem, Domino's, British Airways, Zara) — so repeated moves across formats are one design decision, not independent evidence.
- [S] Beyond the media-understanding range, captions alone (titles only, no transcripts) show the same series continuing (food, fashion, travel, ticketing, messaging, fitness-tracker redesigns, incl. "Liquid Glass" restyles). No rules below rest on those title-only posts.
- [S] Limitation: these are concept redesigns presented for an audience. No user-testing, analytics, accessibility audit, or shipped-product outcome is reported anywhere in the evidence. Treat every rule as a design heuristic demonstrated on-screen, not a validated result.

---

## 1. The redesign method (the repeatable recipe)

The same 7-step method recurs across almost every app:

1. **Name the one-sentence diagnosis first.** [O] Every redesign opens with a single friction statement, not a feature list: "a lot competing for attention the moment you open it" (Careem), "minimal doesn't always mean clear" (Zara), "Home and Browse overlap, Favourites are buried in Profile" (Vinted), "some of the information you need most often is surprisingly easy to miss" (Tesla), "parts of the app feel far less personal and harder to navigate than they need to be" (Starbucks).
2. **Keep the brand, fix the structure.** [O] Explicitly repeated: "Still Zara / Still British Airways / Still UNIQLO. Just with a much clearer direction"; "The goal wasn't to make Starbucks look like a completely different app"; Tesla kept "existing visual language, but reorganised the experience". [S] Identity is treated as an asset to amplify (see §3), never as the thing to replace.
3. **Audit screen-by-screen in a fixed order: Home → core task screen → menu/navigation.** [O] Carousel structure is consistently Home, then the money screen (booking / order / menu / collect), then menu or tab bar. Videos narrate top-to-bottom within each screen ("Starting at the top… Moving down… Finally…").
4. **For each screen, state what's wrong in weight terms before changing anything** — too big, too flat, same weight as everything else, buried, competing, oversized, taking space from the real content. [O] (See §3/§5 for the vocabulary.)
5. **Apply a small set of moves, in this priority:** (a) shrink/compact the oversized element, (b) promote the primary task/content up, (c) group the rest into named sections, (d) personalise with favourites/history, (e) delete or demote duplicates. [S] — this ordering is inferred from repetition; no single post lists it.
6. **Leave good screens alone — and say so.** [O] Starbucks splash: "There's actually nothing wrong… So we left it alone" (changed only what happens after it). PureGym Pass: "we didn't redesign it for the sake of it" — cleaned hierarchy, moved PIN higher. Domino's menu: "didn't need a complete overhaul." Zara category page: "one of the stronger parts… improved the hierarchy" only. Emirates booking: "actually isn't bad. It just needed a clearer structure."
7. **Close with the outcome in user terms, 2–3 clauses.** [O] "A clearer Home, a bigger map on Rides, and restaurants sooner on Food." / "More personality. More focus. Better visibility of progress. And quicker access to the things members actually use."

[S] **Method rule for reuse:** diagnosis sentence → preserve identity → Home first → weight audit per screen → compact/promote/group/personalise/delete → explicitly spare what works → outcome summary. A redesign that can't state step 1 in one sentence isn't ready to draw.

---

## 2. Home screen & super-app design

### 2.1 Home's job definition
- [O] Home must have **one focused job**; overlapping screens get merged or one is deleted. Vinted: Home+Browse did "parts of the same job" → categories moved onto Home, Browse removed from tab bar, Favourites took its slot: "One screen with a much more focused job." Nando's: Home mostly pointed at ordering → Home and Order merged into one screen. Trainline: the "Search" tab actually behaved like Home (popular journeys, promotions, discovery) → renamed Home, dedicated Search tab added: "Sometimes better UX is about giving a screen the right job."
- [O] Conversely, a Home with **no** distinct job should be deleted: Avios — "do we really need a home screen when everything in this app is about collecting or spending?" → Spend becomes the default landing screen, Favourites moves from header into the tab bar.
- [S] Test: if you can't finish "Home exists so the user can ___ in under 5 seconds" differently from every other tab, merge or delete a tab.

### 2.2 Super-app Home (many services, one screen) — Careem as the template
- [O] Diagnosis: "Two rows of services scroll sideways, Balance and Salik sit in amongst them, and nothing tells you where to look first."
- [O] Fix, in settling order: compact header (city + search combined, filter shortcut to narrow by service type) → **money/status gets its own dedicated section** directly under search (Balance + Salik auto top-up pulled out of the service grid) → **Your Favourites** (user-pinned most-used services, editable) replaces undifferentiated scrolling rows as the primary service entry → Send Money kept but currency conversion re-laid left-to-right (send → recipient gets) → **previous activities / "Do it again"** (recent ride with "Ride again", recent order with "Reorder", filterable All/Rides/Food/Quik) brought onto Home.
- [S] Super-app settling principle: **status/money → pinned favourites → full catalogue → history/repeat**. The full service list still exists but stops being the first thing; personal frequency, not the org chart, orders the grid.
- [O] Money-like elements must never sit *inside* a service/icon grid at icon weight — they get a named section with balance values visible (Careem Balance/Salik; cf. Avios balance compacted but kept at top, §5).

### 2.3 What Home must surface (the recurring Home payload)
Across apps, Home is rebuilt to contain, roughly in this order:
1. [O] **Personalised greeting / identity moment** — "Welcome back, [name]" (Careem), handwritten name-on-cup treatment (Starbucks), "Good afternoon, [name] — Let's make today count" (Vitality), "Hungry, [name]?" (Nando's), personalised greeting + signage-inspired type (PureGym).
2. [O] **The user's current state / next event** — next flight on Home when a trip is booked (British Airways), progress moved "right to the top" + next workout from training plan (PureGym), weekly activity tile + rewards-to-unlock (Vitality), battery level given "much more prominence" + parked location (Tesla), goal progress bar at top of Collect (Avios), your club's position/form/next fixture (Premier League).
3. [O] **Primary task entry, singular and obvious** — Book a flight / Add an existing trip hierarchy (BA), destination search + check-in + flight status fast access (Emirates), ordering-mode choice (Nando's eat-in/collect/deliver), Shop the Collection CTA (Zara/UNIQLO).
4. [O] **Repeat/favourites rail** — previous orders (Domino's, Starbucks), recent + favourite destinations (Careem Rides), recently used features (Tesla), favourites filter (Careem Food).
5. [O] **Discovery/content, demoted below the fold line of usefulness** — featured fares tightened, dining/entertainment made "more useful" (Emirates); featured products + recommendations from order history (Starbucks); featured news then latest news (Premier League); store personalised by followed team, last (F1).

- [S] Home weight budget implied by the redesigns: greeting+state ≈ first viewport's top third, primary task + repeat ≈ middle, discovery/promotion ≈ below. Promotion is never deleted — it is **moved down** (Careem Food promo moved down so restaurants appear; Emirates hero "used to promote rather than help you travel" → rotating banner + task access).
- [O] **Context-aware primary action:** Nando's — if you're inside a restaurant, Eat In becomes the main option; otherwise Collection at nearest restaurant is highlighted, with location prompt ("Looks like you're at… Change / Yes, order to my table"). F1 race card changes state when a session is live. BA surfaces next flight only when booked. [S] The primary CTA slot is stateful, not static.

---

## 3. Background vs text/elements — visual weight

This is where the redesigns are most opinionated. The background is never neutral wallpaper; it is assigned a weight and a job.

### 3.1 The hero/background must not out-weigh the task
- [O] BA: "The current hero takes up a huge amount of space and pushes some of the most useful actions towards the bottom" → hero height reduced, everything brought up, hero becomes a *destination feature* (content), not a billboard.
- [O] Emirates: great imagery, but space "used to promote rather than help you travel" → hero becomes a rotating banner; task access added over/around it.
- [O] UNIQLO: "huge search bar and a busy hero image, which makes the content harder to scan" → search removed from header, hero photography **simplified**, headline made "much easier to read", hero becomes carousel with one CTA. Caption summary: "Less interface. More room for the collection to do the talking."
- [O] Tesla Climate: "the car graphic dominates a lot of the available space while the controls sit much further down" → graphic reduced slightly, controls raised, target temperature made "far more prominent". [S] Rule: the decorative/brand visual shrinks *a little*, the control/value grows *a lot* — rebalancing, not removal.
- [O] Hilton: hero image kept large but made functional — search bar placed *into* it and expanded into a real booking tool (destination/dates/guests/rates). [S] A big background earns its area only if the primary task lives on it.
- [O] Zara inverse case: oversized logo watermark reduced/faded so **campaign photography becomes the hero**; headline + CTA + quick routes layered after. [S] When the product *is* the imagery (fashion), background photo carries maximum weight and text/UI is minimised on top of it; when the product is a task (booking, climate, rides), imagery is capped and controls carry the weight.

### 3.2 Brand colour as background = hierarchy signal, used in bands, not floods
- [O] Trainline login: "very green" full-bleed background with all sign-in options at equal hierarchy → destination photography background (gently changing), branding brought forward, options re-weighted (see §5). Header switched to darker navy on Home.
- [O] BA booking/menu: "brought more of BA's navy into the screen to give the experience much more character"; menu leaned "further into BA's navy" with membership info on top. Hilton: navy brought into search-results header "to make the header more consistent with home", navy + prominent search on Help. [S] Dark brand band at top = identity + anchoring; content below stays light/scannable.
- [O] Hilton special offers: given "its own colored background to break up the layout". [S] A single tinted section band is used as a **separator/landmark** in a long scroll — background change substitutes for dividers and extra headings.
- [O] Vitality: "bring in more of Vitality's vibrant pink to give the app some character" (app was too muted vs brand). PureGym: physical gyms are teal/yellow/bold type/geometric graphics, "but the app feels much more muted" → physical brand imported into app. Nando's: more brand colours + neon personality accents in menu/rewards. [S] Diagnosis pattern: if the real-world brand is loud and the app is muted, the fix is background/accent saturation up — but applied to headers, accents and section bands, while reading surfaces stay calm.
- [O] Careem tab bar: "the dark green tab bar draws a little too much attention away from the content" → replaced with a lighter version "that looks more like Careem". [S] Persistent chrome (tab bar) must be the *lightest* weight on screen; a saturated dark bar permanently out-shouts content. Domino's kept the frosted-glass tab bar (translucent = low weight, content shows through) while moving Basket into it.

### 3.3 Text on background
- [O] UNIQLO hero: simplify photo **and** make headline easier to read — treated as one move. [S] Implied rule: never fix text legibility by only enlarging text over a busy photo; quieten the photo (crop, darken, simplify) first, then set one headline + one CTA.
- [O] Zara: headline ("THE TAILORING EDIT") + single CTA button + three quick-route tabs settle over the photo in that order; nothing else competes. [S] Text-over-image budget: 1 headline, 1 CTA, ≤3 secondary routes.
- [O] Letterboxd kept dark-mode, film-first personality while restructuring; streaming services use recognisable logos in Search. [S] On dark backgrounds, recognisable brand marks/posters carry scanning; text labels can shrink because imagery does the identification.
- [O] F1: featured-news image area reduced in height **and headline made bolder**; six oversized articles → four compact tiles. [S] When image area shrinks, headline weight must rise to keep the card scannable — weight is conserved across the card, just moved from picture to type.

### 3.4 Cards, tiles and density
- [O] Oversized cards are the most repeated defect: Avios featured flight cards + promotional cards "much more compact… see more offers at once"; Hilton hotel cards "enormous → reduce image height and tighten information density"; F1 articles; Trainline Popular Journey cards shortened; Vinted photo uploader more compact with multiple slots shown from the start.
- [O] Equal-weight grids are the second defect: Vinted Browse "gives every category the same visual weight"; BA menu "long list of large white cards, so everything has roughly the same level of importance"; UNIQLO category grid mixes clothing categories and tech ranges so they "all compete for attention"; Letterboxd Search "one long list with very little hierarchy".
- [S] Density rule extracted: a card may be large only if it is (a) the primary task, (b) the user's own state/next event, or (c) a single featured item. Everything list-like defaults to compact so ≥2–3 items are visible per viewport; if every item looks important, none is — break the grid with one featured size + compact rest (Domino's: competing deal tiles → **one** featured carousel).

---

## 4. Element settling / order (what sits where, and in what sequence)

### 4.1 Canonical top-to-bottom settling order
[S] Synthesised from the narration order repeated across videos ("starting at the top… moving down… finally") and carousel slide order:

1. **Compact identity header** — condensed logo/brand mark, profile/notifications top-right, greeting. [O] Hilton: logo condensed, profile to top-right (frees a tab slot). UNIQLO: notifications + profile top-right after search removed from header. F1: brand mark reduced and turned into a series selector. Premier League: Explore/Following moved to top-right corner.
2. **State strip** — balance, points/status, progress, battery, next event (compact, high). [O] Vitality: points + gold status condensed *into the header*; Avios balance made "much more compact", boost button shrunk; Tesla battery prominent; PureGym progress at top.
3. **Search / primary input** — directly under header/state, or embedded in hero. [O] Careem city+search combined; Domino's menu search added; Letterboxd/Vitality/Hilton-Help search prominent; Zara menu proper search bar; UNIQLO Search+Scan at top of the new Search screen.
4. **Primary task / favourites** — pinned, personal, one-tap. [O] §2.2–2.3.
5. **Content sections in named groups**, each with a heading and See-all. [O] Letterboxd Lists: Watchlist top → your lists → cloned lists → official/community/categories/popular. Vitality Offers: search → featured carousel → For You → browse by category → popular. Avios Collect: goal → featured retailers → promotions (compact) → boosted offers → ways to boost → in-store near you.
6. **Promotion / cross-sell last or in leftover space.** [O] PureGym Pass: subtle PT promotion placed in *remaining* space of a frequently-opened screen, after PIN/access priority. F1 Store last. Careem Food promo moved down.

### 4.2 Bottom settling (thumb zone & persistence)
- [O] **Primary completion action pinned at bottom, always reachable:** Vinted "List item permanently accessible at the bottom" + Save draft; Starbucks quick-add/favourites/checkout easier to access; Tesla charging: status immediate, **stop charging in one tap**, deeper controls behind "Charging controls".
- [O] **Tab bar holds only top-frequency destinations; freed slots go to buried-but-loved features:** Favourites into tab bar (Vinted, Avios), Basket into bottom nav (Domino's), Pass raised in navigation (PureGym), Watch tab added + Explore demoted into More (Premier League), Offers replaces vague "Get Healthier" (Vitality), My Card prominent in tab bar (Nando's), Offers shortcut after profile moved up (Hilton), tab bar introduced where missing (TfL: journeys, service status, profile).
- [O] **Bottom sheet over map/canvas for search:** TfL large tiles replaced with interactive bottom sheet (search field + favourite destinations; drag up for recents + nearby stations) over the map; Careem Rides map enlarged/raised, "Where to?" brought down, pickup + recent/favourite destinations in the sheet zone. [S] Map/canvas owns the background; input settles in the thumb zone as a sheet — never shrink the map to fit a form.
- [O] Badges only for claimable value: Vitality rewards tab badge "so users don't miss out on rewards they can claim". [S] Badge = money/value waiting, not generic notifications.

### 4.3 Progressive disclosure settling (what waits)
- [O] Optional complexity appears only when invoked: return date optional — "if you need one, you just add it" (BA); Open Return "only appears if you actually need it" (Trainline); add/remove return flight while choosing dates instead of Return/One-way/Multi-city tabs up front (Emirates + BA — same move twice); Tesla charge limit/current/port-unlock behind one controls entry; Premier League score strip expands to key events, tap score → highlights (stories integrated *into* scores, not a separate rail).
- [O] Hidden-behind-popup content that users compare must be surfaced inline: Avios "ways to boost" were behind a pop-up → brought directly onto Collect screen "making them much easier to compare" (Compare/Best value labels on-screen).
- [S] Disclosure rule: hide *settings*, surface *comparisons*. If the user's job is choosing between options, all options settle on one screen; if the job is monitoring, one status + one stop/primary action settles, settings wait.

### 4.4 Within-card settling
- [O] The deciding number gets the biggest type in the card: Avios retailer cards give "more prominence to how many Avios you can collect" + favourite quick action; in-store cards show distance + earn rate; Tesla target temperature prominent; F1 podium (1st/2nd/3rd) before full results list; Letterboxd film rows carry rating + view count + quick Watchlist action inline.
- [O] Metadata that supports the decision rides on the card, not a detail screen: ratings/filters on Careem Food (Favourites, 4.7+ Rated, 30 min on-screen), kcal + price on Nando's dishes, form guide (last-5) in F1 standings with tap-through to the race.
- [S] Card anatomy implied: [image/logo] → [name] → [deciding number, largest] → [1–2 metadata] → [one quick action: favourite / add / reorder / watchlist]. Anything beyond that belongs on the detail screen.

---

## 5. Hierarchy rules

1. [O] **One thing is first.** Every diagnosis of failure is "nothing tells you where to look first" / "everything has the same importance" / "competing for attention". Every fix creates an explicit first-read: featured carousel (Domino's), Watchlist at top (Letterboxd), progress at top (PureGym), podium before table (F1), score strip before news (Premier League).
2. [O] **Shrink the loud, don't just grow the quiet.** Balance/boost button shrunk (Avios), progress wheel + status condensed into header (Vitality), oversized race heading cleaned up to fund the podium (F1), logo condensed (Hilton, F1, Zara), hero heights cut (BA, Emirates, UNIQLO, F1 news). [S] Hierarchy is mostly created by *demotion*; screen area is a zero-sum budget and the redesigns always name what paid for what ("with that extra space, we can introduce…", "used the space to make the main screen much richer" after removing Letterboxd's four tabs).
3. [O] **Equal options ≠ equal weight.** Trainline login: Apple/Google get recognisable treatments, email separated, Business demoted to secondary — "Same options. Much clearer hierarchy." BA menu grouped into Travel / Offers & Rewards / Support / Legal with membership on top. Zara menu: Women/Men/Kids primary, accordion with popular categories first. UNIQLO: seasonal Featured Categories → All Categories → LifeWear Technology own section lower. [S] Grouping + ordering is the hierarchy tool when deletion isn't possible: "You can still access everything. You just don't need to see everything at once" (repeated near-verbatim for Vinted, BA, Zara).
4. [O] **Two navigation systems = one too many.** Starbucks Order: two nav systems competing → one two-level structure (main categories across top, secondary row to narrow). Premier League: top + bottom nav competing → top removed entirely. Letterboxd Films: four tabs (Films/Reviews/Lists/Journal) removed, content merged into one richer screen. [S] If two systems both answer "where am I / where can I go", delete one and spend the recovered space on content.
5. [O] **Labels over icons for primary actions; icons for recognition.** Tesla Quick Actions labelled + editable. UNIQLO/Hilton hotel types get icons "for quicker recognition" (secondary browsing). Letterboxd streaming logos replace text list. TfL station markers coloured by serving lines "so you can see which lines are available at a glance". [S] Icon-only is acceptable only when the mark is already memorised (brand logos, line colours); novel actions get text labels.
6. [O] **Personal beats generic at equal position.** Your team's result first in the score strip; favourite driver/team shortcuts from onboarding follows; recommendations from order history; "For you based on your activity"; boosted offers "picked from the brands you shop with"; store products personalised by followed team. [S] Personalisation is used as a *hierarchy* device (what's first), not decoration.
7. [O] **Show the outcome, not just the number.** Avios: not just balance but "Where can 72,450 take you?" + destination search by balance + upgrade shortfall on booked flights + goal progress (72% to Tokyo). Vitality: rewards shown locked with "4 more points to unlock"; earn actions show progress bars + points available. Nando's: "2 Chillies away from a Green Reward" with next reward named. [S] State displays must answer "so what / how close / what's next" in the same tile.
8. [O] **Reduce decisions before the task starts.** Booking flows start with from/to/when only; trip-type tabs deleted (BA, Emirates); Trainline journey card starts with origin/destination, passengers secondary in a sheet; Domino's group feature asks one question per step (people → dietary mix → cravings → hunger → budget → editable result). [S] Form settling: 2 fields visible first, everything else sequential or sheet-based; AI/assisted flows still end in a fully editable summary (swap/change sizes/quantities before basket).

---

## 6. Per-app patterns (what each redesign actually did)

### Super-app / multi-service
- **Careem** [O]: Header city+search combined + service filter; Balance/Salik own section under search; Your Favourites (pinned, editable) over scrolling service rows; Send Money conversion left→right; previous activities with Ride again/Reorder on Home. Rides: map bigger/higher, Where-to lowered, pickup + recent/favourite destinations surfaced. Food: promo down, cuisines under search, Favourites in filters, featured restaurants much higher ("not a single restaurant in sight" before). Dark tab bar lightened.
- **Avios** [O]: Home deleted, Spend = landing, Favourites to tab bar; balance + boost compacted; balance reframed as destinations it can buy + search-by-balance + personalised suggestions + quick filters; upgrade shortfall on booked flights; featured cards compacted; shortfall → collect recommendations. Collect: goal+progress top, featured retailers raised, promo cards compacted, earn-rate prominent on retailer cards + favourite action, boost options un-hidden for comparison, in-store nearby with distance + earn rate.

### Food ordering
- **Domino's** [O]: Competing deal tiles → one featured carousel; previous orders for reorder; Basket into frosted-glass bottom nav; menu gets search, Pizza stays hero category, rest in compact grid ("less scrolling, easier browsing"); new group-order flow: headcount → dietary mix → categories → hunger level → budget → AI feast → swap/resize/re-quantify → basket.
- **Nando's** [O]: Home+Order merged; brand colour + personalised greeting; three ordering modes colour-coded, context-highlighted (in-restaurant → Eat In primary; else nearest Collection), location confirmation inline; opening screen removed; menu header shows selected mode, switchable; tab bar restored with prominent My Card; category filters + featured dishes + neon accents; rewards refined, progress to next reward explicit.
- **Starbucks** [O]: Name-on-cup handwriting imported to Home + welcome transition after (unchanged) splash; nearest store surfaced; Rewards simplified; repeat ordering quicker; featured + history-based recommendations. Order: dual nav → two-level (categories top, secondary row), previous orders + featured raised, quick-add/favourites/checkout accessible.

### Travel / transport
- **British Airways** [O]: Hero shortened → destination feature; Book a flight / Add existing trip hierarchy; Membership + Flight Status tiles; next flight on Home when booked. Booking: from/to/when, return optional-add, navy character. Menu: membership top, navy, grouped Travel/Offers & Rewards/Support/Legal.
- **Emirates** [O]: Hero → rotating banner; destination search/check-in/flight status fast access; Important Information → Travel Updates; Featured Fares tightened; dining/entertainment made useful. Booking: route/dates/passengers as distinct sections, trip-type tabs removed, add/remove return inline. Aim stated: companion throughout journey, not just booking tool.
- **Trainline** [O]: Login de-flooded (photo background, re-weighted sign-in options, Business secondary, benefit of signing in stated). Search tab renamed Home (it behaved as one), real Search tab added; navy header; journey cards shortened; Train Detection raised; bottom promo → Railcard saving tile. Journey search: one card, origin/destination first, Single/Return only, Open Return on demand, passengers in secondary sheet.
- **TfL Go** [O]: Street view added beside tube map with toggle; nearest stations highlighted on map; large tiles → interactive bottom sheet (Where-to + favourites, drag for recents/nearby); tab bar added (journeys/status/profile); station markers line-coloured; journey results show duration/lines/changes, detail = step-by-step incl. walking, live departures, stop count.
- **Hilton Honors** [O]: Logo condensed, profile top-right; hero image with booking tool embedded (destination/dates/guests/rates, calendar + guests sheets); Offers tab from freed slot; special offers on own coloured band; hotel types compact + icons. Results: navy header consistent with Home, experiences/types icon row, hotel cards shrunk (image height + density). Help: navy, prominent search, contact raised, topic tiles.

### Retail / fashion / marketplace
- **Zara** [O]: Logo emphasis reduced, campaign photo = hero, collection context + Shop the Collection CTA + New In/Trending/Special Prices routes. Menu: Women/Men/Kids, real search bar, accordion popular-first. Category page kept, hierarchy only: clearer category name, products more breathing room, controls cut to Filter + Sort.
- **UNIQLO** [O]: Search out of header, notifications/profile top-right, hero photo simplified + headline legible + carousel + Shop Collection CTA, category hierarchy strengthened. Category screen → Search experience: Search+Scan top, seasonal Featured, All Categories, tech ranges own section below. Listing: redundant Basket removed, header/controls stripped so products appear sooner, tiles cleaned.
- **Vinted** [O]: Women/Men/Designer/Kids on Home with real product compositions (not illustrations) + See all; Browse tab deleted → Favourites promoted; All-categories screen for the long tail. Sell flow: compact uploader, multiple photo slots upfront, simplified first form, Save draft, List item pinned bottom.

### Media / sport / community
- **Letterboxd** [O]: Films tabs (Films/Reviews/Lists/Journal) removed → one rich screen; Popular This Week capped at two rows with rating/views/Watchlist on each film; Reviews, Lists You'll Love, Journal, Video Store folded in. Search: long list → sections (streaming logos, Browse By shortcuts, Discover: popular/highly rated/anticipated). Lists: dedicated screen, Watchlist top, created/cloned rails, then discovery (official/community/categories/popular).
- **Premier League** [O]: Explore/Following to top-right; stories rail → game-week score strip, your team first, expandable to key events, stories integrated into scores (tap score → highlights); dedicated your-club section (position, last-5 form, next fixture, where to watch, add to calendar); featured news → latest news with followed-club filter; dual nav → top removed, Explore into More, Watch tab added, club shortcut; awards voting section when live; assistant feature given prominence.
- **Formula 1** [O]: Brand mark shrunk → series selector; next-race card + full-schedule button, live state change; quick links = News/Videos + favourite driver/team; featured news shorter + bolder headline; story circles → "This Week" with context; Moments demoted, news raised; six oversized articles → four compact tiles; standings combined (drivers+constructors) since follows already surfaced; Store last, personalised. Part 2: race heading shrunk → podium 1-2-3 before full results; standings simplified + last-5 form guide (positions for drivers, points for constructors), tap result → race; team filter + head-to-head stats.

### Health / fitness / vehicle
- **PureGym** [O]: Physical brand (teal/yellow/bold type/geometric) imported; greeting + signage type; progress top, recommended classes, next planned workout on Home; Pass raised in nav. Bookings: brand carried, weekly date selector, stronger class imagery; My bookings = upcoming then past. Pass: hierarchy cleaned, PIN higher, access priority, leftover space = subtle PT promo.
- **Vitality** [O]: Progress wheel/status condensed into header (points + tier); brand pink up; personalised welcome; weekly activity tile; weekly rewards locked with distance-to-unlock; "Earn points today" with progress bars + points per action; floating tab bar, rewards badge, Offers replaces "Get Healthier". Offers: search, featured carousel, For You by activity, category browse, popular — replacing one buried list.
- **Tesla** [O]: Battery prominent; parked location + route back to car on Home; Quick Actions labelled + editable; long feature list condensed, space given to recently used + latest Creations. Charging: status + one-tap stop only; limit/current/port behind controls. Climate: car graphic reduced, controls raised, target temperature prominent, modes reorganised deliberately.

---

## 7. Anti-pattern catalogue (diagnoses to reuse verbatim in audits)

- [O] "A lot competing for attention the moment you open it" / "nothing tells you where to look first."
- [O] "Everything has roughly the same level of importance" (equal-weight cards/grid/list).
- [O] "Plenty of categories and filters, but not a single restaurant in sight" — controls before content; user must scroll to reach the actual inventory. (Cf. UNIQLO: "a lot happening before you even reach the products.")
- [O] "Two navigation systems competing with each other."
- [O] "Home and Browse are doing parts of the same job" / a tab named Search that behaves like Home.
- [O] Favourites/history "buried" in Profile or behind pop-ups; comparison options hidden behind a pop-up.
- [O] Hero/background "used to promote rather than help you travel"; busy hero + huge search bar making content hard to scan; oversized logo/heading/wheel/balance eating the first viewport.
- [O] Dark saturated tab bar that "draws too much attention away from the content."
- [O] Muted app vs loud physical brand ("feels much more muted" / "far less personal").
- [O] Asking trip-type/mode decisions "before they've really started"; long form feel in a quick task (selling, journey search).
- [O] Number without meaning: balance/points shown without what it buys or how close the next reward is.
- [S] Redesigning a screen that already works "for the sake of it" — the evidence repeatedly calls this out as an error to avoid.

## 8. Audit checklist (synthesis — apply to any existing app)

[S] Each item is derived from the [O] moves above; the checklist form itself is synthesis.

**Home:** 1) Can Home's job be stated differently from every other tab? If not, merge/delete. 2) Is the user's state/next event in the first viewport? 3) Is there exactly one primary task entry? 4) Are favourites/history/repeat above the full catalogue? 5) Is promotion below usefulness?
**Weight:** 6) What is the single first-read element? 7) Which oversized element (hero/logo/wheel/card) funds the fix when shrunk? 8) Does any grid give everything equal weight? Break it: one featured + compact rest. 9) Is persistent chrome the lightest thing on screen? 10) Does background imagery serve the task (booking on hero, product as hero) or fight it (busy photo under text)?
**Settling:** 11) Header compact, profile/notifications top-right? 12) State strip high and compact, with "so what" attached? 13) Search directly under header/state? 14) Completion action pinned bottom? 15) Tab bar = top-frequency only; buried-loved feature promoted into any freed slot?
**Hierarchy:** 16) Only one navigation system? 17) Options grouped/ordered rather than equal? 18) Deciding number largest on each card, one quick action per card? 19) Settings hidden, comparisons surfaced? 20) Which screen are you explicitly *not* redesigning, and why?

## 9. Implementation notes (synthesis for Compose/Flutter builds)

- [S] Model Home as ordered slots (header → state → search → primary/favourites → sections → promo) with the state slot conditional (next trip/workout/reward only when present) — mirrors the conditional surfacing observed.
- [S] Encode weight in tokens: one `featured` card size, one `compact` list card; forbid a third size without a hierarchy reason. Hero height cap ≈ task actions must remain in first viewport.
- [S] Tab-bar destinations chosen by frequency + "buried-loved" test; profile/notifications default to header top-right to free a slot.
- [S] Every state tile ships with its "so what" (progress-to-goal, distance-to-reward, what balance buys) as a required field, not optional copy.
- [S] Booking/search forms: two primary fields first; optional legs/modes as add-on actions; secondary selectors in sheets.


---

# App-Redesign UI/UX Digest B — Hierarchy, Background vs. Elements, and Settling

## 0. Evidence base, labels, and limits

- **[O] Observed** = directly stated or shown in the fetched captions / media-understanding text.
- **[S] Synthesized** = a rule generalized from repeated observations; apply it as a design heuristic, not as a quoted fact.
- Corpus: 137 posts total (97 video, 22 carousel, 18 image). 44 captions mention a redesign. The deep evidence is narrower: 11 fully narrated redesign case studies, each presented twice (once as a detailed carousel caption, once as a walkthrough video — count these as **one** case each, not two independent proofs), plus ~7 additional redesign walkthroughs in the media-understanding slice (pet retail, restaurant, fitness-wearable companion, ticketing, social feed, messaging, fashion e-commerce) and a set of app-building advice videos. The remaining posts are agency/personal/business content with no UI evidence and were excluded from the rules below. [O]
- 9 of the 50 media-understanding items in this slice have empty narrative summaries; nothing was inferred from them. [O]
- These are **concept redesigns**, not shipped products: no conversion, retention, task-time, or usability-test data appears anywhere in the corpus. Every "better" claim is the designer's judgment. Treat the patterns as a strong critique method and a plausible layout system, not as validated outcomes. [O]
- Exact spacing, type sizes, corner radii, and color values are almost never stated in the text layer. This digest therefore specifies **relative** hierarchy (bigger/smaller, higher/lower, promoted/demoted) and does not invent pixel values. [O]
- Recurring vocabulary in the detailed captions is itself diagnostic: "competing for attention," "nothing tells you where to look first," "same visual weight," "buried," "several screens deep," "room to breathe," "still [brand]. Just with a much clearer direction." The whole method is built on those five complaints. [O]

---

## 1. The redesign method (the repeatable procedure)

### 1.1 Start from brand truth, not from a blank canvas
- [O] Every case opens by naming what the brand already is in the physical/editorial world (minimal-editorial fashion, teal-and-yellow gym interiors, a name handwritten on a coffee cup, premium navy airline, film-first personality) and then accuses the app of not feeling like that.
- [S] **Rule: write the one-sentence brand truth first ("what does walking in / holding the product feel like?"), then audit every screen against it.** The redesign target is "same brand, clearer direction," never a new identity. If a proposed screen could belong to any competitor, it fails this step.
- [O] Corollary, repeated verbatim in spirit: keep the existing visual language; reorganize the experience around it. One case explicitly keeps a frosted-glass treatment because it already worked; another keeps a splash screen untouched because "there's actually nothing wrong with it."

### 1.2 Diagnose with the equal-weight test
- [O] The single most repeated diagnosis: everything on the screen has the same visual weight, so nothing tells the user where to look first. Instances: four login options at identical hierarchy; a menu of large white cards all equally important; every clothing category and fabric-technology range in one undifferentiated grid; two rows of sideways-scrolling services with wallet/balance items mixed in among them; deal tiles competing with each other.
- [S] **Rule: screenshot the screen, squint/blur it, and ask "what is the one thing this screen wants?" If three or more elements answer at the same volume, the screen has no hierarchy — fix by demotion before addition.** Demote by shrinking, moving down, grouping, or removing; promote exactly one primary action/status.
- [S] Secondary diagnosis questions, in the order the cases ask them:
  1. Is the most frequent job visible without scrolling or tapping? (restaurants below the fold behind filters; favourites buried in Profile; battery level easy to miss)
  2. Do two elements do the same job? (Home vs. Browse overlapping; two navigation systems on one Order screen; header Basket duplicating tab-bar Basket)
  3. Is a screen doing a different job than its name? (a "Search" tab that behaves like Home → rename it Home and add a real Search)
  4. Does decoration occupy the space the job needs? (oversized logo, tall hero, giant car graphic pushing controls down)
  5. Is personal/state information absent where it would decide the next tap? (next flight, reward available, gym busyness, parked location)

### 1.3 The three-screen scope
- [O] Almost every case redesigns exactly three surfaces: **Home + one core task screen + one structure screen** (menu / search / bookings / pass / climate). Screens that already work are explicitly left alone ("didn't need a complete overhaul," "no point redesigning it for the sake of it") with only hierarchy cleanup.
- [S] **Rule: scope a redesign pass to Home, the money task, and the navigation structure. Explicitly list what you are NOT changing and why** — restraint is presented as a quality signal, and it protects learned user behavior.

### 1.4 The five moves (applied in this order)
1. **Remove / demote** — oversized logo, redundant tab, duplicate basket icon, return/one-way/multi-city pre-choice, promo above content. [O] "Sometimes better UX is about removing things rather than adding them."
2. **Group** — long flat lists become named sections (Travel / Offers & Rewards / Support / Legal; services vs. wallet; created vs. cloned vs. discover lists). [O]
3. **Promote the personal** — favourites, recents, previous orders, next booking, progress, reward state move up to Home or to the top of their screen. [O]
4. **Give the core content the space** — map gets bigger, products appear sooner, campaign photo becomes full-bleed, film posters get ratings + quick actions inline. [O]
5. **Add exactly one signature feature** only if it removes a real decision burden (a guided group-order builder; a handwritten-name welcome). Novelty is rationed: one per redesign, always framed as effort removal, never as decoration. [O]/[S]

### 1.5 Presentation format (useful for design reviews)
- [O] Each case is narrated as: brand truth → screen-by-screen complaint in plain language → the change → a one-line summary of the form "A clearer Home, a bigger map, restaurants sooner." Before/after is always paired; the complaint is always about the user's first seconds ("the moment you open it," "you have to scroll before you see anywhere to order from").
- [S] **Rule: justify every change with a first-seconds user sentence, not an aesthetic adjective.** "Cleaner" is banned unless followed by what became findable.

---

## 2. Background vs. text and elements (the deepest recurring theme)

### 2.1 The hero/background is a budget, not a billboard
Two opposite corrections recur, and the choice depends on whether imagery *is* the product:

- **Shrink the hero when it pushes the job down.** [O] Airline home: tall hero reduced in height, everything brought up, primary actions (book / add trip) given clear hierarchy above the fold; hero converted into a rotating destination feature lower in the stack. Second airline: hero becomes a rotating banner; destination search, check-in, and flight status get faster access; promotional loyalty block removed. Clothing home: busy hero simplified, headline enlarged, hero turned into a carousel with one clear "Shop Collection" CTA. EV climate screen: car graphic reduced slightly so controls rise and target temperature becomes prominent. Ride-hailing: header shrunk so the **map** — the real background of that task — does most of the work.
- **Enlarge the imagery when imagery is the product.** [O] Editorial fashion home: oversized centered logo deleted entirely, campaign photograph enlarged to fill the screen, collection name + season set over it, one CTA ("Shop the Collection"), quick routes (New In / Trending / Special Prices) as small text links. Rationale stated plainly: "We already know we're in the app" — the logo was spending the best space re-announcing context the user already has.
- [S] **Decision rule: ask "does this image help the user choose, or only help the brand be recognized?"** Recognition-only imagery gets shrunk, rotated, or deleted; choice-bearing imagery (product, destination, food, film poster, map, the car itself) gets the space. A logo never earns hero space inside its own app.
- [S] Hero height test: after the hero, the primary action and at least the first row of real content must be visible without scrolling. If the hero alone fills the first viewport and the product is fashion/food/travel imagery, that is acceptable only with a CTA + escape routes overlaid; if the hero is brand decoration, it is a defect.

### 2.2 Text over imagery: simplify the photo, enlarge the words
- [O] The clothing case pairs "simplified the hero photography" with "made the headline much easier to read" — both moves together, never one alone. The fashion case sets a short collection title over a full-bleed photo with generous empty area in the shot. The train login replaces a flat brand-green field with destination photography that "could gently change over time," with the welcome headline and sign-in benefit set over/above it and provider buttons given their recognizable treatments.
- [S] **Rules for text-on-image:**
  1. Choose/crop imagery with a quiet zone (sky, wall, negative space) where the text will sit; if the photo is busy everywhere, it cannot carry text — put text on a solid band instead.
  2. Shorten the headline before shrinking it; one line, large, is the observed pattern ("Where to next?", collection name, "Welcome aboard").
  3. One CTA per hero; secondary routes become small text links, not competing buttons.
  4. Keep a scrim/gradient or solid panel option for legibility across rotating images — rotation multiplies the legibility risk, so the text treatment must survive the worst frame, not the best. [S]
- [O] Question-headlines are the house style for task entry: "Where to next?", "Where are you going?", "How many hungry people?" The background/header asks the user's question back to them instead of naming the feature.

### 2.3 Brand color as background field, used in doses
- [O] Gym app: the physical brand (teal, yellow, bold type, geometric graphics) is brought *into* the app because the app felt muted — personalized greeting in signage-style typography, brand color in header/cards. Airline menu/booking: "leaned further into navy" / "brought more navy in to give character" on structure screens that were flat white card lists. Train app: header switched to the brand's darker navy for contrast; login's flat green field replaced because it was "very green" yet off-brand in feel. Restaurant redesign: full saturated color fields per state — yellow for table-number entry, green for menu, red for delivery tracking. EV app: background darkened at the end "for contrast" behind the car/creations.
- [S] **Rules:**
  1. **Structure screens (menu, login, booking form, pass) can carry the brand color field** — they have little content imagery, so color supplies identity and separates sections. Content screens (product grid, menu list, feed) stay neutral so photography/food/posters supply the color.
  2. A flat brand-color background with white cards is the specific anti-pattern called out twice (white card menu, green login): if the field is colored, vary card treatment/grouping so hierarchy survives; if cards are white and equal, the color field is decoration, not hierarchy.
  3. Color-as-state (yellow = act now, green = browse, red = track) lets the background itself communicate which mode the user is in before they read a word. Reserve full-field color for mode changes, not for every screen, or it stops signaling. [S]
  4. Darkening the background is a contrast tool for foreground objects (car, product, ticket), applied last, after layout — background luminance serves foreground legibility, not mood alone. [O]/[S]

### 2.4 Real photography replaces illustration for categories
- [O] Marketplace home: category illustrations replaced with "real product compositions." Film app: streaming services shown with their recognisable logos instead of text rows. Gym bookings: "stronger imagery" added so classes are easier and more appealing to browse. Pet retail: category tiles carry product counts (e.g., "Cat — 3,421 products") under species photography.
- [S] **Rule: when a tile represents purchasable/browsable content, show the content (photo/logo/poster), not an icon or illustration of it.** Icons are for actions; photos are for inventory. Add a quantity/scale cue (count, rating, price-from) on the tile so the image also informs.
- [O] Counterpoint: the top 4 categories get large photo treatment on Home; everything else goes to a separate "All categories" list screen. Photo treatment is a hierarchy privilege for the few, not a uniform grid for the many — uniform photo grids recreate the equal-weight problem in prettier form. [S]

### 2.5 Glass / translucency as the element layer over content
- [O] A whole sub-series restyles familiar apps in a "liquid glass" treatment: translucent, frosted, rounded elements with soft shadows floating over content — dark glass over event imagery with favourites/recommendations; glossy glass over a social feed/profile with story rings and popular-profile cards on a pink-purple gradient backdrop; light-green frosted glass over chat lists and onboarding. Separately, the pizza redesign *keeps* an existing frosted-glass bottom bar while moving Basket into it.
- [S] **Rules inferred for glass layers:**
  1. Glass is for the **chrome layer** (tab bar, floating actions, ticket card, chat bubbles' containers) that must float over scrolling imagery without hiding it; content itself stays opaque and readable.
  2. Glass needs a colorful or photographic backdrop to read as glass; over flat white it reads as gray blur. The observed pairings are always glass-over-photo or glass-over-gradient.
  3. Text on glass inherits the text-over-image rules (§2.2) with extra risk: blur reduces contrast unpredictably as content scrolls beneath, so keep glass text short, large, and high-contrast, and never put body copy or prices on glass. [S]
  4. These are style explorations with no usability evidence in the corpus; adopt for chrome, not as a whole-app skin, until tested. [O]

### 2.6 Background personalization: the screen knows who/where/when
- [O] Greeting + name in brand handwriting style; nearest store with distance and closing time under the name; gym name + live busyness ("Moderately busy right now"); parked location and charge % over the car image; delivery shown as a full street address instead of a postcode ("better recognizability"); pickup location pinned on the map; home greeting by time of day.
- [S] **Rule: the top background zone answers "where am I, what is my state, what is next" in human terms (street address, store name, gate, busyness) — never in system terms (postcode, account number, generic "Home").** Recognizability beats precision in headers; precision belongs one tap deeper.

---

## 3. Settling: where elements are placed and why

"Settling" here = the final resting position of each element type, and the reasoning repeated across cases.

### 3.1 The vertical stack (top → bottom) that recurs
1. **Identity/context strip** — greeting/name, location, membership tier, or the question headline. Small, top, never competing. [O]
2. **State/status card** — the one number or fact that decides the next action: battery %, reward available, star balance with progress, gym goal/streak metrics, next flight, upcoming class, watchlist. [O]
3. **Primary action(s)** — one dominant button/card, optionally one secondary beneath it (Book a flight over Add an existing trip; Find flights; Shop the Collection). [O]
4. **Personal shortcuts** — favourites, recents, order-again, previous activities, recently used features. [O]
5. **Discovery content** — featured/rotating banner, recommended, popular, curated-for-you. Promotions settle **here or lower**, never above personal/state content. [O] (promo explicitly moved down so restaurants appear sooner; loyalty promo removed from airline home)
6. **Everything else** — full category list, legal, settings: grouped, lower, or one screen deeper behind "See all." [O]

[S] **Stack rule: personal state → personal shortcuts → discovery → promotion → exhaustive lists.** Any screen where promotion sits above the user's own state/shortcuts is flagged in these cases as broken.

### 3.2 Bottom zone: persistent, thumb-reachable, rationed
- [O] Basket moved **into** the bottom navigation; checkout becomes a persistent bottom bar showing item count + total; "List item" kept permanently accessible at the bottom of the sell flow; gym Pass raised/centered in navigation because it is used at the door, under time pressure; a prominent center "+" for logging a film; profile icon moved to bottom-right in one case.
- [S] **Rules:**
  1. The bottom bar holds destinations the user needs **mid-task with one thumb**: basket/checkout, pass/QR, log/create, favourites. If an element is needed at a physical moment (gym door, checkout, boarding), it earns bottom/center placement.
  2. Center position = the single most frequent or most time-critical action, visually raised/emphasized (Pass, "+"). Only one center hero per app.
  3. Persistent CTA bars carry state (items + total, "4 spaces left," countdown) so the button also informs; a bare "Checkout" wastes the most-seen strip on screen. [O]/[S]
  4. **Contested point, recorded honestly:** moving notifications/profile to the top-right was criticized by viewers for harming thumb accessibility, and the designer defended it on thumb-distance grounds for *infrequent* actions. [O] Synthesized settlement: frequent actions settle bottom; infrequent identity/notification actions may settle top-right **only if** the bottom bar is full of higher-frequency destinations — and this trade-off should be tested, since the corpus contains the objection but no resolution data. [S]

### 3.3 Tab bar surgery
- [O] Repeated moves: delete the tab that duplicates another (Browse absorbed into Home → Favourites takes its slot); rename the tab that lies about its job (Search-that-is-Home → Home, plus a real Search); remove top tab rows that fragment one experience (four content tabs removed so the feed becomes one rich scroll); simplify to four text-label tabs in an editorial brand (Home / Menu / Search / Bag) with account demoted to a top-right icon; shrink oversized tab icons "for better balance."
- [S] **Rules:**
  1. Every tab must have a job no other tab does; overlap means merge and give the slot to the most-buried frequent destination (favourites, basket, pass).
  2. Tab labels must match behavior; a mislabeled tab is a hierarchy bug, not a naming preference.
  3. Text-only tabs are viable when the brand is typographic/editorial and labels are short and unambiguous; icon+label remains the default elsewhere. [O]/[S]
  4. Fragmenting one feed into top tabs hides content; a single scroll with section headers + horizontal rails settles better for discovery. [O]

### 3.4 Cards, rails, and grids: settling by content type
- [O] Horizontal rails for: favourites, previous orders, created/cloned lists, featured products, popular journeys (shortened cards). Two-row cap on a poster rail, with rating/view-count/quick-action on each tile. Compact grid for secondary menu categories after the hero category. Accordion for deep category trees, popular categories surfaced first, top categories pre-expanded. Weekly date selector strip above class lists; upcoming bookings first, past bookings naturally underneath.
- [S] **Settlement rules:**
  1. **Rails = personal or ranked sets** the user scans sideways (favourites, recents, popular). Cap visible rows (two for posters) so one rail cannot eat the screen.
  2. **Grid = comparable inventory** (products, secondary categories) where uniform tiles aid comparison — but only after hierarchy has separated featured from the rest.
  3. **Accordion = deep taxonomy** (fashion menu, subcategories): show the trunk, expand one branch at a time, pre-open the most popular branch.
  4. **List = time-ordered or exhaustive** content (bookings upcoming→past, all categories, menu groups) with section headers doing the hierarchy work.
  5. Put the **quick action on the tile** (watchlist +, reorder, book, redeem) so the common verb never requires opening the detail screen. [O]

### 3.5 Forms settle as one focused card, decisions deferred
- [O] Flight/train booking: route + dates + passengers separated into distinct sections inside one journey card; return date optional/addable instead of a Return/One-way/Multi-city pre-choice; open-return option appears only when needed; passenger picker is a sheet, and its result ("2 Adults, 1 Child") settles visibly on the main form; flexible-dates toggle inline. Sell flow: compact photo uploader with multiple slots visible from the start, simplified initial form, Save draft, persistent bottom CTA — "less like filling out a long form." Group-order wizard: one question per screen, quick-pick chips, plain-language helper text under each question, budget as preset chips + slider values, then a narrated loading state ("Matching pizzas to your crew… Finding the best sides… Checking the tastiest deals…"), then an editable result with swap/size/quantity controls before add-to-basket.
- [S] **Form rules:**
  1. Ask the two things that matter most first (from/to, how many people); everything else is secondary, optional, or revealed on demand. **Never force a mode choice (return vs. one-way) before the user has expressed the underlying need** — model it as an optional field instead.
  2. One question per screen for preference-gathering; one card with sections for known-data entry (route/dates/passengers). Chips/quick-picks beat keyboards wherever the answer set is small.
  3. Every helper line explains *why* or *what happens* in plain words ("Anyone who isn't veggie or vegan counts as a meat eater, so it always adds up").
  4. If the system computes a recommendation, narrate the computation in user terms during loading, show the reasoning summary on the result ("7 people · 3 meat · 3 veggie · 1 vegan · feeds about 12"), and make the result editable before commitment. Trust = visible inputs + editable output. [O]/[S]
  5. Draft-saving and persistent CTA settle the anxiety of long creation flows; progress must never be hostage to completing the form. [O]

### 3.6 Progressive disclosure: essentials front, controls behind one tap
- [O] Charging screen stripped to status + one-tap stop; limit/current/port-unlock behind "Charging controls." Climate modes reorganized so actions feel deliberate. Menu accordion; "See all" for full categories; expandable dining/entertainment cards that open to menus/movie lists; trip card expands to gate, boarding time, baggage tracker, terminal maps, help.
- [S] **Rule: the first layer shows status + the one urgent action; adjustment controls settle one tap deeper behind a clearly named expander.** If a control is used weekly, it does not belong on the daily screen. Conversely, status the user checks daily (battery, reward, progress, next booking) must never be behind a tap.

### 3.7 State-aware settling (the screen rearranges itself)
- [O] Home shows next-flight card **when a trip exists**, destination inspiration when it doesn't. Low battery (12%) adds a "Find a charger" button that isn't there at 78%. Reward-available banner appears when a free drink is redeemable. Gym busyness and next workout surface contextually. Boarding-pass button sits directly on today's trip card.
- [S] **Rule: design Home as a state machine, not a fixed layout.** Enumerate the user's states (has booking / none; reward ready / not; low battery / fine; at venue / away) and let the top card swap per state. Empty-state space is reallocated to inspiration/discovery, never left as a blank or a generic promo.

---

## 4. Hierarchy rules (consolidated)

1. [S] **One primary per screen.** If two elements shout, demote one by size, position, color, or removal — the cases never solve competition by adding a third element.
2. [O] **Equal weight = no hierarchy.** Identical cards/buttons/tiles are the named defect in login, menu, category grid, and service rows. Differentiate by at least two of: size, position, color field, imagery, typography.
3. [O] **Group before you style.** Flat lists become named sections first (Travel/Offers/Support/Legal; services vs. wallet; browse-by vs. discover); styling a flat list only makes a prettier flat list.
4. [O] **Two-level navigation maximum on a task screen:** main categories across the top, one secondary row to narrow (favourites/drinks/food + hot/iced/…). Two *competing* systems at the same level is the defect; two *nested* levels is the fix.
5. [O] **Search settles by intent:** dedicated tab + prominent field when search is a primary job (film discovery, journey search, menu search added where absent); removed from the header when it is oversized and crowding a browse-first home, with search given its own structured screen (search + scan, featured categories, all categories, technology ranges last). The contradiction is intentional: search prominence follows how users actually start the task. [S]
6. [O] **Filter/Sort are the only controls that survive on a strong category page** — category name made much clearer, products given breathing room, redundant basket/header actions stripped so products appear sooner. Controls settle in one row; everything else was competing with the inventory.
7. [O] **Numbers settle on tiles:** ratings, view counts, spaces left, calories, price-from, product counts, progress fractions (3/5, 85/100, 600/2,500). A tile without its deciding number forces a tap to compare.
8. [O] **Labels on icon actions** where the action is consequential or infrequent (quick actions labelled + editable/reorderable in the EV case); unlabeled icons only for universally learned verbs.
9. [S] **Promotion settles last.** Deals become one featured carousel instead of many competing tiles; promos move below content; upsells (personal training) may use leftover space only on high-frequency utility screens (pass screen) and only after the primary job is unmistakable.
10. [O] **Personalization is hierarchy:** favourites/recents/recommendations based on history ("Because you ordered…") outrank generic featured content; generic content outranks promotion.

---

## 5. Domain patterns

### Travel / transport booking
- [O] Home = greeting + question search ("Where to next?") + check-in/status shortcuts + travel updates (disruption info renamed from vague "Important Information") + featured fares tightened + next-trip card when booked.
- [O] Booking form = one card, from/to first, optional return, passengers secondary in a sheet, result visible on form, one clear find-flights CTA; brand navy field for character.
- [O] Trip management settles as upcoming/past split, boarding pass on the card, detail view with gate/boarding/seats + for-this-trip actions (manage, baggage, terminal map, help). The app becomes a journey companion, not only a booking funnel.
- [O] Ride-hailing: map is the background and gets the space; pickup location + recent/favourite destinations settle on/near the map; super-app home separates wallet/balance from services, adds favourites + previous activity; food tab puts cuisines under search, favourites into filters, restaurants above the fold, promo demoted.
- [S] Watch-out recorded in comments: removing multi-city was questioned — optional-field modeling must not delete a real use case; keep an escape hatch ("multi-city" as an add-leg action) rather than a pre-choice tab. [O]/[S]

### Food ordering / QSR
- [O] Home = address in human form, one featured deal carousel (not competing tiles), order-again with full previous order summarized + one-tap reorder, signature guided feature as a bold color card, basket in bottom nav.
- [O] Coffee: name-on-cup personalization carried into digital (handwritten welcome animation after an untouched splash), nearest store, rewards progress + redeem banner, order-again, curated-from-history; order screen two-level nav, previous orders surfaced, persistent checkout bar with count + total, quick-add + favourites.
- [O] Restaurant: saturated color-field per mode, menu cards with calories + price-from, table-number entry as a single huge input, delivery tracking with ETA window, rider identity + call action on the tracking screen.
- [S] Pattern: **repeat order is the primary job** in QSR — previous order, favourites, and rewards settle above exploration; exploration (featured/seasonal) settles below them.

### Fashion / marketplace / retail
- [O] Editorial: full-bleed campaign, logo deleted, collection title + CTA over photo, text-link quick routes, four text tabs, accordion menu with search, category page = clear title + Filter/Sort only + breathing room.
- [O] Basics retail: simplified hero + bigger headline + carousel + CTA, category hierarchy (featured large, rest in list), structured search screen, product grid cleaned, membership card with add-to-wallet for in-store use.
- [O] Marketplace: merge overlapping Home/Browse, top-4 categories as real product compositions, see-all for the rest, favourites promoted to tab bar, subcategory accordion, compact sell flow with multi-photo slots, draft, persistent CTA.
- [O] Pet retail: onboarding framed as a club for the pet, profile keyed to the animal ("Shop for" species tiles with product counts), featured offers below categories, top-categories + top-products per species.
- [S] Pattern: **inventory imagery is the interface**; chrome (search bars, headers, filter rows) shrinks until products appear in the first viewport. Membership/loyalty settles as a wallet-ready card, not a buried profile page.

### Fitness / health / wearable
- [O] Gym: physical-brand typography/color imported, greeting + location + busyness, progress metrics as three cards at top (goal, milestone, streak), recommended classes up, next planned workout on Home, activity week strip, pass centered in nav, bookings = date strip + classes/my-bookings + spaces-left on each row, QR/PIN pass screen with PIN raised and a subtle upsell in leftover space.
- [O] Wearable companion: dark theme, at-a-glance metric cards (heart rate, body battery, distance), route map card, challenges — before/after framing around navigation difficulty.
- [S] Pattern: **progress and the next session are the home screen**; booking/discovery second; access credential (pass/QR) is a bottom-center, one-thumb, door-moment element. Streaks/milestones are hierarchy, not gamification garnish — they settle in the status zone (§3.1).

### EV / connected device
- [O] Battery % + parked location promoted over the car image; labelled, editable, reorderable quick actions; long feature list condensed into one scannable section; recents + creations previews use freed space; charging = status + stop now, controls expandable; low-battery state injects find-a-charger; climate = smaller car graphic, controls up, target temperature dominant, modes deliberate; background darkened for contrast.
- [S] Pattern: **status first, control second, configuration last** — and let device state (charging, low battery) re-settle the screen (§3.7).

### Media / social / discovery
- [O] Film: remove fragmenting top tabs, one rich scroll (popular capped at two rows with rating/views/quick-watchlist, friends' activity, reviews, lists you'll love, journal, store), search rebuilt as sections (service logos, browse-by shortcut grid, discover), lists screen = watchlist top, created/cloned rails, then discovery.
- [O] Ticketing/social/messaging glass studies: favourites and recommendations as rails over imagery, ticket detail as a glass card with section/row/seat + barcode dominant, favourites organized by performers/teams/venues; story rings + popular-profile cards; chat list + onboarding in frosted glass.
- [S] Pattern: discovery screens settle as **sectioned scroll with rails**, each section named by user intent (popular, friends, discover, yours); search is a structured browse surface, not an empty field with a long list under it.

---

## 6. Motion and micro-interaction (thin evidence — flagged)

- [O] Observed: handwritten name-write welcome transitioning into Home; hero photography that "gently changes over time"; rotating hero/banner carousels; animated mockup walkthroughs of redesigned flows; narrated loading sequence for a computed recommendation.
- [S] Rules that can be safely drawn: (1) one signature motion tied to brand ritual (name-writing) beats generic transitions; (2) ambient motion (slow photo change, rotation) belongs to background/hero zones only and must never move text or CTAs; (3) loading states for computed results should narrate steps in user language; (4) carousel rotation must pause on interaction and never be the only place a primary action lives.
- [O] No durations, easings, or gesture specs appear in the corpus. Do not cite this digest for motion values.

## 7. Product/process rules riding along with the UI work

- [O] MVP discipline: list all features, categorize must/should/could/won't, build only must-haves, cut anything that doesn't solve the core problem.
- [O] Idea→product mapping order: splash/tone → onboarding (capture preferences, earn trust) → home as "control centre" that must feel instantly usable → full happy path first tap to successful outcome → only then other flows.
- [O] Success formula: solve a painful real problem; deliver the aha moment fast without hoops; build habit via streaks/reminders/progress; launch small and refine from behavior data; include something talkable for organic growth. Copying a working app and fixing its weaknesses for an underserved niche beats a "super unique" idea.
- [O] AI design tools verdict: prompt-to-UI generators are "great for wireframes and getting the idea out of your head," not polished design; outputs needed correction (wrong name, missing image). Wireframe tools that turn sketches/descriptions into flows are endorsed for validation speed.
- [O] Store screenshots are treated as UI: poor screenshots prevent downloads; use template/mockup generators and judge the screenshot as the first screen of the product.
- [S] Combined with §1: **validate → happy path → home as control centre → hierarchy pass → one signature feature.** The redesign cases are what the hierarchy pass looks like when done screen by screen.

## 8. Anti-pattern catalog (each observed as a complaint)

1. Everything the same weight — no first thing to look at. [O]
2. Hero/logo spending the first viewport while actions sit below the fold. [O]
3. Promotion above personal state, shortcuts, or the actual inventory. [O]
4. Filters/categories shown with zero results visible. [O]
5. Two navigation systems competing on one screen; two tabs doing one job. [O]
6. Favourites/basket/pass buried in Profile or behind menus. [O]
7. Mode pre-choices (return/one-way/multi-city) before the user starts. [O]
8. Long flat lists (menu, browse-by, feature list) with no grouping. [O]
9. Category illustrations where product photography should be. [O]
10. Flat brand-color field + equal white cards (color without hierarchy). [O]
11. Minimal-but-directionless home: whitespace with no CTA, no context, no next step. [O]
12. System language in headers (postcode, account IDs) instead of human recognizability. [O]
13. Controls for rare adjustments occupying the daily status screen. [O]
14. Login options at identical hierarchy, including niche options (business login) beside mainstream ones. [O]
15. Redesigning screens that already work, for the sake of it. [O]

## 9. Audit checklist (apply to any screen in ~5 minutes)

- [ ] Brand truth in one sentence; does this screen feel like it? (§1.1)
- [ ] Squint test: exactly one primary element? (§1.2)
- [ ] Primary job completable/visible without scrolling? (§1.2)
- [ ] Hero: choice-bearing or recognition-only? Sized accordingly? (§2.1)
- [ ] Text over image: quiet zone, short headline, one CTA, survives worst rotating frame? (§2.2)
- [ ] Color field: structure screen or content screen? Hierarchy survives on it? (§2.3)
- [ ] Tiles show real content + deciding number + quick action? (§2.4, §4.7)
- [ ] Stack order: state → shortcuts → discovery → promotion → exhaustive? (§3.1)
- [ ] Bottom zone: mid-task/door-moment actions only; one center hero; CTA bar carries state? (§3.2)
- [ ] Every tab has a unique, honestly named job? (§3.3)
- [ ] Rails capped, grid only for comparable inventory, accordion for deep taxonomy? (§3.4)
- [ ] Form: two key fields first, mode choices modeled as optional fields, chips over keyboards, helper text explains why? (§3.5)
- [ ] Rare controls one tap deep; daily status never behind a tap? (§3.6)
- [ ] Home re-settles per user state (booked/none, reward ready, low battery)? (§3.7)
- [ ] What was deliberately NOT changed, and why? (§1.3)

## 10. Gaps and cautions for the skill

- [O] No accessibility evidence: contrast ratios, touch-target sizes, dynamic type, and screen-reader order are never discussed; one viewer critique raised tab-bar size/accessibility and thumb reach, unresolved in-corpus. Pair this digest with platform HIG/Material/WCAG values before shipping rules.
- [O] No exact metrics: spacing, type scale, radius, and color values are absent from the text layer; relative hierarchy only.
- [O] Concept-only validation: popularity of the posts is not usability evidence; several moves (deleting multi-city, top-right profile, text-only tabs, full-field color, glass skins) are contested or untested and are marked as such above.
- [S] Strongest transferable core, in order: equal-weight diagnosis → remove/group/promote-personal → stack order (§3.1) → hero budget (§2.1) → state-aware home (§3.7) → form decision-deferral (§3.5). Weakest/most speculative: glass treatments and color-field modes — use as chrome/state accents, not system-wide skins, until tested.


---
