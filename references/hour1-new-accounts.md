# Hour 1 — New UI/UX Instagram accounts beyond @ale.uiux

Date: 2026-12-21 (IST). Method: `instagram-cli account-search` (account-id given in task)
with queries "ui ux design", "mobile ui", "app design", "design tips" (20 results each,
no 429 encountered), then `posts --limit 25 --post-types POST,REEL` per promising account
(the API often returned 50-75 rows incl. collabs; first 30 own posts analyzed per account,
12 for @alexbuildsui which only has 12), then `media-understanding` on 33 top reels/carousels
in 3 batches. Rules below are paraphrased and checked against `../SKILL.md` (and grepped
against the three existing reference files); only rules absent from SKILL.md, or materially
more specific than it, are listed as new. Captions/media-understanding are evidence, not
verbatim source text.

## Accounts kept (8 new)

| Account | Followers | Posts analyzed | Focus | Top item in sample |
|---|---:|---:|---|---|
| @ui_gradient | 763,378 | 30 | AI-first design resources/tools, UX-principle shorts | Minitools reel, 14,982 plays; Jakob's-law reel 784 plays |
| @janm_ux | 370,059 | 30 | Daily UX/UI + AI motion workflows, component carousels | "4 sites for UI motion inspiration", 55,304 plays (2026-12-20) |
| @uiadrian | 242,062 | 30 | Agency/product design, beginner systems carousels | Figma+Framer template reel, 46,178 plays; colors carousel 3,159 likes |
| @abhidesigns__ | 139,704 | 30 | "UX is everywhere" principle reels, AI/product news | Error-prevention/USB reel, 174,683 plays, 4,042 likes |
| @creative_vaani | 109,471 | 30 | AI design workflow, rapid UX-principle reels | Claude-plugins reel 149,822 plays; "19 UX principles" 28,779 plays |
| @uiux.build | 72,388 | 30 | App/web build studio, palettes, 3D product heroes | 3D-product website reel, 10,785 plays |
| @gautam.designn | 20,570 | 30 | UX psychology/process carousels (likes hidden in API rows; judged by topic/comments) | Disabled-buttons, password-UX, homepage-mistakes carousels |
| @alexbuildsui | 1,478 | 12 (all) | Coded interactive UI experiments (HTML/CSS/JS, no libraries) | OTP verification reel, 8,373 plays — 5.7x follower count |

## Screened and rejected

- @uiuxmobile (69,780, 25 posts) — mobile inspiration reposts, inactive since 2022.
- @uiux_designers (38,288, 32 posts) — repost/feature account, last sample posts 2023.
- @theuichamp (12,348, 30 posts) — mostly 2023-24, spacing/design-system basics already in skill.
- @appdesigntips (426, 18 posts) — dead since 2018; one salvageable rule kept below (horizontal peek).
- @mobile.ui — 0 posts returned. @hey_uiux_studio — 16 followers, 7 portfolio posts.

## New rules with evidence

### Placement, prevention, and destructive actions

1. **Jakob's law placement** — Put primary actions where the platform habit puts them
   (iOS edit screens: Save top-right). Putting Cancel in the habitual Save spot makes
   thumbs discard work. Evidence: @ui_gradient reel https://www.instagram.com/reel/DgM2XvFx_yO/
   (media-understanding transcript + thumbnail `ui-gradient-jakobs-law-save-cancel.jpg`,
   visually read: Save top-left / Cancel top-right on dark Edit-profile sheet).
2. **Error prevention beats error messages (poka-yoke)** — Design so the mistake cannot
   happen: disable past dates in a flight date-picker instead of validating after selection;
   prefer reversible/symmetric affordances (USB-C analogy). Evidence: @abhidesigns__
   https://www.instagram.com/reel/DgzzWNHBxmD/ (174,683 plays; transcript via media-understanding).
3. **Disabled-button anti-pattern, with the tension resolved** — A disabled primary button
   still looks tappable, hides *why* it is blocked, fails contrast, and strands users.
   Prefer: keep it enabled and explain what's missing on tap, or show the reason next to it.
   Exception reconciling rule 2: disable only when the reason is self-evident from context
   (past dates, already-booked slots). Evidence: @gautam.designn
   https://www.instagram.com/p/Db0kA2PE6kz/ (7-slide carousel, media-understanding).
4. **Grace period for accidental sends** — For one-tap send/share actions, add a short
   (~5s) undo window instead of a confirm dialog; accidental-tap sending was the core flaw
   in a redesign critique of Instagram's Instant feature. Evidence: @abhidesigns__
   https://www.instagram.com/p/DYkCN_ED3cm/ (3,734 likes, media-understanding).
   Extends SKILL.md's undo-snackbar rule from delete/archive to sending.

