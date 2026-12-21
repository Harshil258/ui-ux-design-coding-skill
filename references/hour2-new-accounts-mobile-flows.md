# Hour 2 — New accounts, mobile app end-to-end flows

Date: 2026-12-21 IST. Method: `instagram-cli account-search` (8 queries: "mobile app ui",
"ux design", "app onboarding", "product design", "ui ux designer", "app design",
"mobile design", "ux tips"; no 429), `posts --limit 25 --post-types POST,REEL` on 16
screened accounts (API returned 25–75 rows incl. collabs; first 25 own posts analyzed),
`media-understanding` on 32 relevant items in 4 batches, 18 thumbnails saved as
`screenshots/hour2-*.jpg` (via `hatch-zeitgeist --post-url --raw` thumbnail_url; 7 retained
thumbnails visually read). Rules checked against `../SKILL.md` + hour-1 reference; only
new or materially more specific rules listed. Where a rule is a synthesis for a flow the
posts only touch (paywall, permission priming, bottom sheet), it is labelled
**[synthesis]** and anchored to the nearest evidence — do not cite it as creator-stated.

## Accounts kept (8 new, none previously studied)

| Account | Followers | Posts analyzed | Focus | Top relevant item |
|---|---:|---:|---|---|
| @xitij | 244,621 | 25 | App icons, app concepts, Figma→app workflow | Spider-Man app icon, 9,492 likes |
| @uiuxcreative | 164,542 | 25 | Product design, type/color systems | Font-pairing post (caption-level) |
| @ux.alok | 137,476 | 25 | AI/product, Liquid Glass, dark-UX critique | Liquid Glass in Figma, 1,370 likes |
| @flutterdaily | 105,737 | 25 | Coded Flutter/SwiftUI/RN UI + motion demos | Smooth-animations fitness app, 667 likes |
| @ui.pixel | 87,619 | 25 | Mobile UI inspiration reposts (onboarding/signup labelled) | Insurance/plant-care app mockups, 453 likes |
| @ux_meta | 92,582 | 17 own in sample | Agency app concepts (sleep, VPN), dashboard UX | Sleep-tracking calm UI, 46 likes |
| @ux_coach | 31,341 | 25 | UX principles/typography/psychology carousels | Typography rules, 134 likes |
| @uiuxdailytips | 298,708 | 25 | Design inspiration reposts | Caption-thin; used only as screening evidence |

Screened/rejected: @mobileapp.ui (472, dead 2023), @onboardings (0 posts), @theuxdj
(6,846, last 2024-09), @weekendux1 (536), @ux.tips (150, 2019), @simply_ux (52, 2019),
@appdesign.dev (524, 2021), @mansi.uiux (67, portfolio only). Note: "app onboarding"
search returned clinic/client-onboarding SaaS, not design accounts — query is polluted.

## Motion frames (ffmpeg)

**No video URL was available — explicitly.** `posts` rows expose no thumbnail or video
field (keys: caption, likes, media_type, url, … only); `media-understanding`
`unified_media` has no media URLs (children are media_id+type only);
`hatch-zeitgeist --raw` returns `thumbnail_url` only. So start/mid/end frame extraction
was impossible this hour too; 18 thumbnails are the frame evidence. Best motion
candidates for a future browser extraction: @flutterdaily profile-update Lottie
(11s video), animated drawer, theme picker, 3D depth card.

---

## New rules

### Flow-level (onboarding, checkout, paywall, permission)

1. **Confusion budget, not click budget** — Definition: a flow passes if at every step
   the user can answer "what is happening / am I in control / what next" without
   thinking. Why: users notice friction, not step count; a clear 5-step flow beats a
   confusing 2-step flow in testing. Exact values: 1 decision per screen in onboarding/
   auth/paywall; progress indicator always visible (dots or bar, current step filled);
   back/cancel reachable on every step; total time stated or <60s for signup.
   Example: split OTP → profile → permission into 3 labelled steps instead of one
   mega-form. Proof: @ux_coach https://www.instagram.com/p/DeqpR2Gn43q/ +
   `hour2-uxcoach-clicks-vs-confusion.jpg`.
