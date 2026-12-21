# Fashion variant picker — product detail redesign (deep reference)

Guide only. Source: one 8-slide before/after carousel studied 2026-12-21 via caption + media-understanding. [P] = observed in source, [S] = synthesis applying this skill's verified tokens/rules. No thumbnail/frame was exposed by the media surfaces, so anatomy below is reconstructed from caption + narrative, not frame-measured. Do not claim screenshot proof for this pattern.

## The core lesson [P]

A product page already *knows* its stock state; the junior version hid it. Before: XS and XXL sold out, M had 2 left, XL had 1 — stated only in a 9px grey line under six size boxes that all looked identical. After: stock lives **on each size**. General rule: decision-critical state belongs on the control it affects, at the moment of choice — never in a footnote the user must map back onto identical-looking options.

Test: cover everything except the picker. Can the user still answer "is my size available, and how urgent is it?" If not, state is hidden.

## Product detail page anatomy [P structure, S specs]

Order top → bottom:
1. Product image (model wearing item, consistent across states — image does not change when variant changes unless color changes [S]).
2. Name + price on **one clean line** [P]: name left (18px semibold), price right (18px semibold, tabular). Fabric + care directly under it, 13–14px muted, one or two lines max [P]. Name/price are the two facts every shopper checks first; splitting them across the page forces eye travel.
3. Color selector: color **named in text** ("Color: Camel") + swatch row, picked swatch ringed [P].
4. Size selector: label row ("Size" + size-guide link right [S]) + size cards carrying stock state [P].
5. Sticky bottom bar: heart (wishlist) + Add to Bag [P]. Nothing else competes.

Hierarchy rule: one line = one decision. Name/price line, color line, size block, action bar. Meta (fabric/care/shipping/returns) is quiet secondary, never same weight as name/price.

## Size / variant picker states (the heart of this reference)

Each size is a card/chip, minimum 48px tall, ≥8px gap, label 14–16px semibold centered [S, tokens]. State is encoded by **text + treatment**, never color alone:

| State | Treatment [P core, S values] | Text on control | Tappable? |
|---|---|---|---|
| Available | surface bg, 1px border 8% ink, ink label | size only ("S", "L") | yes |
| Low stock | same card, orange/amber stock line under size inside card | "Only 2 left" 11–12px semibold | yes |
| Sold out | greyed: muted bg, muted label, reduced opacity | "Sold out" 11–12px muted under size | no (see below) |
| Selected | dark ring: 2px ink border (or filled dark chip, white label), check optional | size (+ stock line if low) | yes (re-tap = no-op) |
| Selected + low | dark ring AND orange stock line both visible | "M / Only 2 left" | yes |
| Disabled (other reason) | greyed like sold out but reason differs | reason text if space allows | no |