### Scroll, homepage, and behaviour framing

5. **False floor + scroll signifiers** — A hero that exactly fills the viewport reads as
   "page ends here". Break the fold: let the next section peek, and make scroll cues
   unmissable (tiny dots/arrows are weak signifiers). Ship checklist: can users tell there
   is more, find the next action, recognise the pattern, see one focal point?
   Evidence: @gautam.designn https://www.instagram.com/p/DcOUI1Zk6tU/.
6. **Horizontal-scroll peek** — Hint sideways scrolling by cutting the last card/image
   half off the edge (or letting a chart run off-page); fully-contained rows hide content.
   Evidence: @appdesigntips caption, https://www.instagram.com/p/BbVixW1nRL5/ (screened
   account, rule itself is sound and absent from SKILL.md).
7. **Behaviour chain** — Design each flow as Arrival (where am I) → Orientation (what
   matters) → Decision (next step obvious) → Action (friction removed) → Confirmation
   (outcome proven). Evidence: @gautam.designn https://www.instagram.com/p/Dc_Ppy0E1Dv/.
8. **Pre-pixels checklist** — Before opening Figma answer: real problem, audience, business
   goal, what exists, user journey, simplest solution worth exploring. Evidence:
   @gautam.designn https://www.instagram.com/p/DgutXg1k8rC/; echoed by @uiux.build
   "7 things before your first screen" https://www.instagram.com/p/DgkvQ8UI34j/.

### Color workflow (more specific than 60-30-10)

9. **Grayscale first** — Build hierarchy in black/white/grey, add exactly one accent;
   if unsure, ship grayscale. Tint neutrals toward the brand hue instead of pure grey;
   steal palettes from nature photos; always test the palette in dark mode; the busier
   the layout, the more neutral the color. Evidence: @uiadrian
   https://www.instagram.com/p/DFDNivMNGja/ (3,159 likes; thumbnail visually read —
   same location screen in dark / light / purple-accent variants).
10. **Ready color pairs (from captions)** — @janm_ux: #3447AA + #FBEAEB, #9FE870 + #163300,
    #BDD9D7 + #03363D, #FCDB32 + dark navy (https://www.instagram.com/p/DQ2WeSGDOoc/).
    Brand hexes @uiux.build: Google Red #EA4335, Figma Purple #A259FF, Spotify Green
    #1DB954, Netflix Red #E50914, Microsoft Blue #00A4EF
    (https://www.instagram.com/p/DfmlTRMmitA/, media-understanding).
11. **Font shortlist** — Urbanist (geometric), DM Sans (playful), Manrope (medium weight),
    Outfit (sharp geometric), Public Sans (clean). Evidence: @uiadrian caption
    https://www.instagram.com/p/DKMeYjit9hQ/ (2,811 likes).

### Components with numbers

12. **Sidebar spec** — Expanded ~240px, collapsed rail ~80px, item height 40px
    (cover shows item 192x40 inside the expanded bar); structure: logo + collapse toggle,
    search, grouped main nav, secondary group, badges (e.g. Inbox 9+), CTA/usage card
    pinned bottom, workspace/settings last; collapsed rail needs hover tooltips and keeps
    the active-item highlight. Evidence: @janm_ux https://www.instagram.com/p/DQb-fxqDLdT/
    (2,749 likes; thumbnail visually read — expanded vs rail, tooltip, capacity card).
13. **Text-input anatomy** — Label, leading icon, input text, border, shortcut hint,
    trailing icon; design Placeholder / Filled / Focus / Disabled *and* an error variant
    of each; ship Medium + Large sizes as component properties (Figma props mapped 1:1
    to visual parts). Evidence: @janm_ux https://www.instagram.com/p/DQO52imDARF/.
14. **Form mechanics** — Only needed fields; correct keyboard per field (numeric vs email);
    real-time validation with specific messages ("Use only letters", not "Invalid");
    smart keyboard flow (auto-advance OTP boxes, Next/Done return keys); break long forms
    into steps with a progress bar. Evidence: @uiadrian https://www.instagram.com/p/DHlJUcSt2Yr/
    (1,836 likes, media-understanding slide list).
15. **Password UX** — Show/hide eye (already in references) plus: Caps-Lock warning inline,
    requirements shown before typing, errors that say how to fix. Evidence:
    @gautam.designn https://www.instagram.com/p/DaK-p8pk6sP/ (media-understanding).
16. **OTP sequence as a designed moment** — Masked destination ("code sent to ••• 0148"),
    one box per digit with accent glow when filled, auto-submit on last digit, explicit
    "Verifying…" state, then green check + confirmation sentence. Evidence:
    @alexbuildsui https://www.instagram.com/reel/DhCouS2JcCM/ (8,373 plays;
    thumbnail visually read — 4 glowing boxes over dark card).