2. **No hidden fees behind tooltips (dark-UX test)** — Definition: every charge that
   affects the total is a visible line item in the bill summary; nothing material lives
   only inside a tooltip/pop-up. Why: hurried mobile users never tap tooltips; hidden
   handling fees read as deception and kill trust/repeat orders. Exact values: fee
   lines ≥13px, same column alignment as total; "To Pay" = sum of visible lines,
   checkable by eye; savings shown next to total, not instead of fees. Example:
   Blinkit/Swiggy show handling+delivery inline; Zepto hid ₹16.99 item-handling inside
   a pop-up (total ₹151.99). Proof: @ux.alok https://www.instagram.com/p/DGU7pt-TrZg/ +
   `hour2-uxalok-dark-ux-hidden-fees.jpg` (visually read, 3-app comparison).
3. **Express checkout first on mobile** — Definition: wallet/express payment
   (Apple Pay / Google Pay / Shop Pay) is the first, largest option; card form is the
   fallback. Why: most commerce is mobile; typing card details is the top abandonment
   point. Exact values: express button 48–56px tall, full-width minus 16px margins,
   above the fold; slide-to-pay or one-tap confirm with total inside the button
   ("Slide to Pay | ₹125"). Example: Swiggy checkout in proof image. Proof:
   @ux_meta https://www.instagram.com/p/DWRbbYXiCBI/ (media-understanding) +
   `hour2-uxalok-dark-ux-hidden-fees.jpg`.
4. **Paywall = bill summary, not ad** [synthesis from rules 2–3 + SKILL.md pricing] —
   Definition: paywall shows plan, period, exact renewal price/date, trial end date,
   and cancel path on the same screen as the CTA. Why: hidden renewal terms are the
   subscription equivalent of hidden handling fees. Exact values: price ≥24px semibold,
   per-month equivalent next to annual total, "Renews ₹X on <date>. Cancel anytime in
   Settings" ≥13px directly under CTA, close (×) ≥44pt top corner, restore-purchases
   link visible without scrolling. Example: "₹1,499/year (₹125/mo) · 7-day free trial
   ends 28 Dec · then auto-renews". Proof: synthesis; nearest evidence rule 2 image.
5. **Permission priming before the OS prompt** [synthesis] — Definition: an in-app
   pre-prompt explains the benefit with a concrete example, then triggers the system
   dialog only on affirmative tap. Why: OS prompts are one-shot (iOS); a cold prompt
   wastes the only chance. Exact values: one permission per screen, benefit headline
   ≤6 words, example notification card shown at real size, primary "Turn on" + quiet
   "Not now" (never pre-checked tricks), ask only after first value moment (first
   order/workout saved), never on first launch. Example: sleep app asks after first
   night tracked, showing "7:00 AM · You slept 7h 40m". Proof: synthesis; calm-state
   framing from @ux_meta sleep post below.
6. **Onboarding screens sell the outcome, one per screen** — Definition: each
   onboarding card = one outcome + one visual + ≤2 lines; signup is a separate,
   minimal screen after value is shown. Why: feature lists don't convert; labelled
   "onboarding/signup" inspiration posts consistently pair a home/outcome mockup with
   a clean auth screen, not a form wall. Exact values: 3 cards max, headline 24–28px,
   body 14–16px ≤90 chars, dots + Skip (44pt) + full-width 48px CTA, guest/"Explore
   first" path when content allows. Example: CITYFIT dark onboarding "SET THE TONE.
   OWN THE PACE." then home feed. Proof: @ui.pixel https://www.instagram.com/p/DWlp_9KCYS4/
   and https://www.instagram.com/p/DT7ZpzuCQVG/ (media-understanding; thumbnails for
   this account returned only its logo, so no screenshot kept — stated gap).

### States: empty, loading, error, success

7. **Empty state = next action, never "No data yet"** — Definition: every empty
   surface names what belongs there, why it's empty, and offers the creating action.
   Why: generic empties are one of the 3 dashboard killers (with visual noise, no
   next action); first-run home is an empty state, not an error. Exact values:
   illustration/icon ≤120px, headline 18px, one line 14px muted, one filled CTA 48px;
   keep surrounding chrome (tabs, headers) visible so location is clear. Example:
   "No workouts yet — your first plan takes 2 minutes [Create plan]". Proof:
   @ux_meta https://www.instagram.com/p/DW1Wnhviq79/ +
   `hour2-uxmeta-dashboard-empty-states.jpg`.
