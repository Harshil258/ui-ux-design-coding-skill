# UI/UX Rules Extract — Digest Part 1

Source: 34 reels (captions + transcripts + on-screen text). Social metadata, music credits, hashtags and links omitted. Tool/site names retained as named.
Counting: one bullet under a topic heading = one rule/pattern; 264 rules total. The system summary below is a cross-reference table and is not double-counted.
Tags: **[SYSTEM]** = repeated across multiple reels / stated as a general rule. **[one-off]** = single-reel pattern, trend, example value, or tool tip. Untagged catalog items are pattern options from a single catalog reel unless noted.

## Contents
- Repeated system vs one-off — summary
- 1. Spacing
- 2. Typography
- 3. Colour / dark mode
- 4. Buttons
- 5. Cards
- 6. Navigation
- 7. Tables & charts
- 8. Forms & inputs
- 9. Motion / transitions / scroll
- 10. Loading & refresh
- 11. Notifications & feedback
- 12. Pagination & progress
- 13. Accessibility
- 14. Onboarding
- 15. Responsive layout
- 16. Process / AI tools

> Dedupe note (hour 3): this is a raw digest of the original catalogue. Where it conflicts with SKILL.md tokens/platform specs (hour 2, official HIG/M3), SKILL.md wins. Repeated-system rules are consolidated in SKILL.md; this file keeps per-post evidence.

## Repeated system vs one-off — summary

| Repeated system rule | Where it recurs |
|---|---|
| 8-pt grid; spacing scale 8 / 16 / 24, no random numbers | Spacing reel, card reel |
| 24 px padding on every side of a card; equal padding; inner gaps smaller than edge | Spacing, perfect card, expensive card (3×) |
| Buttons / tap targets 48 px tall minimum; 8 px between buttons | Spacing, button rules, perfect button, expensive card (4×) |
| One primary action per screen / per card; rest secondary, ghost, or icon | Button rules, perfect card, expensive card (3×) |
| Nested radius: outer = inner + padding (inner = outer − padding) | Perfect card, expensive card, premium details (3×) |
| Contrast ≥ 4.5:1 (WCAG AA) — body text, button label vs fill, grey details | Dark mode, perfect button, typography (3×) |
| Ease-out, never linear; fast start, soft stop | Motion fixes, card hover, pop-up entrances (3×) |
| Short motion: 200–300 ms (card hover 200 ms); not 1000 ms. Pop-up reel allows 0.3–0.6 s — see conflict note in Motion | Motion fixes, expensive card, pop-ups |
| Press feedback: scale 0.96 / 96%, then spring back; pressed = darker | Motion fixes, button states (2×) |
| Open/grow from the tapped element, not centre — menu, circle reveal, zoom-from-tap, morph, shared element | Motion fixes, transitions, pop-ups (3 catalogs) |
| Stagger list/card entrances a few ms apart (40 ms shown), don't drop all at once | Motion fixes, scroll styles (2×) |
| Quiet secondary layer: grey details, secondary/ghost buttons, small grey uppercase table header, details quieter than title | Typography, buttons, tables, cards |
| One loud element / one clear hierarchy; everything bold/shouting = nothing stands out | Typography, buttons, expensive card, perfect card |
| Label says what happens ("Create account" / "Book trip", not "Submit" / "OK") | Button rules, perfect button (2×) |
| Design every button state: default, hover, pressed, loading, disabled, done | Button rules, perfect button (2×, state lists differ slightly) |
| Skeleton screens for feeds/lists to avoid layout jumps while loading/reloading | Loaders, pagination (infinite), pull-to-refresh pt 2 (3×) |
| "Load more" = user stays in control; infinite/auto-load = feeds, zero taps | Pagination, refresh styles (2×) |
| Badge = counts/new stuff, zero interruption, no pop-up | Notifications, bottom navigation (2×) |
| Hide/shrink chrome on scroll to give content room (floating pill, bottom bar, shrinking header) | Mobile nav, bottom nav, scroll styles 2 (3×) |
| No pure colours: no pure black, no pure white text, tint greys, calm/desaturate brand blue | Dark mode, premium details (2×) |
| Soft, light, spread, tinted shadow + 1 px hairline border for depth; never dark smudge / glowing shadow | Premium details, expensive card, dark mode (3×) |
| Bottom sheet for quick/thumb-friendly actions on same screen | Mobile nav, transitions (modal sheet), pop-ups (3×) |
| Active-state indicator that moves/flows: sliding bar, liquid rail/highlight, swipe-tab indicator, icon fill | Bottom nav ×2, side nav pt 2 (3×) |
| Search-first / command search to tame long menus, for power users | Mobile nav, side nav pt 2 (2×) |
| Full-screen menu for portfolios / small sites / brand sites | Mobile nav, side nav pt 2 (2×) |
| Progress ring for downloads/steps/compact space; segments for stories/onboarding | Loaders, pull-to-refresh pt 2, progress steps, pagination (stories) |
| Toast for quick confirmation/undo and quiet refresh ("3 new posts"), without blocking or moving reading position | Notifications, pull-to-refresh pt 2, refresh styles |
| Same content/layout, only spacing/motion/details changed — before/after proof format; fix details, don't add borders/space/bold | Spacing, tables, typography, motion, premium details, buttons, cards |