17. **Flip-to-reveal sensitive data** — Payment card front shows masked number
    (•••• 7781); tap flips (3D rotateY) to reveal number/expiry/CVV on the back, so
    secrets are never on the resting screen. Evidence: @janm_ux
    https://www.instagram.com/reel/DhGWFcMsRyD/ (31,459 plays; thumbnail visually read —
    balance hierarchy with muted cents, delta pill, one filled "Top up" among ghost actions).
18. **Mobile screen set** — Splash simple and <3s; welcome = minimal branding 1-3s;
    login with social (Google/Apple) + split fields; biometric approval (Face ID/fingerprint)
    as its own screen; home designed for empty *and* content states; complex filters in a
    bottom sheet, not a new page; subscription = clear price + payment flow. Evidence:
    @janm_ux https://www.instagram.com/p/DPyYKRAjB6c/ and @uiadrian
    https://www.instagram.com/p/DHLan5TNq2j/ (3,565 likes).
19. **Icons support, never replace** — Keep one icon family/style per product
    (linear / bold / duocolor / bulk / broken / 3D / illustrated — pick one), pair with
    labels for anything non-obvious. Evidence: @janm_ux captions
    https://www.instagram.com/p/DQrbZBtjKqK/ and https://www.instagram.com/p/DYg2WBFDNVb/
    (media-understanding returned empty for the former; caption-level evidence).

### Motion (beyond ease-out 200-300ms)

20. **Animation-principles checklist** — Anticipation (small wind-up before the move),
    follow-through/overshoot (pull back, then shoot forward; the stop is quicker than the
    travel), squash-and-stretch for softness, arcs over straight lines, secondary action,
    exaggeration for errors (wrong passcode shakes the whole lock), origin awareness
    (menus grow from the tap point — already in SKILL.md), staging (one focal motion at a
    time; the different-looking option gets noticed), Fitts in motion (bigger target +
    nearer cursor = harder/faster hit). Evidence: @creative_vaani
    https://www.instagram.com/reel/DgNbUI4sowN/ (28,779 plays; on-screen text + transcript
    via media-understanding; thumbnail visually read).
21. **Interruptible, skippable, positive-ending motion** — Let users reverse an animation
    mid-flight by tapping again; skip/reduce repetitive animations on repeat visits;
    aim feedback motion at the user's current focus; end interactions on a success beat.
    Evidence: same @creative_vaani reel, media-understanding narrative.
22. **Motion workflow** — Generate 3 physics variants (elastic / magnetic / fluid) and
    choose, instead of hand-tuning one; audit screens for *purposeful* motion spots only;
    prefer preset libraries (position/scale/size/opacity) over manual keyframing; to copy
    a reference motion, analyse its easing + timing frame-by-frame and re-apply to your UI.
    Evidence: @janm_ux https://www.instagram.com/reel/DhBXd0GBuHx/ (19,777 plays) and
    https://www.instagram.com/reel/DhIZ9JoMC3r/ (20,995 plays).
23. **Motion reference sources** — 60fps.design (real app motion), motionsites.ai
    (animated websites), designspells.com (micro-interaction details), prompt-motion.com
    (product videos + prompts). Evidence: @janm_ux https://www.instagram.com/reel/DhLY34kx3hv/
    (55,304 plays, newest post in sample; thumbnail visually read).

### Data-dense product UI (coded demos)

24. **Live consequence preview** — Every action instantly re-derives the numbers it
    affects, shown before/after: recording a €195 payment drops balance €395 → €200;
    choosing a route shows "+€35, 20 min faster" and resulting gross profit before commit;
    dragging a shipment on the calendar confirms the new day inline; booking updates the
    weekly forecast. Evidence: @alexbuildsui https://www.instagram.com/reel/DhFIhHHCKEw/
    and https://www.instagram.com/reel/DhAAOrCCoPX/ (media-understanding on-screen text;
    dental thumbnail visually read — patient card / next appointment / balance / notes grid).
25. **Spatial selection for domain objects** — When the domain object is physical, let
    users manipulate it directly: rotate a 3D jaw, click a tooth to see its history, next
    step, and cost; switch surface/layer views. Evidence: @alexbuildsui dental CRM reel above.
