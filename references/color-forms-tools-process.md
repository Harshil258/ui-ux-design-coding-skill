# UI/UX Rules Extract — Digest Part 2

Every concrete rule, numeric spec, do/don't, component pattern, animation pattern, and named tool found in the source digest. Each bullet = one rule. Social metadata, hashtags, music credits, and links omitted; tools are named in plain text only.

## Contents
- Repeated system vs one-off
- Spacing
- Typography
- Color / Dark Mode
- Buttons
- Cards
- Navigation
- Tables / Charts
- Forms & Controls
- Motion / Transitions / Scroll
- Loading
- Notifications
- Pagination
- Accessibility
- Process / AI Tools

> Dedupe note (hour 3): this is a raw digest of the original catalogue. Where it conflicts with SKILL.md tokens/platform specs (hour 2, official HIG/M3), SKILL.md wins. Repeated-system rules are consolidated in SKILL.md; this file keeps per-post evidence.

## Repeated system vs one-off

### Repeated systems (recurring formats / rules stated more than once)
- **60-30-10 colour rule** — stated in 4 separate entries (3 palette reels + 1 accent-colour reel), always: 60% main/background, 30% second (text/headings/product/navigation/surfaces), 10% one loud accent on the buttons/badges/chips you want clicked. This is the single most-repeated rule in the digest.
- **"N ways / N styles" component catalogues** — the dominant format: skeleton loaders (6), accordions (6), full-screen menus (8), delete animations (6), sliders (8), popovers (8), animated icons (8), typing animations (6). Pattern: enumerate variants, give each a one-line use case ("use X for Y"), no numeric specs.
- **"5 rules for the perfect X"** — form details (5), toggle (5), slider (5). These carry the digest's hard numbers (px, ms, pt).
- **Slider rules** — covered twice: 8 slider styles + 5 perfect-slider rules (live value bubble appears in both).
- **Secret-sites lists** — 4 entries, 3 sites each, inspiration/reference libraries (see Process/AI tools).
- **Figma plugin spotlights** — 3 entries (Color Palettes, Illustrations, Displace), name-only, no usage rules.
- **Relume AI workflow** — 2 entries, same pipeline: prompt → sitemap → wireframes → style guide → export to Figma/Webflow/React/HTML or publish via Figma Sites.
- **One primary action / name the action** — recurs across form (one button, "Create account" not "Submit"), delete dialog ("Delete account"/"Keep", not "Yes"/"No"), Amazon redesign (one accent, sticky CTA), 2009-app redesign (one primary button beats three competing ones).
- **Keep the user in context / show more in place** — popovers, accordions, push-back menu, undo snackbar, animate-the-gap-closing all serve this.
- **Micro-interaction confirms the tap** — animated icons, delete animations, toggle instant-apply, typing animations all framed as feedback that the action worked.

### One-offs (single entry, not repeated elsewhere in this digest)
- Dark-mode near-black palette set (6 pairs, WCAG AA claim).
- Foldable layout (iPhone Duo presets, column counts, Smart Animate prototype).
- Plant-app 4-screen flow (Scan → Match → Care → Remind) with confidence score.
- Amazon Prime sign-up redesign (sticky CTA, icon tiles, 24 px gaps, radius 12 → 20 px).
- 2009-app modernisation checklist (8 fixes, 8-point grid, tab bar).
- Claude-as-designer 3 workflows; 5 Claude Code plugins; Mobbin reference workflow; Phase prototyping tool.
- Delete-dialog quiz (destructive-button labelling).
- Designer-life meme entry — no extractable rule.

## Spacing
- Form fields in one column with a **16 px gap** between fields.
- Use an **8-point grid** for spacing to add breathing room (2009-app redesign).
- Amazon redesign: **24 px gaps** / more white space as the "premium" spacing step.
- Corner radius as spacing-adjacent polish: increase radius **12 px → 20 px** for a rounder, more modern card/button feel.
- Remove ads and visual noise/clutter so the product leads; less clutter is fix #1 in the redesign checklist.
- Merge secondary/extra links into **one quiet row** instead of letting multiple links fight for attention.
- Turn a wall of text (9 benefit paragraphs) into scannable icon tiles readable in ~2 seconds.
- Foldable: **4-column layout grid** on the closed screen, **8-column grid** on the open screen.
- Foldable: one pane closed, two panes open (list-detail), details on the right — when it opens, show *more*, not *bigger*.
- Keep quick, glanceable info on the closed foldable screen; reserve the open screen for list + detail.