One-off material is mostly the 8-pattern catalogs (navigation, scroll, transitions, loaders, notifications, pagination, inputs, onboarding, toggles, pop-ups, refresh, progress, button trends): each pattern is an option with a stated use case, not a universal rule. Trend styles, example hex values, example dimensions and named tools are one-off unless tagged [SYSTEM].

---

## 1. Spacing

- **[SYSTEM]** Use one spacing scale: 8, 16, 24 px. No random numbers.
- **[SYSTEM]** Snap everything to an 8-pt grid so every card/screen in the system lines up.
- **[SYSTEM]** Group by proximity: 8 px inside a group, 24 px between groups.
- **[SYSTEM]** One margin: everything starts on the same line; 16 px margin on every side (screen example).
- **[SYSTEM]** Equal padding on every side of a card.
- **[SYSTEM]** Card padding = 24 px on every side ("room to breathe"); keep inner gaps smaller than the edge padding.
- **[SYSTEM]** Thumb room: buttons 48 px tall, with 8 px between them.
- **[SYSTEM]** Don't just add more space to fix a messy screen — elements float and the primary button can fall off-screen. Apply the scale/grouping/margin/padding rules instead.
- [one-off] Diagnostic example: 16 different spacing values on one screen = messy; same content/colours with the 5 rules = clean.

## 2. Typography