26. **Frosted icon rail** — Translucent blurred vertical rail over imagery, active item
    in a filled pill, unread dot on inbox, expand chevron, theme toggle + avatar pinned
    bottom. Evidence: @alexbuildsui https://www.instagram.com/reel/Dg9hpHsJMzc/
    (thumbnail visually read).

### Surface effects and heroes

27. **Progressive blur card** — Base frame 320x440; blur ramps along the card so text
    stays legible over imagery (gradient-masked backdrop blur, not uniform frost).
    Evidence: @janm_ux https://www.instagram.com/p/DY9wMPGDDrH/ (media-understanding).
28. **Glass icon recipe** — Linear gradient base + glass effect tuned by refraction,
    depth, dispersion, frost, plus inner shadow; layer shapes for the glyph.
    Evidence: @creative_vaani https://www.instagram.com/p/DcqsSGijE4m/.
    (SKILL.md mentions glassmorphism only as a trend style; parameters are new.)
29. **3D-product hero** — Generate/texture the product asset (8K texture for realism),
    build the page experience around the single hero object with a two-word claim
    ("Sound. Redefined."); scroll-driven construction timelapse for architecture
    (foundation → walls → cladding → landscaping) under a static headline.
    Caution: heavy assets — needs performance budget + reduced-motion fallback.
    Evidence: @uiux.build https://www.instagram.com/reel/Ddb05G8t5dI/ (10,785 plays) and
    https://www.instagram.com/reel/DfwcOjiBgf7/ (thumbnail visually read).

### Process / handoff

30. **15-point pre-handoff checklist** — Typography, spacing, color consistency;
    components, states, icons; navigation, flows, error handling; responsive layouts,
    accessibility, content overflow (long names/empty data); layer organisation,
    assets/specs, prototype + documentation. Evidence: @uiux.build 2026-12-17
    "15 things every UI designer should know" carousel (media-understanding, 7 slides).
31. **Dashboard layout** — Grids + widgets, F-pattern reading order, charts subordinate
    to KPI widgets. Evidence: @janm_ux caption https://www.instagram.com/p/DRUlPccDKgY/
    (1,850 likes; media-understanding empty — caption-level, lower confidence).

## Thumbnails saved (20) in `../screenshots/`

janm-ux-motion-inspiration-sites.jpg, janm-ux-flip-card-interaction.jpg,
janm-ux-recreate-motion-skill.jpg, janm-ux-figma-motion-tips.jpg,
janm-ux-sidebar-structure.jpg, janm-ux-text-inputs.jpg,
uiadrian-colors-grayscale-first.jpg, uiadrian-forms-in-ui.jpg,
gautam-designn-disabled-buttons.jpg, gautam-designn-password-ux.jpg,
gautam-designn-homepage-mistakes.jpg, abhidesigns-error-prevention-usb.jpg,
creative-vaani-19-ux-animation-principles.jpg, alexbuildsui-otp-verification.jpg,
alexbuildsui-dental-crm-3d.jpg, alexbuildsui-freight-crm-route.jpg,
alexbuildsui-frosted-sidebar-dark-mode.jpg, uiux-build-3d-product-hero.jpg,
uiux-build-scroll-architecture.jpg, ui-gradient-jakobs-law-save-cancel.jpg

Visually read: flip-card, sidebar, colors, disabled-buttons, error-prevention,
19-principles, OTP, Jakob's-law, frosted-rail, scroll-architecture, motion-sites,
dental-CRM (12 of 20). Reel thumbnails are mostly 1080x1920; carousel covers 1080x1350.

## Motion frames (ffmpeg)

Not extracted: no video URLs were available. `posts`/`media-understanding` return no
media URLs, and `hatch-zeitgeist --raw` returned `media: null` for all 20 items
(thumbnail_url only). Start/mid/end frame extraction would need a browser task to
surface direct video URLs for the motion reels (flip-card, OTP, 19-principles,
scroll-architecture are the best candidates).

## Caveats

- `posts --limit 25` returned 50-75 rows including collabs; analysis capped at first
  30 own posts per account, so "top" means top of that sample, not all-time.
- Some media-understanding calls returned empty narrative (janm_ux dashboards, color
  combos, icons) — those rules are caption-level and flagged as such.
- @gautam.designn rows had null likes in the API response; ranking there is by topic.
- Follower/play counts are as returned 2026-12-21 IST; several accounts post
  AI-tool content alongside UI/UX — only UI/UX-rule content was mined.