## Typography
- Form label size spec: **13 px** label on top of the field.
- Amazon redesign type scale: **31 / 18 / 14** (H1 31 px weight 800; body 18 px weight 600 per on-screen spec).
- Use one consistent type scale across the page; inconsistent sizes read as cheap.
- Big-type menu: make the nav links themselves the visual moment (portfolio/agency sites).
- Letter-rise animation: staggered letters for welcome titles (see Motion).
- Retype animation: swap one word in hero copy in place (landing-page hero).
- Relume style-guide examples of font pairing: heading "Baloo 2" + body "Nunito" (swapped from auto-generated Gluten/Cairo); another generated site used Poppins. Treat as worked examples, not rules.
- Claude Code "Frontend Design" plugin positioning: real typography, colour, and layout instead of generic AI-app defaults.
- Visual hierarchy: big product name + clear price (redesign checklist).

## Color / Dark Mode
- **60-30-10 rule (repeated ×4):** 60% main colour = backgrounds; 30% second colour = text, headings, product, navigation, surfaces; 10% = one loud accent reserved for buttons/badges you want clicked.
- Two calm colours alone look finished but flat; most palettes fail because they have **no accent**.
- Pick the accent from the opposite side of the colour wheel — complementary or split-complementary.
- Spend the 10% accent on only a few things: the main button, the selected chip, the "New" badge.
- One accent colour only per screen (Amazon redesign: single yellow accent **#FFD814**).
- Pick one calm colour palette in a redesign; don't mix competing palettes.
- Palette set A: Fog Grey 60% **#EBECEF** (RGB 232 236 239) · Ocean Teal 30% **#0F5660** (15 86 96) · Coral 10% **#FF6A4D** (255 106 77) — coral makes the button jump out.
- Palette set A: Ink Navy 60% (hex not given) · Mint 30% **#BFE3C6** (on-screen RGB listed as 143 227 198) · Hot Pink 10% **#FF3DBB** (255 61 139).
- Palette set A: Butter Cream 60% **#F6EBCB** (246 235 203) · Plum 30% **#4A2440** (74 36 64) · Spring Green 10% **#22C55E** (34 197 94).
- Palette set B: Cloud White 60% **#F4F5F7** (244 245 247) · Cobalt 30% **#1F3FBF** (31 63 191) · Sunshine 10% **#FFC83D** (255 200 61) — for bold brands.
- Palette set B: Charcoal 60% **#1C1D21** (28 29 33) · Sage 30% **#A7C4A0** (167 196 160) · Tangerine 10% **#FF7A3D** (255 122 61) — positioned for dark mode.
- Palette set B: Lavender Mist 60% **#E6E1F5** (230 225 245) · Indigo 30% **#2E1F5E** (46 31 94) · Aqua 10% **#2EE6D6** (46 230 214) — for soft health/wellness apps.
- Accent set C: Charcoal **#36454F** (54 69 79) · Sage **#BCB88A** (188 184 138) · Tangerine **#F28500** (242 133 0).
- Accent set C: Cream **#FFFDD0** (255 253 208) · Navy **#000080** (0 0 128) · Crimson **#DC143C** (220 20 60).
- Accent set C: Lavender **#E6E6FA** (230 230 250) · Slate Blue **#6A5ACD** (106 90 205) · Chartreuse **#7FFF00** (127 255 0).
- Palette set D (names only, no hex given): Cream · Navy · Orange — bold tech brands.
- Palette set D: Ice Blue · Ocean · Aqua Green — calm fitness apps.
- Palette set D: Mint · Purple · Mango — playful consumer products.
- Relume worked example: primary teal **#00897B** + light beige secondary, applied via style guide so the whole preview updates at once.
- **Dark mode: don't use pure black #000000** with pure white text — harsh on the eyes, and cards/shadows disappear.
- Dark mode recipe: near-black with a slight tint + off-white text + one bright accent = readable, layered, on-brand.
- Dark pair 1: Eerie Black **#1B1B1B** + Sunglow **#FFCC33**.
- Dark pair 2: Smoky Black **#100C08** + Atomic Tangerine **#FF9966**.
- Dark pair 3: Raisin Black **#242124** + Salmon Pink **#FF91A4**.
- Dark pair 4: Charleston Green **#232B2B** + Light Green **#90EE90**.
- Dark pair 5: Space Cadet **#1D2951** + Maize **#FBEC5D**.
- Dark pair 6: Licorice **#1A1110** + Apricot **#FBCEB1**.
- All six dark pairs claimed to pass **WCAG AA**.
- Theme switch micro-interaction: sun morphs to moon for dark-mode toggle.
- Hue slider for colour pickers (see Forms & controls).

## Buttons
- One clear primary button per form/screen; don't ship "Submit / Reset / Cancel" trios.
- Button label says the action: "Create account", not "Submit".
- Confirmation dialogs name the action: "Delete account" and "Keep" — never "Yes"/"No" (forces re-reading the question).
- Destructive button in red so the risk is obvious.
- Stacked or side-by-side dialog buttons both acceptable; labelling matters more than arrangement.
- State the consequence in the dialog body (example: "You will lose your 24 projects and all files. This can't be undone.").
- Keep the CTA in a **sticky bar** so the button stays with the user while scrolling (Amazon redesign).
- Lead with the best offer in the CTA ("Try Prime free for 30 days" / "Start your free 30-day trial"), price placed **under** the button, not above it.
- Don't bury the best offer at the bottom of the page; the top shouldn't just say "Join" + price.
- One primary button beats three competing ones (redesign checklist).
- Segmented controls and steppers make choices easy to tap (better-controls fix).
- Accent colour (the 10%) goes on the buttons/badges you want clicked — that's what makes them pop.
- Pill-expand menu: bottom pill inside the thumb zone (see Navigation).
- Play/pause: one button, two states, morph between them.
- CTA inspiration reference named: CTA Gallery (see Process/AI tools).

## Cards
- Expandable cards for travel/product lists: the open card lifts and shows a preview.
- Plan options as **two clear cards** (monthly vs annual) with the saving shown on the annual card (example: "Save 22%"); don't hide plans behind one tiny link.
- Both plan cards state the shared term up front ("Both plans start with 30 days free").
- Staggered skeleton cards load top-to-bottom for news feeds (see Loading).
- Content-shaped skeleton cards match the final profile-page layout (see Loading).
- Info card popover: explain a setting without leaving the page.
- Hover card popover: preview a profile on hover.
- Care cards in the plant flow update live when a setting changes (watering interval changed 7 → 9 days when pot size changed).
- Radius 12 → 20 px on cards for the modern/premium feel (Amazon redesign).
- In dark mode, pure black makes cards and shadows disappear — use tinted near-black so cards stay layered.
- Relume style guide lets you choose card image layouts centrally and apply to all cards at once.

## Navigation
- Full-screen menu 1 — Circle reveal: menu grows out of the hamburger button you tapped; use when the menu should grow from the button.
- Full-screen menu 2 — Curtain drop: calm and predictable entrance.
- Full-screen menu 3 — Blinds: bold, editorial entrance.
- Full-screen menu 4 — Push back: page stays in context behind the menu; use to keep context.
- Full-screen menu 5 — Big type: links become the moment; for portfolio/agency sites.
- Full-screen menu 6 — Liquid blob: playful fluid moment.
- Full-screen menu 7 — Tile grid: every section at a glance; for e-commerce with many categories.
- Full-screen menu 8 — Pill expand: menu expands from a bottom pill, right under the thumb / inside the thumb zone.
- Menu morph icon: hamburger morphs to X — open and close in one icon.
- Replace a row of tiny links with an **icon tab bar** (redesign checklist).
- Accordion 1 — Chevron: classic FAQ pattern; use for simple FAQs.
- Accordion 2 — Cards: open item lifts with a preview; use when the open item needs a preview (travel/product lists).
- Accordion 3 — Nested: groups inside groups; for settings.
- Accordion 4 — Checkout steps: finish one step, the next opens; split checkout into Shipping → Payment → Review.
- Accordion 5 — Read more: long text folded in place (articles).
- Accordion 6 — Horizontal: panels widen; for image galleries.
- Popovers keep users in context — show more without leaving the page.
- Popover 1 — Tooltip: short hint on hover.
- Popover 2 — Dropdown: pick one option.
- Popover 3 — Context menu: actions on long-press.
- Popover 4 — Info card: explain a setting without leaving.
- Popover 5 — Date picker: calendar in place, for bookings.
- Popover 6 — Reactions bar: quick replies in chat.
- Popover 7 — Hover card: preview a profile.
- Popover 8 — Share popover/sheet: send content anywhere.
- Foldable navigation/layout: list-detail with details pane on the right when open.

## Tables / Charts
- Chart skeleton: bars grow out of placeholders for dashboards (see Loading).
- Range slider paired with a **histogram** for price filters (see Forms & controls).
- No table-design rules (row height, alignment, sorting, density) appear anywhere in this digest.
- No chart-type, axis, or data-label rules appear beyond the chart skeleton and histogram examples.

## Forms & Controls
- Labels on top of fields (13 px); a placeholder vanishes the second you type, so never rely on placeholder-as-label.
- One column layout so the eye goes straight down; avoid two-column forms.
- Real focus state: **2 px ring + 4 px soft halo** showing where you're typing; no-focus-state is the "cheap" tell.
- Inline errors right under the field saying what's wrong; never a generic "ERROR! Invalid input!" banner at the top.
- One clear button labelled with the action (see Buttons).
- Apply the 5 form details to sign-up, login, and checkout forms; same fields, details decide cheap vs premium.
- Start with the camera, not a form, when the input can be captured (plant scan: clear frame, "Point at a leaf", "Hold still…").
- Show the answer **and how sure you are**: match result with a confidence score (example: 96% match) plus other matches with their scores (3%, 1%) in a bottom sheet.
- Turn results into simple, **editable** settings (care plan: name, watering interval, light, humidity 60%, temperature 18–27 °C, pot size S/M/L) — example values, pattern is editable defaults.
- Changing one setting updates dependent values live (pot size → watering days).
- Toggle rule 1 — Instant: applies immediately, **no Save button**.
- Toggle rule 2 — Not colour only: add a check in the knob so state reads in greyscale / for colour blindness.
- Toggle rule 3 — Positive label: "Notifications", not "Turn off notifications".
- Toggle rule 4 — Motion: slide the knob in **~200 ms with ease-out**.
- Toggle rule 5 — Tap area: whole row tappable, not just the switch.
- Slider rule 1 — Live value: show the number right above the thumb while dragging (value bubble).
- Slider rule 2 — Big thumb: **at least 44 pt** so it's easy to grab on mobile.
- Slider rule 3 — Snap to steps: round values (e.g. 50) easy to hit; stepped slider when only a few values make sense.
- Slider rule 4 — Exact input: add a text field for people who know the number.
- Slider rule 5 — Range labels: show min and max at both ends (example $0–$500).
- Slider style — Range: pick a min and a max; pair with histogram for price filters.
- Slider style — Steps: snaps to set values (e.g. size selection).
- Slider style — Value bubble: see the number as you drag.
- Slider style — Vertical: volume and brightness controls.
- Slider style — Emoji: feedback forms made friendly ("feedback with feeling").
- Slider style — Colour/hue: colour pickers.
- Slider style — Knob: fine control in a small space; saves space in dashboards (thermostat example).
- Slider style — Scrubber: thumbnail preview before you jump, to find the right moment in video.
- Chip remove: removing a filter chip reflows the rest smoothly (see Motion).
- Search field is a stated use case for typewriter animation (notes and search).

## Motion / Transitions / Scroll
- Delete 1 — Swipe to delete: fastest way in mail/message lists.
- Delete 2 — Dismiss: flick a notification away.
- Delete 3 — Undo snackbar: delete now, take it back; use when deleting can't be confirmed first.
- Delete 4 — Into the trash: animate the item into the bin to show where files went.
- Delete 5 — Chip remove: remaining chips reflow smoothly.
- Delete 6 — Grid collapse: photo grid closes the gap.
- **Always animate the gap closing** after removal so people never lose their place.
- Icon 1 — Menu morph: hamburger ↔ X in one icon.
- Icon 2 — Like burst: reward every tap (heart burst with count).
- Icon 3 — Bell ring: signals new notifications.
- Icon 4 — Play/pause morph: one button, two states.
- Icon 5 — Check draw: check draws itself for completed tasks ("task done, it works").
- Icon 6 — Download: make the action visible (progress in the icon).
- Icon 7 — Delete: make the action invisible (item animates away).
- Icon 8 — Theme switch: sun turns to moon.
- Small icon animations tell users their tap worked — feedback is the purpose.
- Typing 1 — Typewriter: letter by letter, for notes and search.
- Typing 2 — Word stream: the way AI chat replies appear.
- Typing 3 — Scramble: glyphs decode into a code; for passwords and codes.
- Typing 4 — Retype: swap one word in hero copy.
- Typing 5 — Typing dots: someone is writing back (chat).
- Typing 6 — Letter rise: staggered letters for welcome titles.
- Keep each typing animation **under 1 second** so it never slows people down.
- Toggle knob slide: **~200 ms, ease-out** (only hard motion timing besides typing <1 s).
- Skeleton → content swap: soft fade in (see Loading).
- Sticky CTA bar persists while scrolling (scroll behaviour rule, Amazon redesign).
- Prototype the fold transition with Figma **Smart Animate** (foldable entry).
- Phase workflow: keyframe timeline + triggers for transitions between screens; multiple actions per trigger (see Process/AI tools).
- No scroll-specific rules (parallax, scroll-jacking, reveal-on-scroll thresholds) appear in this digest beyond the sticky bar.

## Loading
- Use a skeleton screen when the layout is known and the data is slow: shows the shape of the page, cuts perceived loading time, avoids layout shift.
- Match the skeleton to the real layout; keep the animation subtle; swap content in with a soft fade.
- Skeleton 1 — Shimmer: light sweep, for chat lists and feeds.
- Skeleton 2 — Pulse: calm fade ("calm and cheap"), for product grids.
- Skeleton 3 — Staggered: cards load in order, top to bottom, for news feeds.
- Skeleton 4 — Content-shaped: skeleton matches the real page, for profile pages.
- Skeleton 5 — Blur-up: colour preview while the photo loads.
- Skeleton 6 — Charts: bars grow out of placeholders, for dashboards.
- Framing rule: load without a spinner — skeletons replace spinners in all six patterns.
- Download icon animation doubles as progress feedback (see Motion).

## Notifications
- Bell-ring icon animation signals new notifications.
- Flick/dismiss gesture to throw a notification away.
- Undo snackbar after delete (delete now, take it back) instead of a confirmation step.
- Push notification as a timed nudge at the right moment (example: "Monty is thirsty — Water 400 ml before 9:00").
- Pair the nudge with a weekly calendar view (today's tasks with times, coming-up items) and a streak badge (example: 3-week streak) to build the habit.
- Toggle for notifications must apply instantly with a positive label (see Forms & controls).
- Reference library named for push patterns: PushKeen, described as a large push-notifications library (see Process/AI tools).
- No notification frequency, permission-priming, or badge-count rules appear in this digest.

## Pagination
- No pagination rules appear in this digest — no page numbers, infinite scroll, load-more, or cursor rules are stated in any entry.

## Accessibility
- Dark-mode colour pairs claimed to pass **WCAG AA**; off-white text on tinted near-black instead of pure white on pure black.
- Give text enough contrast to pass accessibility (redesign checklist fix #3, "Contrast").
- Never rely on colour alone for state: toggle knob carries a check so it reads in greyscale and for colour-blind users.
- Touch target: slider thumb **at least 44 pt**.
- Touch target: whole toggle row tappable, not just the switch.
- Segmented controls/steppers and an icon tab bar replace tiny links for easier tapping.
- Visible focus state: 2 px ring + 4 px halo.
- Persistent labels on top (placeholder-only labels disappear while typing).
- Inline, specific error text under the field instead of a generic top banner.
- Exact-input field alongside sliders for people who can't drag precisely; min/max range labels at both ends.
- Destructive actions: red button + action-naming labels ("Delete account"/"Keep") + stated consequence.
- Claude design-critique workflow explicitly checks contrast, clutter, and hierarchy from a screenshot.

## Process / AI Tools
- **Mobbin** — UI reference library of 700,000+ real screens (709,616 shown) from apps like Airbnb, Uber, Instagram, Patreon, across iOS/Android/web.
- Mobbin workflow: search by pattern (login, paywall, onboarding); open complete user flows step by step, not single screens; copy screens/flows into Figma (eligible plans). Principle: start with proof, not guesses / not a blank page.
- **Phase** — prototyping tool positioned against complex Figma prototypes: design in Figma, import into Phase, switch to Prototype mode, set triggers, add keyframes on a timeline, stack multiple actions (e.g. user testing), share/download to stakeholders, export full code access; no-code micro-interactions/animations.
- **Relume** — AI site builder: prompt → generated sitemap → wireframes with copy → style guide (colours, typography, button styles, card image layouts) → export to Figma, Webflow, React, or HTML; or copy into Figma Sites and publish live.
- Relume usage: generate brand-identity variants and showcase directions to clients with the style guide + pitch feature; changing style-guide variables (colour, fonts) updates the whole preview/exported Figma variables at once.
- **Claude as designer, workflow 1** — design critique: drop a screenshot, get a senior review in seconds (contrast, clutter, hierarchy).
- **Claude workflow 2** — UX copy: turn "No results" into 5 better empty states, each with a next step.
- **Claude workflow 3** — prototypes: describe a component, Claude builds a clickable version you can test.
- AI-use principle: use AI for faster feedback, better microcopy, and real user tests — not for "make me a website".
- Form rules are also framed as prompt material for Claude, v0, or Lovable when generating premium mobile UI.
- **Claude Code plugin 1 — Frontend Design** (official, Anthropic): real typography/colour/layout instead of generic AI apps.
- **Claude Code plugin 2 — Context7**: pulls latest library docs into chat so generated code runs (example: fixes outdated Next.js data-fetching call).
- **Claude Code plugin 3 — Claude-Mem**: memory across sessions (remembers stack preferences; 80k+ GitHub stars claimed).
- **Claude Code plugin 4 — Playwright**: Claude opens a real browser, tests the app (e.g. fills a signup form), reports what broke.
- **Claude Code plugin 5 — Code Review** (official, Anthropic): several agents review a PR, flag only real issues. All five stated free; installed via the plugin install command.
- **Figma plugin — Color Palettes**: find and apply generated colour palettes in Figma.
- **Figma plugin — Illustrations**: named only, no usage detail given.
- **Figma plugin — Displace**: named only, no usage detail given.
- Secret site — CTA Gallery: call-to-action design inspiration/templates.
- Secret site — Deck Gallery: designed decks, slides, keynotes, guidelines.
- Secret site — TinyBlocks: notable/inspiring e-commerce store designs.
- Secret site — PushKeen: push-notifications library.
- Secret site — Design Systems for Figma: collection of Figma design systems from around the globe, backed by code.
- Secret site — AppShots: mobile/web design-research library ("design research made quick & easy").
- Secret site — Mobbin (also listed as a secret site; see above).
- Secret site — Framer Community: named only.
- Secret site — Spline: named only.
- Secret site — Design Spells: named only.
- Secret site — Minimal Mockups: named only.
- Secret site — Eva Icons: named only.
- Redesign process (Amazon entry): find where the best offer is buried → lead with it → surface plans as cards → convert text walls to icon tiles → consolidate links → apply one accent, whitespace, radius, type scale → sticky CTA.
- Redesign process (2009 app): 8 fixes in order — less clutter, modern colour, contrast, hierarchy, spacing (8-pt grid), better controls, one action, tab bar.
- App-flow process (plant app): Scan (camera first) → Match (answer + confidence) → Care (editable settings) → Remind (timed nudge + streak) — camera-to-habit in 4 screens.
- Foldable process: add both Figma presets (Closed 466 × 678, Open 951 × 669) → set grids (4 col / 8 col) → auto layout (one pane / two panes) → prototype fold with Smart Animate.
