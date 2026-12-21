# UI/UX Rules Extract — Part 3

## Contents
- 1. Color, Palettes & the 60-30-10 Rule
- 2. Accessibility & Contrast
- 3. Landing Pages, Pricing & Conversion
- 4. Scroll & Hero Animation
- 5. Media Cards
- 6. Choice Architecture — Hick's Law
- 7. Dark Mode & Data Visualization
- 8. App UI, Game UI & Redesign Patterns
- 9. AI-Assisted Building Workflow
- 10. Tools & Resources
- 11. General UX Principles

> Dedupe note (hour 3): this is a raw digest of the original catalogue. Where it conflicts with SKILL.md tokens/platform specs (hour 2, official HIG/M3), SKILL.md wins. Repeated-system rules are consolidated in SKILL.md; this file keeps per-post evidence.

## 1. Color, Palettes & the 60-30-10 Rule

- Apply the 60-30-10 rule to every palette: 60% main/neutral color, 30% secondary color, 10% accent color.
- Use the 60% main/neutral color for backgrounds and surfaces.
- Use the 30% secondary color for text, surfaces, cards, sections, and navigation.
- Reserve the 10% accent for only a few high-attention spots: primary CTA/main button, badges, active tab, progress bar, play button, search button, toggles, and other key actions users should tap/see.
- Banking palette: White Smoke `#F5F5F5`, Dark Slate Gray `#2F4F4F`, Gold `#FFD700`.
- For a finance/banking app, use calm neutrals with one gold accent to feel trusted and premium.
- Fitness palette: Onyx `#353839`, Silver `#C0C0C0`, Lime Green `#32CD32`.
- For a fitness app, use a dark Onyx base with a bright Lime Green accent for progress rings and streaks.
- Food palette: Linen `#FAF0E6`, Maroon `#800000`, Mustard `#FFDB58`.
- For food delivery, use warm Linen and Maroon with a Mustard order button.
- Warm, grounded recipe-app palette: Taupe `#483C32`, Champagne `#F7E7CE`, Tomato `#FF6347`.
- Deep, dreamy meditation-app palette: Indigo `#4B0082`, Mauve `#E0B0FF`, Aquamarine `#7FFFD4`.
- Clean, bold reading-app palette: Snow `#FFFAFA`, Dark Green `#006400`, Fuchsia `#FF00FF`.
- Moody, playful music-player palette: Eggplant `#614051`, Peach `#FFE5B4`, Hot Pink `#FF69B4`.
- Fresh, friendly travel-booking palette: Seashell `#FFF5EE`, Teal `#008080`, Amber `#FFBF00`.
- Calm, modern smart-home palette: Gunmetal `#2A3439`, Periwinkle `#CCCCFF`, Vermilion `#E34234`.
- Let the app type decide the colors; match palette mood to product category (e.g., calm/premium for finance, dark/energetic for fitness, warm for food).
- Copy palette HEX codes directly into the design system for consistency.

## 2. Accessibility & Contrast

- Ensure every text color pair passes WCAG AA contrast: 4.5:1 or higher.
- Check color contrast/accessibility directly inside the design workflow, not as an afterthought.
- Use the WebAIM Contrast Checker to verify color contrast.
- Use Stark for Figma to check accessibility in Figma.
- Treat accessibility as core good design, not extra work (96% of websites fail basic accessibility standards).
- Maintain accessible contrast for text/labels placed on images (e.g., via a scrim behind duration labels on media cards).

## 3. Landing Pages, Pricing & Conversion

- Avoid generic AI landing-page tropes: purple gradient, sparkles, and a headline that says nothing.
- Use one brand color, and use it only on buttons.
- Write a real headline that says what the product does, and include a number.
- Show the actual product instead of three emoji feature cards.
- Turn off glow effects; one soft shadow is enough.
- Show real proof: a number, a name, and a company.
- Apply these fixes when building with v0, Lovable, Framer AI, or Claude so a SaaS landing page does not look generic.
- Show all 3 subscription plans with prices right under the hero (example: €7.99, €14.99, €21.99) instead of asking for email before showing any plan.
- Move the email field to the next step; keep the hero button simple, e.g., "Get started".
- Turn 4 big "reasons to join" cards into one compact, swipeable row.
- Put the answers users need most directly on the page: price and "cancel anytime".
- For a streaming landing page UI: use a darker gradient behind the headline, one red accent, a clear type scale, and softer, rounder cards.
- State pricing upfront in full, e.g., "€5.99/month for 6 months, then €6.99", not as a tiny-print asterisk.
- Use one row of posters instead of five rows so plans appear higher up the page.
- Replace a footnote-heavy plan table with three clear plan cards, each showing the real monthly price, what is included, and one button.
- Pricing-page UI polish: one teal accent, a clear type scale, more spacing, and softer 18 px corners.
- Use price transparency and simple plan cards to build trust on any subscription/pricing page.

## 4. Scroll & Hero Animation