8. **Named loading for profile/account updates** — Definition: long operations show
   an animated, labelled progress state tied to the object ("Profile update in
   progress… Please Wait" with scanning silhouette), not a bare spinner. Why: unnamed
   waits feel like hangs; object-tied animation proves the right thing is happening.
   Exact values: show after 300ms, minimum display 500ms to avoid flicker, Lottie/
   native animation ≤200KB, success morph (check) 200ms + 400ms hold before navigate,
   error state with Retry in place. Example: Flutter+Lottie profile update, same
   component iOS+Android. Proof: @flutterdaily https://www.instagram.com/p/DWAyfS9j1J9/
   + `hour2-flutterdaily-profile-update-lottie.jpg`.
9. **Live-updating numbers must not jitter** — Definition: dashboards that refresh
   values animate/count to the new number in place; layout never shifts. Why: sleep/
   health/finance numbers updating live build trust; jumping layout destroys it.
   Exact values: tabular figures, fixed-width number slots, count animation 300–500ms
   ease-out, update at most 1×/s for ambient metrics. Example: Sleepy overview cards
   (heart 54, quality 48, depth 42, stress 14) update in place over a calm timeline.
   Proof: @ux_meta https://www.instagram.com/p/DZNASehihsw/ +
   `hour2-uxmeta-sleep-tracking-calm.jpg` (visually read).
10. **Calm-by-default for health/night apps** — Definition: low-stimulation palette,
    one accent per metric card, toggles for ambient features grouped with the metric
    they affect. Why: bedtime/health contexts punish bright noise; grouped controls
    (snoring toggle, rain-sound picker) keep settings discoverable in context instead
    of a buried settings page. Exact values: metric cards radius 16–20px, big number
    ≥28px, label 12–13px, selected chip filled accent, toggle row ≥48px. Proof: same
    sleep post/image as rule 9.

### Components & gestures

11. **Theme/appearance picker as swipeable cards** — Definition: appearance choices
    are large preview cards in a horizontal pager; the whole screen re-themes live as
    you swipe. Why: users judge themes by feel, not names; live preview removes
    guesswork. Exact values: card ~80% width with next card peeking (scroll
    signifier), palette dots (3) top-right of card, index "01" + name 24px + descriptor
    14px muted, page dots below, sticky 52px pill CTA "Save Theme" — enabled only when
    selection differs from saved. Example: Winter/Night/Sunset/Forest picker.
    Proof: @flutterdaily https://www.instagram.com/p/DVNQEJiiISm/ +
    `hour2-flutterdaily-theme-picker-swiftui.jpg` (visually read).
12. **Drawer vs bottom tabs: one primary nav** — Definition: pick bottom tabs (4–5,
    frequent) OR animated drawer (secondary-heavy apps); don't ship both as equals.
    Why: duplicate nav splits muscle memory. Exact values: drawer width 280–320px,
    slide 250–300ms ease-out with scrim 40%, edge-swipe to open, active item filled
    pill; FAB (56px) only for the single create action, above tab bar, not covering
    content rows. Example: crypto portfolio — purple balance card, Deposit/Withdraw/
    Swap trio, market cards peeking right, 5-tab bar + FAB. Proof:
    @flutterdaily https://www.instagram.com/p/DVh6yg1E9w5/ +
    `hour2-flutterdaily-animated-drawer.jpg` (visually read).
13. **Card → detail shared-element for redeemable items** — Definition: tapping a
    coupon/ticket card expands it to full screen revealing barcode/expiry; back
    reverses to the grid position. Why: the object identity is preserved; users
    scanning at a counter need the barcode state fast. Exact values: grid 2 columns,
    card radius 16px, expand 300ms ease-out, barcode ≥240px wide with quiet zone,
    expiry + terms ≥13px on detail, brightness boost on barcode screen [synthesis].
    Proof: @flutterdaily https://www.instagram.com/p/DWF7bQpD2DS/ +
    `hour2-flutterdaily-coupon-redeem.jpg`.
14. **Bottom sheet for contextual actions** [synthesis, extends SKILL.md sheet spec] —
    Definition: filters, share, sort, and item actions open a sheet over context;
    full pages only for multi-step tasks. Exact values: grab handle 36×5px radius
    pill, top radius 20–24px, detents ~50% / 90%, drag-dismiss with velocity,
    scrim tap dismisses, destructive action last and red, rows ≥52px with icon+label.
    Proof: synthesis; sheet motion spec already in SKILL.md table.
15. **One-tap core action for utility apps** — Definition: single-purpose apps
    (VPN, recorder, flashlight) put one huge stateful control center-screen; status
    is readable at arm's length. Why: the job is binary (protected/not); burying it
    in menus fails the glance test. Exact values: primary control ≥120px diameter,
    status word ≥20px ("Protected"/"Connected & Safe") + timer tabular, server/
    location row below, settings gear top-right 44pt. Proof: @ux_meta
    https://www.instagram.com/p/DY4o-TcClSR/ + `hour2-uxmeta-vpn-effortless.jpg`
    (visually read).
16. **3D depth card: tilt budget** — Definition: pointer/gyro tilt rotates a card in
    3D with layered depth; effect is decorative, content stays readable. Exact
    values: rotateX/Y ≤10°, perspective ~800–1000px, spring return 300ms, layers
    translateZ 0/20/40px, disable under reduced-motion and on low-end devices,
    never tilt text-heavy cards. Proof: @flutterdaily
    https://www.instagram.com/p/DSbjLDFE5Lc/ + `hour2-flutterdaily-3d-depth-card.jpg`.

### App icon & splash

17. **App icon: one glyph, full-bleed, construction-tested** — Definition: a single
    bold symbol fills the squircle; detail is texture, not information. Why: icons
    are judged at 60pt on a busy home screen; multi-element icons vanish. Exact
    values: glyph occupies 60–80% of canvas, ≤3 colors, no text, test at 60/40/29pt
    and in grayscale, keep safe margin ~10% from edges, design construction geometry
    first (guides) then texture/gloss. Example: Spider-Man eye lens on red web
    texture (9,492 likes); Ben 10 Omnitrix hourglass in black ring. Proof: @xitij
    https://www.instagram.com/p/Db7XOJ8jMl6/ + `hour2-xitij-spiderman-app-icon.jpg`,
    https://www.instagram.com/p/Dcs_UTNjPWE/ + `hour2-xitij-ben10-app-icon.jpg`
    (both visually read).
18. **Splash = icon continuity** [synthesis] — Definition: launch screen is the icon
    glyph centered on the app's background color, morphing into first screen; no
    logo-plus-tagline poster. Exact values: glyph 96–120px, bg = first-screen bg
    (no white flash in dark mode), visible <1s ideally, never add artificial delay,
    no spinner on splash. Proof: synthesis from rule 17 + SKILL.md splash <3s.

### Typography & psychology (mobile-specific numbers)

19. **Mobile type floor and measure** — Definition: body text never below 16pt on
    mobile; lines capped for scanning. Why: small/low-contrast text is the top
    typography conversion killer; users scan, not read. Exact values: body ≥16pt,
    line-height 140–180%, line length ≤70–80 chars (mobile: full width minus 32px
    margins naturally satisfies), 1–2 font families max, hierarchy by size+weight+
    color together. Proof: @ux_coach https://www.instagram.com/p/DOiuHiwjYB1/ +
    `hour2-uxcoach-typography-rules.jpg`; mistakes version
    https://www.instagram.com/p/DPvYRADjU4W/.
20. **Centered text only in narrow cases** — Definition: center-align only short
    display text (hero, quote, testimonial, empty state); body copy left-aligned.
    Why: centered paragraphs create hourglass/funnel/orphan rag that breaks scanning.
    Exact values: centered blocks ≤2–3 lines, even line lengths (no orphan word),
    left-align anything ≥4 lines or with links/lists. Proof: @xitij
    https://www.instagram.com/p/DIBoKnXz6zi/ + `hour2-xitij-center-align-text.jpg`.
21. **Psychology levers with an ethics line** — Definition: bandwagon (ratings/
    counts near CTA), Zeigarnik (progress bars/checklists for unfinished setup),
    serial position (key actions first/last in lists), peak-end (delight at success
    moment + final screen). Why: these decide mobile conversion; used to trick,
    they become dark UX (rule 2). Exact values: setup checklist 3–5 items with %
    complete, rating shown with count ("4.8 · 12k"), success screen is a designed
    peak (animation + next action), never fake scarcity/countdowns. Proof:
    @ux_coach https://www.instagram.com/p/DPq0bhaDT6o/ +
    `hour2-uxcoach-psychology-biases.jpg`.
22. **Color = strategy map** — Definition: assign hues jobs before decorating:
    blue trust/calm (finance, VPN, health), green growth/success, red urgency/
    destructive only, purple premium/creative, yellow attention sparingly. Why:
    color steers decisions faster than copy; random palettes send mixed signals.
    Exact values: one job per hue per app, accent ≤10% of pixels (60-30-10),
    destructive red never reused as brand CTA. Proof: @ux_coach
    https://www.instagram.com/p/DP8JX-hDWEN/ (media-understanding).
23. **Font pairing for product systems** — Definition: humanist sans for UI +
    editorial serif for display/long-form. Example: Proxima Nova × Freight Text;
    dark-olive #556B2F as earthy brand neutral. Proof: @uiuxcreative
    https://www.instagram.com/p/DgaQXcgx1Wr/ and https://www.instagram.com/p/Df7QoX7M8g_/
    (caption/media-understanding level, lower confidence).

### Handoff & build

24. **Handoff = flows + states + prototype, not screens** — Definition: deliver
    organized flow sections (onboarding/discovery/checkout), annotations for
    behavior/edge cases, component states, 5 UI states per screen (ideal, loading,
    empty, error, partial/success), and a clickable prototype. Why: screens thrown
    over the fence create endless back-and-forth; states are where builds break.
    Exact values: every screen ships the 5 states or an explicit "n/a", annotations
    on every non-obvious interaction, tokens named not hex-sprayed. Proof:
    @ux_coach https://www.instagram.com/p/DPGLevcjRqo/ +
    `hour2-uxcoach-handoff-checklist.jpg`.
25. **Liquid Glass parameters** — Definition: glass material tuned by 5 knobs —
    light, refraction, depth, dispersion, frost. Why: uniform frost looks cheap;
    refraction/dispersion sell thickness. Exact values: use platform material
    (iOS Liquid Glass / Figma Glass effect) instead of hand-rolled blur where
    available, keep text on glass ≥4.5:1, fallback solid surface for
    reduced-transparency. Proof: @ux.alok https://www.instagram.com/p/DMOC76iTLIp/ +
    `hour2-uxalok-liquid-glass-figma.jpg`; WWDC context
    https://www.instagram.com/p/DZViHf1Ewyy/.
26. **Design-to-app prompt spec** — Definition: when generating app code from a
    design, brief per screen: purpose, target user, functionality, aesthetics,
    platform conventions. Why: frame-only prompts produce pretty dead screens.
    Exact values: one screen per iteration, attach frame + written spec, iterate
    screen-by-screen, verify on simulator at real size. Proof: @xitij
    https://www.instagram.com/p/DYhgkGWk6Sp/ (media-understanding).

## Thumbnails saved (18) in `../screenshots/`

hour2-flutterdaily-{smooth-animations-fitness,profile-update-lottie,animated-drawer,
theme-picker-swiftui,3d-depth-card,coupon-redeem}.jpg,
hour2-uxalok-{liquid-glass-figma,dark-ux-hidden-fees}.jpg,
hour2-uxcoach-{clicks-vs-confusion,typography-rules,psychology-biases,handoff-checklist}.jpg,
hour2-uxmeta-{sleep-tracking-calm,vpn-effortless,dashboard-empty-states}.jpg,
hour2-xitij-{spiderman-app-icon,ben10-app-icon,center-align-text}.jpg.
Visually read: spiderman icon, ben10 icon, sleep dashboard, animated drawer,
dark-UX fees, theme picker, VPN (7). @ui.pixel thumbnails returned its profile logo
instead of post art (verified visually) — deleted, not counted.

## Gaps remaining

- No direct evidence this hour for: OTP/auth detail (hour-1 covers), paywall screens,
  notification priming, bottom-sheet/gesture specs, settings architecture — rules
  4/5/14/18 are labelled synthesis and need primary sources (Apple HIG / Material 3 /
  dedicated accounts) in a later hour.
- Motion frames still blocked: no video URLs from any API surface tried.
- @uiuxdailytips/@ui.pixel are repost accounts; captions carry no rules — value is
  visual only, and thumbnail extraction failed for @ui.pixel.