Rules:
- **Stock on the control** [P]: "Only X left" sits inside/under its own size, not in a shared caption. The user reads size+availability as one unit.
- **Sold out stays visible** [P/S]: never remove sold-out sizes from the row. Removing them breaks the size scale (user can't tell if their size exists), shifts layout, and loses the "notify me" opportunity. Grey + label it.
- **Low-stock threshold** [S]: show "Only X left" only when true and X ≤ ~3–5. Showing it on every size, or with invented numbers, is fake scarcity — banned by this skill's ethics line. Real count or no count.
- **Selected ring is dark/ink, not accent** [P]: selection ring in near-black reads as "chosen" without spending the accent color; accent stays reserved for the primary CTA. Ring = 2px, offset 0, radius = card radius (nested rule).
- **Card height grows to fit two lines** (size + stock) [P implied]: all cards in the row equal height so the row doesn't rag; available sizes simply have empty second line or centered single line — fixed geometry, swapping content (settling rule).
- **Six sizes, one row or wrap 3+3** [S]: keep scale order XS→XXL always, never sort by availability. Wrap, don't horizontal-scroll-hide sizes (hidden sizes = hidden stock).
- **Price can vary by variant** [S]: if size/color changes price, price in name line updates in place (count/swap 150ms) and CTA label carries it ("Add to Bag • $189").

## Accessibility — never color-only

- Sold out = grey **+ "Sold out" text** [P]; low = orange **+ "Only 2 left" text** [P]; selected = ring **+** (filled/radio semantics). Remove color entirely (grayscale test): all four states must still be distinguishable.
- Orange stock text on white must pass ≥4.5:1 at 11–12px — most brand oranges fail; darken until it passes (run scripts/contrast.py). If it cannot pass at that size, bump to 13px semibold and/or darken; never ship 3:1 small text.
- Semantics [S]: picker = radio group (`radiogroup` / `inMutuallyExclusiveGroup`), each option label = "Size M, only 2 left" / "Size XS, sold out, unavailable"; selected state announced; sold-out options focusable-but-disabled or skipped with reason — pick one, be consistent; focus ring ≥2px, never clipped by card overflow.
- Tap targets ≥44, designed 48; stock line inside the target, not a separate small tap area.
- 200% text: cards wrap/grow, stock text never truncates to "Only 2…".

## Color swatches [P + S]

- **Name the color in text** [P]: "Color: Camel" above/beside swatches. Swatch alone fails colorblind users, screen readers, and anyone choosing between similar neutrals. Name updates on selection.
- Picked swatch = ring [P]: 2px ink ring with 2px surface gap (ring offset), so ring reads on light and dark swatches alike. Swatch ≥32px visual, ≥44px target (padding), circle or radius-12 rounded square, 1px border on light colors so white/cream swatches don't vanish on white bg [S].
- Sold-out color = swatch greyed + diagonal strike or "Sold out" in name line when selected-for-viewing [S]; still tappable to view image if design allows, but Add to Bag then must explain, not silently fail.
- Changing color updates image + name together (150–200ms crossfade [S]); size stock re-evaluates per color — stock is per-variant (color×size), and picker must reflect the combination, not size alone.

## Sticky CTA bar [P + S]

- One bar ends the page [P]: heart icon button (48×48, outline → filled + burst on save) + Add to Bag primary filling remaining width, 52–56 tall (commerce CTA exception, same as paywall), safe-area padding, surface bg + top hairline, content scrolls under it with bottom padding so nothing hides behind bar.
- **No size selected yet** [S]: Add to Bag tap must not dead-end. Either (a) button label states the missing step ("Select a size") and tap scrolls to picker + shakes/highlights it once, or (b) button enabled, tap opens size sheet. Never a grey disabled button with no explanation.
- **Selected size sold out after selection** (stock changed) [S]: bar label/state explains ("M sold out — pick another size"), picker updates, selection clears with announcement.
- Added feedback = morph in place [S, settling system]: "Add to Bag" → "Added ✓" 200ms + bag count badge increments; no navigation away to confirm. Undo/view-bag affordance in toast if needed.
- Wishlist heart is secondary: outline style, never filled-accent competing with CTA; state persists and is announced ("Saved to wishlist").

## Stock honesty (ethics + trust)

- Counts must be real, current, per-variant. "Only 2 left" when warehouse has 200 = dark pattern; also destroys trust when user returns tomorrow to same "2 left".
- If exact count is not knowable, use honest bands ("Low stock" / "In stock") or nothing — never invent precision.
- Sold out + demand capture: "Notify me" on sold-out size (bell) converts dead end into retention; one tap, confirm in place.
- Urgency copy rationed: low-stock line is information, not alarm — no countdown timers, no red flashing, orange text only.

## Before/after redesign method [P format, S method]

The carousel format itself is a reusable audit method:
1. Screenshot current screen. List facts the system knows but UI hides (stock, price total, color name, delivery date…).
2. For each hidden fact, move it onto the control/line where the decision happens.
3. Componentize every part (source: both screens built with every part as a component [P]) — size card has named states (available/low/sold-out/selected), swatch has states, bar has states; redesign = state design, not one pretty screen.
4. Compare side-by-side same content: if after-version only moved/weighted information (no new content), the fix is hierarchy, and it will survive real data.
5. Junior-vs-fixed framing: the before version is not missing features, it's missing state visibility. Audit question for any screen: "What does the backend know that this screen makes the user guess?"

## Anti-patterns

- Identical-looking options with state in a 9px footnote [P before-state].
- Removing sold-out variants; sorting sizes by availability; scroll-hiding sizes.
- Color-only state (grey = sold out with no label; orange dot = low with no count).
- Fake scarcity counts, countdowns, "selling fast" on everything.
- Swatches without color names; selected swatch shown by size change only (layout shift).
- Disabled Add to Bag with no reason; size required but never prompted.
- Price separated from name; fabric/care louder than price.
- Heart, share, buy-now, add-to-bag all primary in one bar (one primary per view).

## Review checklist

- [ ] Cover test: picker alone answers availability + urgency per size
- [ ] Every state = text + treatment; grayscale-distinguishable
- [ ] Sold-out visible, greyed, labeled; scale order intact; equal card heights
- [ ] Low-stock count real, ≤ threshold, contrast ≥4.5:1 (contrast.py)
- [ ] Selected = 2px dark ring (+ semantics), accent saved for CTA
- [ ] Color named in text; swatch ring with offset; light swatches bordered
- [ ] Name+price one line; fabric/care quiet under it
- [ ] Sticky bar: heart + Add to Bag only; no-size tap prompts picker; added morphs in place
- [ ] Radio-group semantics with stock in labels; targets ≥44/48; 200% text survives