- Name scroll effects exactly when prompting AI/tools: use these names in Claude, Cursor, Framer, or with GSAP ScrollTrigger.
- Pinned horizontal scroll — use for product collections.
- Text mask zoom — use for a hero that opens into the photo.
- Image sequence scrub — use for a product that spins as the user scrolls.
- Scroll text fill — use for intros people should actually read.
- Velocity marquee — use big type for events and launches.
- SVG path drawing — use for routes, timelines, and "how it works" sections.
- Curtain footer reveal — use for a strong last screen.
- Z-axis depth scroll — use for galleries and portfolios.
- Respect reduced-motion preferences for scroll animations.
- Name hero effects exactly when prompting AI/tools: use these names in Claude, Cursor, Framer, or with GSAP.
- Line mask reveal — headlines that rise line by line.
- Text scramble — for tech and AI product launches.
- Clip-path image reveal — for fashion and interior photos.
- Number ticker — for stats in fintech and SaaS.
- Typewriter effect — for prompt and developer tools.
- Rotating word — one headline serving many audiences.
- Circle mask reveal — for product launches.
- Zoom-out reveal — for full-bleed photo heroes.
- Keep each hero animation under 1 second.
- Respect reduced-motion preferences for hero animations.

## 5. Media Cards

- Lock the media-card thumbnail aspect ratio to 16:9; never stretch it.
- Clamp the card title to two lines maximum, then use an ellipsis.
- Put author, date, and views in one quiet meta line.
- Place a soft gradient scrim behind the duration label so it is always readable.
- Give the card one clear primary action (play button); put everything else in a menu.
- Apply these rules to video, podcast, and article cards in feeds/content apps for consistent thumbnails, scannable titles, accessible contrast on images, and less visual noise.

## 6. Choice Architecture — Hick's Law

- More choices mean longer decisions: Hick's Law, T = b · log₂(n + 1).
- 12 options take almost twice as long to choose from as 3 options; past a point, people do not pick at all.
- Cut: keep only the actions people really tap.
- Group: put remaining actions behind one clear "More" menu.
- Default: make one choice obvious — bigger and brighter than the rest.
- Apply Hick's Law to toolbars, settings, checkout screens, and onboarding to speed decisions and reduce drop-off.

## 7. Dark Mode & Data Visualization

- Do not use neon/saturated data colors on dark backgrounds; saturated reds and greens glow — make them lighter and softer.
- Example dark-mode color softening: `#FF1744` → `#FB7185` (red).
- Example dark-mode color softening: `#00E676` → `#5EEAD4` (green/teal).
- Fade horizontal chart grid lines to about 7% white so the data leads.
- Drop vertical chart grid lines entirely in dark mode.
- Do not rely on a legend users cannot match; similar hues blur on dark backgrounds.
- Label each chart line directly at its end instead of using a separate legend.

## 8. App UI, Game UI & Redesign Patterns

- Design game UI like a real product: clear hierarchy, one accent gradient, dark mode for night scenes, and information only when needed.
- Use one consistent design system across all screens (example: four in-game phone apps in one Miami-sunset style).
- Deliver in-game missions as chat messages in a Messages app pattern.
- On maps, hide clutter and show only what matters.
- In a bank/finance app, track every job/transaction clearly.
- Replace two big competing circles with one clear segmented toggle (example: Carpool / Bus).
- Label "From" and "To" fields explicitly, and draw a line showing the route between them.
- Move a lonely standalone checkbox (example: "Show stays") into the search flow as a chip.
- Replace a generic promo block with the user's recent searches for one-tap repeat search.
- Redesign UI polish: reserve blue only for actions, add more white space, use rounder corners, and use a clear type scale.
- Reserve a single accent color for actions/interactive elements; do not scatter it decoratively.

## 9. AI-Assisted Building Workflow

- Describe the app in one sentence first: who it is for and what it does — a clear one-line brief keeps the AI focused.
- Ask for a plan before building: screens, data, and main flow — a plan stops the AI from guessing.
- Build one screen at a time (e.g., in Claude Code) and check each one; small screens are easy to review.
- Test like a user and paste every error back to the AI; real errors get real fixes.
- Use this workflow for habit trackers, side projects, or a first MVP, even without coding experience.

## 10. Tools & Resources

- Figma plugin: Beautiful Shadows — for creating shadows in Figma.
- PicLumen — AI image generator positioned as a Midjourney alternative.
- AIEase — AI image editing, including professional marketing images and stylized (e.g., Ghibli) effects.
- Liquid-metal effect tool — turn icons, logos, and other graphics into liquid metal.
- uxtools.co — UX Challenges: real-world exercises (user interview, journey map, wireframe, usability test) with portfolio-ready deliverables; use for structured UX practice.
- sharpen.design — design challenge generator; one click produces a new brief (e.g., "Design an AI-enhanced app for a fintech startup"); use for daily design prompts.
- uxrescue.org — volunteer UX projects for nonprofits with real clients; use when ready for real case studies/portfolio impact.
- minimal.gallery — hand-picked minimal websites filtered by type (portfolio, SaaS, agency, e-commerce), plus templates and tools; use for web layout ideas.
- uiverse.io — 7,000+ free, open-source UI elements (buttons, toggles, loaders, cards); copy HTML/CSS, Tailwind, or React code, or paste into Figma; use for ready-made components.
- chamjo.design — real app screens from local apps around the world; use for competitor research and UX patterns / seeing how real apps solve a flow.
- Use free-font resources/alternatives when starting a new design instead of reusing the same fonts.

## 11. General UX Principles

- Design for usability, consistency, and user-centered design to make products intuitive, accessible, and enjoyable.
- Prioritizing UX increases satisfaction, loyalty, and engagement, and improves conversions, reduces costs, and builds competitive edge.
- Great design is not only aesthetics: it is usability, accessibility, and smooth navigation; the best designs feel effortless and put the user first.
- Always test designs with real users and iterate based on feedback.