- **[SYSTEM]** One type scale, four sizes only: 14, 16, 20, 28 px. (Messy example: 8 sizes — 11, 13, 15, 17, 18, 19, 21, 23.)
- **[SYSTEM]** Two font weights only: regular 400 for reading, bold 700 for titles. (Messy example: 6 weights, incl. 300/500/600/800.)
- **[SYSTEM]** Don't make everything bold — nothing stands out and the title gets lost; bold is not hierarchy.
- **[SYSTEM]** Line height 1.5 for body text, 1.2 for headings/titles (tighter for titles).
- **[SYSTEM]** Grey for details/metadata, lighter than body but still readable: ≥ 4.5:1 contrast. Example: 1.9:1 grey = too light ✗; 6.7:1 grey = passes AA ✓.
- **[SYSTEM]** Align left; centred paragraphs are hard to read.
- **[SYSTEM]** Card type hierarchy: three type sizes, one loud element (e.g. the price, large/bold/coloured); title leads, details in quieter grey, other text reduced.
- [one-off] Table header type: small, grey, uppercase (on-screen spec reads "15 px – grey – uppercase"; treat size as that reel's example, principle is quiet header).
- **[SYSTEM]** Format numbers: thousands commas, two decimals, smaller cents — $12,480.50, not $12480.5. One number format in tables so amounts line up (see Tables).

## 3. Colour / dark mode

- **[SYSTEM]** Don't create dark mode by inverting the light UI — inversion gives glowing shadows, pure black and neon colours.
- **[SYSTEM]** Skip pure black for dark background; use dark grey, e.g. #121417 — softer, keeps depth.
- **[SYSTEM]** Show elevation with lighter surfaces, not shadows (shadows vanish on dark): higher card = lighter surface, e.g. #1C1F24 → #262A31.
- **[SYSTEM]** Soften dark-mode text: off-white for titles, e.g. #E6E8EB; grey for the rest, e.g. #A0A6AE (summary variant #A0A4AE). No pure white.
- **[SYSTEM]** Desaturate the brand colour in dark mode so it stops vibrating: saturation 76% → 45% (example #205AFE → #82C9FF).
- **[SYSTEM]** Check contrast in dark mode: at least 4.5:1 for body text (WCAG AA).
- **[SYSTEM]** Build light and dark from the same colour tokens: same design, two modes.
- **[SYSTEM]** No pure colours generally: tint your greys and calm down the blue. Cheap example: #0033FF blue + #888888 grey; premium: indigo + tinted grey.
- **[SYSTEM]** Softer shadows: light, spread out, tinted, never a dark smudge. Cheap spec shown: offset 0, blur 4–6, black 45%; premium: 0, 6, 20, tinted 6%.
- **[SYSTEM]** Card depth = 1 px hairline border for the edge + soft shadow for lift.
- **[SYSTEM]** One icon set: same stroke (1.75 shown), same size, no emoji / no mixed emoji-style icons.
- [one-off] Status colour is never alone: pill = colour + dot + one word (see Tables/Accessibility).

## 4. Buttons

### Core rules [SYSTEM]
- **[SYSTEM]** One primary action per screen; the rest secondary or ghost. If every button shouts (identical bright buttons), nobody knows where to click.
- **[SYSTEM]** Label says what happens: "Create account" not "Submit"; "Book trip" not "OK". Clear CTA copy aids conversion.
- **[SYSTEM]** Size for thumbs: at least 48 px tall (tap height), minimum.
- **[SYSTEM]** Design every state: hover, pressed, loading, disabled (button-rules reel) / default, pressed, loading, done (perfect-button reel).
- **[SYSTEM]** State specs: hover = lighter + glow; pressed = darker, scale 96% / 0.96; loading = spinner, locked; disabled = muted, no pointer; done = completion state.
- **[SYSTEM]** Contrast at least 4.5:1 between label and fill (WCAG AA).
- [one-off] Button padding: side padding double the top/bottom — 16 px vertical / 32 px horizontal.
- **[SYSTEM]** Buttons are the most-clicked element; their style sets the tone of the UI.
- **[SYSTEM]** Card action: one full-width 48 px primary button; demote save/share to icon (or remove), not three competing buttons.

### Button trend styles 2026–27 [one-off catalog]
- Glassmorphism: frosted layers; use glass over colourful backgrounds.
- Liquid glass: refraction and soft highlights; over colourful backgrounds.
- Neumorphism: soft, extruded, pressable.
- Neo-brutalism: hard shadows, bold borders; for bold brands.
- Aurora glow: animated gradient border.
- Claymorphism: puffy, playful 3D; for playful apps.
- Tactile 3D: real depth, haptic feedback; for playful apps.
- Morphing button: button transforms into its own feedback; click becomes instant feedback.

### Toggle switches [one-off catalog, accessibility notes are SYSTEM]
- Classic toggle: familiar, works everywhere.
- Squishy toggle: playful, feels physical; squishy/liquid motion gives UI personality.
- Day/night toggle: made for dark mode.
- Check-icon toggle: readable without colour. **[SYSTEM for accessibility]**
- On/Off labelled toggle: clearest for accessibility. **[SYSTEM for accessibility]**
- Liquid-fill toggle: smooth, modern feel.
- Rocker toggle: tactile, like hardware.
- Neon toggle: gaming and bold brands.

## 5. Cards

- **[SYSTEM]** Snap card contents to the 8-pt grid.
- **[SYSTEM]** 24 px padding on every side; inner gaps smaller than edge padding.
- **[SYSTEM]** One clear hierarchy: image, title, details — title leads, details quieter grey.
- **[SYSTEM]** Three type sizes, one loud element (price large, bold, coloured).
- **[SYSTEM]** Nested corners: outer radius = inner radius + padding; equivalently inner radius = outer radius − padding. Examples: 12 + 24 = 36; 32 − 24 = 8; concentric 28 / 12 shown. Mismatched radii (6/4/8/2 px on one screen) read as cheap.
- **[SYSTEM]** Depth: 1 px hairline border (edge) + soft shadow (lift).
- **[SYSTEM]** One primary action, not three (e.g. "Book now" primary; Save/Share demoted to icon or removed). Single obvious next step helps conversion.
- **[SYSTEM]** One full-width 48 px button as the card action.
- **[SYSTEM]** Card motion answers the cursor: hover lift 4 px in 200 ms, ease-out.
- [one-off] Example card specs shown (not rules): stay card 300 × 316; product card with rating/reviews/price hierarchy.

## 6. Navigation

### Side navigation, part 1 [catalog]
- Overlay drawer: menu slides over the page; for simple mobile apps.
- Push drawer: page moves aside to make room; when the page should stay visible.
- Reveal: page steps back, menu shows; for a premium feel.
- Icon rail: always there, takes little space; navigation always in reach.
- Expanding rail: labels only when you need them.
- Accordion: groups that open in place; groups sections in place.
- Two-level sidebar: sections on the left, pages beside; for dashboards/SaaS with many pages.
- Floating panel: a sidebar that feels light.

### Side navigation, part 2 [catalog]
- Drill-down: sub-pages slide in, one back tap away; for deep site maps.
- Edge swipe: no button, menu follows your thumb; for one-handed mobile apps.
- Full-screen menu: big links; for portfolios and small websites.
- 3D stack: menu plus your recent screens.
- End drawer: account and settings on the right.
- Workspaces: switch teams without leaving the menu; workspace switcher for team apps (Slack-type).
- Search-first navigation: type to filter long menus; tames long menus.
- Liquid rail: active indicator flows between items; smooth indicator on a compact sidebar.

### Mobile navigation patterns [catalog]
- Tab bar: main sections, one tap away.
- Drawer: many sections, used less often.
- Floating pill: hides while you scroll.
- Top tabs: switch views within one section.
- Bottom sheet: quick actions, same screen.
- Speed dial: many ways to create.
- Full-screen menu: portfolios and brand sites.
- Command search: built for power users.

### Bottom navigation, part 1 [catalog]
- Sliding bar/indicator: always shows where you are; users always know where they are.
- Expanding tab: label shows only when active; when space is tight.
- Center button: main action, always in reach.
- Floating dock: content flows under the bar.
- Hide on scroll: more room to read; for reading apps.
- Badges on tabs: new stuff/messages without a pop-up.
- Curved notch: active tab lifts up; playful brand.
- Icon + dot: minimal and calm.

### Bottom navigation, part 2 [catalog]
- Icon fill: outline → solid, clearest active state.
- Mini player: now playing stays docked while you browse; music/podcast apps.
- Split dock: tabs in a capsule, search on its own button; when search deserves its own button.
- Search morph: bar turns into a search field; saves space in content apps.
- Long press on tab: switch accounts right from the tab.
- Swipe tabs: indicator follows your thumb; content browsed side by side.
- Liquid indicator: highlight flows like a drop; adds personality.
- More sheet: extra destinations without a sixth tab (i.e. keep tab bar to five).

### Navigation placement by screen size [SYSTEM, see also Responsive]
- **[SYSTEM]** Mobile: navigation at the bottom, where thumbs can reach.
- **[SYSTEM]** Tablet: navigation in a side rail.
- **[SYSTEM]** Web: full sidebar.

## 7. Tables & charts

### Data tables [SYSTEM]
- **[SYSTEM]** Don't add more borders to fix a hard-to-read table — every cell then fights for attention.
- **[SYSTEM]** Drop the grid: keep only a thin 1 px line between rows, no column lines.
- **[SYSTEM]** Right-align numbers, one format, so amounts line up.
- **[SYSTEM]** Status gets a pill: colour + dot + one word (e.g. Paid / Pending / Failed).
- **[SYSTEM]** Hide row actions: three buttons per row become one ⋯ menu.
- **[SYSTEM]** Quiet header: small, grey, uppercase.
- **[SYSTEM]** Apply in dashboards, admin panels and SaaS apps.

### Charts / data visualisation [catalog]
- Line chart: trends over time, with a tooltip.
- Bar chart (grouped bars): compare categories at a glance.
- Donut: parts of a whole, 5 slices max.
- Stacked area: how each part adds up to the total.
- KPI cards with sparklines: the number first, then the trend.
- Heatmap: activity by day and hour.
- **[SYSTEM]** Add a hover tooltip so every value is one move away (real hover tooltips, not static).

## 8. Forms & inputs

- **[SYSTEM]** Good form UX is mostly good inputs.
- Floating label: hint/label stays visible, never disappears.
- Password field: show/hide toggle plus strength meter ("show it, rate it").
- Search input: live suggestions as you type.
- Inline validation: fix errors right away, feedback where it happened (see Notifications: inline alert for form feedback).
- One-time code (OTP): one box per digit.
- Stepper: quantities/numbers without typing.
- Tags input: turn words into chips (skills, keywords).
- Date input mask: mask formats the date / adds the slashes for you.
- **[SYSTEM]** Form primary button follows button rules: one primary, action label, 48 px, all states (signup example: Create account primary; Log in / Continue with Google / Skip demoted).

## 9. Motion / transitions / scroll

### Core motion rules [SYSTEM]
- **[SYSTEM]** Never linear easing: ease-out — fast start, soft stop. (Demo contrasted linear 700 ms vs ease-out 700 ms; duration rule below still applies.)
- **[SYSTEM]** Don't drop everything at once: stagger list items a few ms apart (40 ms stagger shown).
- **[SYSTEM]** Buttons need a press: scale to 0.96, then spring back.
- **[SYSTEM]** Keep it short: 200–300 ms (250 ms shown), not a full second (1000 ms = cheap).
- **[SYSTEM]** Open from where you tapped: menu grows out of its button, not from the centre.
- **[SYSTEM]** Same app/pixels, motion alone makes it feel cheap vs premium; apply in prototypes/CSS/AI prompts.
- [one-off, conflict note] Pop-up reel: keep dialog entrances around 0.3–0.6 s with ease-out — longer than the 200–300 ms general rule; treat 200–300 ms as default UI motion, up to ~600 ms only for dialog entrances per that reel.
- **[SYSTEM]** Card hover: lift 4 px in 200 ms ease-out.

### Page transitions [catalog]
- Slide: default for drilling into content.
- Fade: calm, for tabs and settings; fade/zoom for calm, subtle navigation.
- Zoom: opening an item from a grid.
- Shared element: keeps the user oriented between screens.
- Modal sheet: tasks you finish and dismiss.
- Flip: front and back of a card.
- Circle reveal: starts from the tapped button.
- Card stack: depth, like iOS sheets.
- **[SYSTEM]** Good transitions make an app feel faster and easier to follow.

### Pop-up / dialog entrances [catalog]
- Scale & fade: calm default, for calm confirmations.
- Bottom sheet: easy to reach with a thumb; thumb-friendly mobile actions.
- Spring pop: little bounce, for success states.
- Zoom from tap: grows out of the button; keeps context.
- Blur in: focus on the action; focuses a permission prompt.
- Top banner: confirm without blocking the screen.
- 3D flip: makes a reward feel earned.
- Morph: button becomes the dialog; keeps context because modal grows out of the button.

### Scroll animations, part 1 [catalog]
- Fade up: content rises in as it enters.
- Parallax: layers move at different speeds.
- Sticky: a section pins, content swaps.
- Horizontal scroll: scroll down, move sideways.
- Scale in: images grow to full width.
- Text reveal: words light up one by one.
- Stagger: cards land one after another.
- Progress bar: shows how far you have read.

### Scroll animations, part 2 [catalog]
- Zoom out: hero shrinks into the page; zoom-out hero for landing pages.
- Blur in: content comes into focus; guides attention.
- Scroll snap: one section per swipe; for onboarding or story sections.
- Stacking cards: each card lands on the last; for feature lists.
- Shrinking header: big title/header hides out of the way; keeps big titles without losing space.
- Tilt in: cards flip up as they enter; adds depth to galleries.
- Count up: numbers climb as they show up; makes stats feel alive.
- Mask reveal: images wipe into view; polished entrance for portfolio images.

## 10. Loading & refresh

### Loader styles [catalog]
- **[SYSTEM]** A good loading state makes waiting feel shorter; match loader to wait type/duration knowledge.
- Spinner: short waits, under 3 s.
- Typing dots: chats and AI replies.
- Progress bar: uploads you can measure / when you know how long it takes.
- Skeleton screen: feeds without layout jumps.
- AI shimmer: while the model thinks / AI replies.
- Progress ring: downloads and steps / known duration.
- Pull to refresh: new content on demand, for lists.
- Shape morph: branded splash loader.

### Refresh patterns [catalog]
- Pull down: indicator slides over; pull-to-refresh for mobile lists.
- Elastic pull: playful stretchy drag.
- Release cue: tells users when to let go.
- New posts pill: never lose your place; readers keep reading position.
- Live insert: real-time feeds, no taps.
- Auto-load: endless/infinite scroll, zero taps.
- Load more button: users stay in control of when to fetch.
- Refresh button/tap: dashboards and web apps.
- **[SYSTEM]** How content updates shapes how a feed feels.

### Pull to refresh, part 2 [catalog]
- iOS spokes (native spinner): native, calm, users already know it; zero learning curve.
- Progress ring: shows exactly when to let go.
- Arrow flip: pull, release, "updated just now"; shows when to let go.
- Logo fill: brand mark becomes the loader.
- Three dots: light and playful, for chat apps.
- Skeleton: shows/keeps the layout while it reloads.
- Stretchy header: cover stretches with your pull; suits profiles and communities.
- Toast: refresh quietly, then show "3 new posts"; doesn't move what people are reading.

## 11. Notifications & feedback

- **[SYSTEM]** Right notification informs without breaking flow; match interruption level to importance.
- Toast: quick confirmations, with undo (e.g. "Message archived" + undo).
- Push banner: updates from outside the app.
- Live pill: ongoing activity, always visible.
- Badge: urgent/unread counts, zero interruption.
- Inline alert: feedback right where it happened; for form feedback.
- Dialog: only for decisions that matter (e.g. delete confirmation).
- Stacked notifications: many alerts, grouped.
- Progress toast: long tasks in the background (e.g. uploading).
- **[SYSTEM]** Save dialogs for decisions that really matter; use toast/inline/badge for everything lesser.

## 12. Pagination & progress

### Mobile pagination [catalog]
- Dots: classic for onboarding and short carousels.
- Pill indicator: active dot stretches, easy to read at a glance; dots/pill for onboarding/short carousels.
- Counter: "2 / 4" plus arrows, clear for photo viewers.
- Stories segments: segments fill on their own, made for auto-playing content.
- Load more: user decides when to fetch the next page; keeps users in control of long lists.
- Infinite scroll: feeds, deep loading with skeleton loaders.
- Page numbers: jump straight to a far page (e.g. page 9) in long search results.
- Thumbnail strip: preview every page, great for galleries.

### Progress steps [catalog]
- **[SYSTEM]** A clear progress indicator makes long flows feel shorter.
- Stepper: classic multi-step forms.
- Vertical timeline: order and delivery tracking.
- Segments: stories and onboarding.
- Pager dots: swipeable intro screens / compact step count.
- Progress ring: progress in a compact space / when space is tight.
- Checkout tabs: cart to payment.
- Step counter: one question at a time.
- Checklist: setup and onboarding tasks, progress people can see.

## 13. Accessibility

- **[SYSTEM]** Contrast ≥ 4.5:1 (WCAG AA) for body text, including dark mode and grey detail text; example pass 6.7:1, fail 1.9:1.
- **[SYSTEM]** Contrast ≥ 4.5:1 between button label and fill.
- **[SYSTEM]** Touch targets: buttons at least 48 px tall for thumbs, 8 px between buttons (mobile accessibility).
- **[SYSTEM]** Toggle state readable without colour: check icon, or explicit On/Off label (clearest for accessibility).
- **[SYSTEM]** Status not by colour alone: pill carries colour + dot + one word.
- **[SYSTEM]** Disabled button: muted and no pointer; loading button locked with spinner, so state is perceivable and not re-tappable.
- **[SYSTEM]** Left-aligned text; centred paragraphs are hard to read.
- **[SYSTEM]** One clear primary action and one loud hierarchy element so the next step is findable; demote the rest.
- [one-off] Native patterns reduce learning burden: iOS spokes refresh, classic toggle "works everywhere", icon-fill active state "clearest".

## 14. Onboarding

- **[SYSTEM]** Good onboarding gets people to their first win fast.
- Carousel: swipe through the value; sell the value.
- Coach mark: spotlight one key action.
- Checklist: progress people can see.
- Product tour: one tip at a time; for complex dashboards.
- Permission priming: prime, ask with context, before the system permission ask (e.g. notifications).
- Interests picker: personalise the feed from day one.
- Empty state: one clear first action / one clear button.
- Setup wizard: one question per step.

## 15. Responsive layout

- **[SYSTEM]** One layout won't work on every screen; design mobile, tablet and web layouts distinctly.
- **[SYSTEM]** Mobile (~390 px shown; summary also cites 398 px): 4 columns, 16 px margins, one thing/column at a time, navigation at bottom where thumbs reach.
- **[SYSTEM]** Tablet (820 px): 8 columns, list and detail side by side, navigation in a side rail. Don't just stretch the phone layout.
- **[SYSTEM]** Web (1440 px): 12 columns, full sidebar, and a max width so text stays easy to read.
- **[SYSTEM]** Don't set breakpoints by device (phone/tablet/laptop widths); drag the window and where the content breaks, that's your breakpoint (example breakpoint 945 px).

## 16. Process / AI tools

### Applying the rules with tools [SYSTEM]
- **[SYSTEM]** Encode the rules in Figma prototypes/design system and CSS, and state them explicitly when prompting AI builders — named: Claude, v0, Lovable (motion, table and premium-detail reels).
- **[SYSTEM]** Checklists to reuse: button checklist (height/padding/label/contrast/states), spacing 5 rules, type 5 rules, table 5 rules, dark-mode 5 steps, card 5 rules / 6 decisions, motion 5 fixes.
- **[SYSTEM]** Before/after method: keep same content/layout/pixels and change only spacing, typography, motion or details to prove the fix; don't fix by adding space, borders, or bold.

### Claude skills for designers [one-off catalog]
- Frontend Design (Anthropic official skill): distinctive UI instead of generic AI-looking pages.
- Figma skill (Figma MCP + skills): design-to-code and code back to Figma; turns frames into code and sends code back.
- Taste Skill (community): plain copy, one design system, real photos/content, checked on 5 screen sizes (mobile, tablet, laptop, desktop, wide).
- Emil Kowalski's skills: 19 motion skills, including /review-animations to review animations before they ship.
- Impeccable: 23 design commands; /audit scores the design (example 72/100) and names/tells you the fix.

### Designer sites / tools named [one-off]
- shots.so — free all-in-one mockup generator.
- typefaceanimator.com — creating animated text.
- godly.website — web design inspiration site.
- 3D Logo Lab (3dlogolab) — upload a logo, adjust thickness, background colour and rotation, change material (e.g. silver chrome, wireframe, gold), export as image, video or 3D model.
- Figma — design system, prototypes, dashboards/tables, card/button specs.
- Claude, v0, Lovable — AI app builders to prompt with the motion/table/detail rules above.
- CSS — implement motion rules (ease-out, stagger, press scale, durations) in code.

## Watched-evidence correction (2026-12-23)
304 catalogue reels watched, 108 transcripts heard. Catalogues teach
taxonomy (name+use case), patterns never shown full-size. Pop-up
0.3–0.6s is caption-only; spoken specs: tab fade 200ms, shared
element 450ms, sheet 92%, stagger ~40ms, press 0.96. 60-30-10 is job
allocation not measured area. See designer-mindset reference §2.7/2.9.
