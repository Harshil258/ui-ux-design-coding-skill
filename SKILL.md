# UI/UX Design Coding

Use when building, coding, or reviewing any app screen, website, dashboard, widget, form, or interface. This is a complete design system distilled from deep study of 40+ UI/UX accounts (original catalogue 104 posts/60 deep-analyzed, plus 8 new accounts per polish hour) and official Apple HIG / Material 3 / WCAG sources; 122 proof frames in `screenshots/`. Detailed pattern catalogs live in `references/`.

## Design tokens (start every project here)

```css
:root{
  /* spacing: 8pt grid, only these values */
  --s1:8px; --s2:16px; --s3:24px; --s4:32px; --s5:40px; --s6:48px;
  --margin:16px;            /* one screen margin, every side */
  --card-pad:24px;          /* card padding, equal all sides */
  /* radius: nested rule outer = inner + padding */
  --r-sm:8px; --r-md:12px; --r-lg:16px; --r-xl:20px; --r-pill:999px;
  /* type scale */
  --t-caption:12px; --t-label:13px; --t-body:14px; --t-body-lg:16px;
  --t-title:18px; --t-h:24px; --t-display:31px;
  /* motion */
  --dur-fast:150ms; --dur:200ms; --dur-slow:300ms;
  --ease:cubic-bezier(.22,1,.36,1); /* ease-out, never linear */
  --press-scale:.96; --stagger:40ms;
  /* targets */
  --tap:48px; --tap-min:44px;
  /* color roles (60-30-10) */
  --bg:#F7F8FA; --surface:#FFFFFF; --ink:#14181F; --muted:#6B7280;
  --accent:#2563EB; --danger:#DC2626; --success:#15803D;
  --border:rgba(20,24,31,.08);
  --shadow:0 8px 24px rgba(20,24,31,.08);
}
[data-theme=dark]{
  --bg:#0E1116; /* near-black, never pure #000 */
  --surface:#171C24; --ink:#F2F4F7; --muted:#A0A6AE;
  --border:rgba(255,255,255,.08);
  --shadow:0 8px 24px rgba(0,0,0,.4);
}
```

Tailwind mapping: spacing `2,4,6,8,10,12` (=8–48px), `p-6` cards, `m-4` margins, `rounded-xl/2xl`, `h-12` buttons, `text-xs/sm/base/lg/xl/2xl`, `duration-200 ease-out`, `active:scale-[.96]`, `gap-2` in-group / `gap-6` between groups.
React Native: same numbers as dp; `Pressable` with scale .96 on press; safe-area margin 16.

## The repeated system (evidence: recurs across the catalogue)

1. **8pt grid** — every gap/padding/size snaps to 8/16/24 (multiples of 8). Random numbers = messy.
2. **Grouping by distance** — 8px inside a group, 24px between groups. Hierarchy without lines.
3. **One margin** — 16px everywhere; everything aligns to one line.
4. **Equal padding** — cards 24px all sides; unequal padding looks amateur instantly.
5. **Nested radius** — outer radius = inner radius + padding between them.
6. **One primary action** — if every button shouts, nobody knows where to click. One filled accent button per view; secondary = outline/ghost; destructive = red, clearly separated.
7. **Tap targets** — 48px tall buttons, ≥8px apart; minimum 44pt anywhere.
8. **60-30-10 color** — 60% ground (warm cream or near-black, never pure white/black), 30% anchor/structure (opposite value, text-safe ≥7:1), 10% ONE accent (≤5% in dense app UI) on focal/CTA only. Two colors do 90%, accent 10% creates desire. Accent modes: complementary=warm bold/energy, saturated same-family=luxury, hot hue on achromatic=rescue. Full 21-palette catalog + contrast proof: `references/color-combinations-complete-catalog.md`.
9. **Quiet secondary layer** — labels, headers, metadata in muted grey, smaller; content carries contrast. Table headers quiet, not bold-black.
10. **No pure colors** — no pure #000 background, no pure saturated chart colors in dark mode (soften: #FF1744→#FB7185, #00E676→#5EEAD4; grid lines ~7% white).
11. **Soft depth** — 1px subtle border + soft tinted shadow; expensive look = restraint, not heavy shadows.
12. **Motion with physics** — ease-out, 200–300ms, press scale 0.96, stagger list items 40ms, elements open from the tapped element, animate gaps closing on delete. Never linear, never instant pop-in.
13. **Skeleton over spinner for feeds** — skeleton screens for content lists; spinners only for short actions.
14. **User control** — "Load more" beats infinite scroll for control; badges inform with zero interruption; undo snackbar beats confirm dialogs for reversible actions.
15. **Contrast ≥4.5:1** (WCAG AA) for text; never encode state by color alone (toggle gets check icon, error gets text).

## Components

### Buttons
- Touch target ≥48px (visual container may be 40dp M3 S default; five-size scale XS32/S40/M56/L96/XL136 verified 2026-12-24), radius 12–16px (pill for chips), label = verb + object ("Book Tue 8, 10:00", "Delete account" / "Keep", never Yes/No).
- Hierarchy: primary filled accent → secondary outline → tertiary text/ghost. Price/total sits under or inside the primary CTA on checkout.
- Sticky primary CTA at bottom on mobile flows. Disabled state: muted, still readable, explain why nearby.
- Trend styles (use sparingly, one per app): glassmorphism, soft 3D, gradient, outline-glow. Consistency beats novelty.

### Cards
- Padding 24px, radius 16–20px, image radius = card radius − padding gap (nested rule).
- Order: image → title (18px semibold) → meta (13–14px muted) → rating/price (price bold) → actions.
- One card = one idea; whole card tappable when it navigates; actions inside don't fight the card tap.
- Expensive look: more whitespace, fewer borders, one accent, aligned baselines.

### Forms & inputs
- Label 13px above field; field height ≥48px; 16px gap between fields; focus = 2px accent ring + 4px soft halo.
- Inline errors under the field, in text (not color only), as the user leaves the field.
- Toggles: ~200ms ease-out thumb slide, check icon in ON state, whole row tappable.
- Sliders: 44pt thumb, value label visible, filled track = accent, rest = muted.
- Reduce choices (Hick's Law): 12 options ≈ 2× decision time of 3. Group, default, or step the form.

### Navigation
- Mobile: bottom tab bar 4–5 items, icon + label, active = accent + filled icon; hide chrome on scroll down, reveal on scroll up.
- Side nav (web/app): overlay (temporary), push (content shifts), rail (icons), expanded — pick by screen width and frequency.
- Full-screen menu for brand moments: big type (31px+), staggered entrance 40ms.
- Page transitions: slide for hierarchy depth, fade for peers, shared-element for detail. 200–300ms ease-out.

### Tables & charts
- Quiet header (muted, 13px), row padding 16px, numbers right-aligned, tabular figures.
- Drop vertical gridlines; zebra or hairline separators only; highlight the one column that matters.
- Charts: one accent series, rest grey; direct labels over legends; dark-mode softened palette (above).

### Loading, notifications, pagination
- Skeleton matching final layout for feeds/cards; typing dots / progress for chat & uploads; never block whole screen for partial data.
- Toast/snackbar with Undo for delete/archive; badge counts for passive info; push only for time-sensitive, with streak/value framing.
- Pagination: load-more button or infinite with position memory; progress dots/bars for onboarding steps.

### Dark mode
- Don't invert. Near-black bg (#0E1116), raised surface lighter than bg, muted text #A0A6AE, accent slightly desaturated/lightened, shadows become borders/glow.
- Elevation = lighter surface, not bigger shadow.

### Landing / pricing / conversion
- Hero animation <1s, one message, one CTA; social proof near CTA.
- Pricing: 2–3 cards, middle highlighted, saving shown on annual, 18px corners, price under button, feature list scannable.
- 60-30-10 with accent reserved for CTA + key numbers.

## Motion catalog (pick, don't stack)
Scroll: fade-up, blur-in, zoom-out, parallax, sticky-stack, horizontal pan, text reveal, image scale. Transitions: slide, fade, morph/shared, circular reveal, flip. Micro: press .96, icon morph, bell ring, heart burst, toggle slide, delete collapse. Rule: motion explains where things came from/went; decoration-only motion gets cut. Respect `prefers-reduced-motion`.

## Process for agents — designer thought process (requirement first)
Full process + proven examples + decision record: `references/designer-thought-process.md`. A designer is not who just makes designs; a designer understands the app's requirement and what the user is thinking, then designs accordingly.
1. **Requirement sentence** per screen: who, in what state (returning/first-time), must accomplish what, how fast, what the business must also get. No requirement sentence = no design yet.
2. **User thought model**: first glance ("what do I look at first?" — exactly one worker element, blur test), first tap (primary verb, thumb-reachable, user's words not system's), repeat ("how fast can I redo yesterday's task?" — recents/favourites/repeat above discovery; personalise content, never position). Name the fear on this screen; put reassurance beside its verb (price+ETA, size+stock+returns, balance beside Pay).
3. **Competition budget**: demote before you add — shrink logo/hero/balance/promo to fund the task; ≤1 saturated hero + ≤1 primary CTA per viewport; brand colour = structure, neutral on content; chrome lightest; background = emotion (~10% attention), text = clarity (~45%); promo settles last.
4. **Settling order**: state → personal → discovery → promotion → exhaustive; verbs ≠ state ≠ records, never interleaved; first actionable item above the fold; no empty labelled sections at cold start; ≤2 fields before the task, confirm-don't-fill, recents before keyboard, optional legs on demand.
5. Then tokens, layout grid, components, motion (motion explains origin/destination; state swaps in place in a stable frame).
6. **Reuse proven experience**: retrieve the closest analogue from `references/designer-thought-process.md` §2 before designing; adapt its reasoning, don't copy its look. Write the decision record (§4 there) per screen so the next UI starts sharper.
7. Before/after test: same content/colors, spacing-only fix should already look clean.
8. Review rubric — score each: requirement met? one worker element? spacing scale respected? one primary action? grouping clear? contrast AA on the pair actually stacked? targets ≥44? motion ease-out 200–300ms? dark mode not inverted? empty/loading/error states designed?
9. States are mandatory: default, hover, focus-visible, active, disabled, loading, empty, error, success.
10. **Learning rule**: new evidence enters only by watching + listening (download video, read frames, transcribe voiceover, extract requirement → user thought → decision → tradeoff). Caption-only reading is not learning; mark [O] only what frames/voice/docs show.
11. **Self-review gate**: score /20 (thought-process §7) before output; <16 revise, any 0 on requirement/worker/user-thought/demotion/state-beside-verb blocks. Record score + decision record.
12. **Daily auto-improve**: backlog first (re-watch caption-read accounts, redesign-studio download retry), then new accounts; sequential downloads, respect 429/login-wall never bypass, dedupe reposts, correct old refs where frames contradict captions, rebuild + push + report exact watched/listened counts.

## References
- `references/patterns-navigation-motion-components.md` — navigation/motion/component catalogs (264 rules)
- `references/color-forms-tools-process.md` — palettes with hex, forms, tools, AI workflow (247 rules)
- `references/palettes-landing-conversion.md` — landing/pricing/scroll effects (112 rules)
- `references/hour1-new-accounts.md` … `references/hour5-new-accounts-*.md` — 40 accounts beyond the original catalogue, rules with proof frames, [P] primary / [S] synthesis
- `references/hour3-new-accounts-paywall-fintech-health.md`, `references/hour4-new-accounts-commerce-social-ai-maps.md` + `references/hour4-authoritative-commerce-ai-maps-skills.md`, `references/hour5-authoritative-notifications-widgets-accessibility.md` — flow evidence + official-source verification (unverified flagged)
- `references/hour4-eval-results.md`, `references/hour5-eval-sharpening.md` — eval runs, sharpening audit, fresh-context protocol
- `references/hour2-platform-specs-ios-android.md` — verified Apple HIG + Material 3 numeric specs, unverified items flagged
- `references/component-code-recipes.md` — component anatomy/states/code in 5 stacks, OTP + flip-card frame sequences
- `references/hour2-skill-engineering.md` + `scripts/` (contrast, token lint) + `evals/` — skill structure, tested checkers, eval protocol
- `references/ride-hailing-map-flutter.md` — ride-hailing map/sheet/tiers/tracking flow + Flutter implementation (added 2026-12-21)
- `references/fashion-variant-picker-commerce.md` — size/color variant picker states, stock honesty, sticky Add-to-Bag bar, before/after audit method (added 2026-12-21)
- `references/flutter-animation-settling-complete-account.md` — complete 80-reel Flutter account: animation grammar, settling system, choreography recipes, per-reel appendix (added 2026-12-21)
- `references/daily-2026-12-22-adaptive-headless-microinteractions.md` — window size classes/canonical layouts/predictive back/M3 Expressive [V], headless detent sheets + shadcn roles/contrast traps [O], nav species/like grammar/swipe-to-confirm (added 2026-12-22)
- `references/daily-2026-12-23-optical-spacing-expressive-chrome.md` — optical spacing, curation correction, expressive chrome, verified elevation/nav values (added 2026-12-23)
- `references/daily-2026-12-24-surface-cost-springs-expressive-controls.md` — card surface cost, colour-removal order, spacing ratio, verified spring tokens + text-field MinHeight, expressive button/split/FAB-menu/loading/carousel/Nav3 (added 2026-12-24)
- `references/daily-2026-12-25-concentric-redundant-cta-flutter-expressive.md` — concentric radius, redundant-CTA removal, peek-strip/ghost-neighbour/offstage staging, accent three-jobs cap, type-ratio bound, Flutter material_ui Expressive verified (Springs/LoadingIndicator/StyleVariant), 35 shapes, segmented lists, scroll fields, FlexBox stable (added 2026-12-25)
- `references/daily-2026-12-26-alias-tokens-ambient-headsup-labels.md` — alias tokens same-name value sets, master-element slots, ambient≠dimmed-active, motion-that-computes/colour handoff, dialog/pagination settled, colour inheritance, generated-asset hand-built chrome, heads-up earned + label≠trait verified (added 2026-12-26)
- `references/app-redesign-superapp-complete-account.md` — super-app home/map/food + 19-app redesign system, competition budget, demote-before-add (added 2026-12-23)
- `references/designer-thought-process.md` — requirement-first thought process, user-thought model, competition budget, settling order, 8 proven examples, watch+listen learning loop, decision record, decision checklist + self-review scoring /20 (added 2026-12-23)
- `references/color-combinations-complete-catalog.md` — complete-account watch+listen (71 posts, 70 reels watched+listened): 21 palettes frame-verified hex + computed contrast, 60/30/10 three-jobs system, complementary/tonal/achromatic-rescue accent modes, brand-color psychology, category defaults, token sets (added 2026-12-23)
- `references/designer-mindset-requirements-user-thought.md` — watched/listened evidence across all learned accounts (~1,640 watched, ~270 transcripts): coverage table, 12 evidence-counted patterns, caption-era errors killed, daily watch+listen rule (added 2026-12-23)
- `references/daily-2026-12-27-bleed-budget-async-cta-layer-tokens.md` — bleed budget, state-as-shape static twin, sell≠use/browse≠decide, async CTA in place, authored intermediates, bound-not-copied, Flutter 3.50.4, Live Activity 4KB, iOS grouping, Carbon contextual layer tokens (added 2026-12-27; curation account complete 275/275)
- `references/daily-2026-12-28-boundary-state-nudge-tokens.md` — impossible states unrepresentable, choice-count controls, wait-expectation contract, guided defaults/purpose-scoped tokens, annotate intent, edge-case taxonomy, never distort type, nudge≠banner≠toast + control-token tier, iOS notification actions ≤4 verified (added 2026-12-28; new author account 48/92)
- `references/daily-2026-12-29-polish-preview-mode-sets.md` — polish is not proof (separate task-success gate), preview-as-staging vs confirm vs undo, carry choice to decision point, copy contract, offline/permission states, mode-set axes not themes, Live Activity 4KB budgets verified (added 2026-12-29; author account complete 92/92)
- `references/daily-2026-12-30-layout-shift-step-jobs.md` — layout shift reserve/append-below, progress late-stall sequencing, delete-friction ladder, persistent inline errors, passkey-first sign-in, empty/success contracts, 12-step colour scale step=job (solid≠readable), skill-creator thresholds verified (added 2026-12-30; new author account complete 30/30)
- `references/daily-2026-12-31-error-summary-labels.md` — error-summary contract (summary+inline identical wording, label-first scroll, half-viewport rule, one announcement path), screen-reader label rules Apple-official, Instagram 429 stop honest zero (added 2026-12-31; backlog still 0/200)
- `references/anti-ai-made-10-instructions.md` — 10 anti-AI-made instructions for AI agents (reading edge, no decorative gradients, ≤3-word headings, 4/8/12/16/24/32 spacing, hierarchy through space, one icon family 24/1.85, realistic content, image ratio/radius consistency, keyboard-aware CTA, press/loading/saved feedback) + paste-ready agent prompt + playbook depth: shared senior-designer instruction (inspect first, preserve logic, no deps/deploy without approval, verify+screenshots), per-prompt acceptance criteria (RTL logical edge, AA tokens, fixtures≠prod, keyboard insets, 4 feedback states), combined Compose/Flutter audit prompt, ship-gate checklist (watched+listened + doc merged 2027-01-01)
- `references/claude-website-design-tools-five.md` — Astryx/Hairline/Unslop/Hallmark/21st MCP verified from official docs/repos (2027-01-01): species not five plugins, one-direction-owner rule, decision matrix, conflict rules, Compose/Flutter translation (principles only, install none)
- `references/daily-2027-01-01-technique-contrast-banner-datepicker.md` — technique-contrast anti-clone audit, hero-detail budget, metaphor-before-style, mascot state contract, physics sentence; banner contract (placement=scope, announce by tone, focus only post-submit); date-picker variant by temporal distance (DOB input-first, docked ≥840dp); 429 substring false-alarm rule (added 2027-01-01; backlog still 0/200, retry paused until condition change)
- `references/daily-2027-01-02-pull-to-refresh-account-closed.md` — pull-to-refresh contract (never stands alone, same-frame state, legible cancellable threshold, placement=scope, empty still refreshes, announce once/failure keeps data); author account closed 61/64 watched, no new IG rule, presentation pacing rejected (added 2027-01-02)
- `references/production-ready-premium-agent-prompts.md` — 24-page prompts site deep-read (2027-01-02): audit DONE/MISSING/NOT NEEDED→approval→one-item→acceptance-test→revertible-commit scaffold, premium 10 + liquid glass judged Flutter/Android, three-jobs, production-ready 1–9 condensed Flutter-translated, site gaps (privacy/IAP/ads/Play/OEM) added
- `references/app-engineering-concepts-12.md` — idempotency/throttle, double payment, tap→answer, viral cache bottleneck, race/atomic, debounce+stale, polling vs push, authz IDOR, geo filter-refine, offline outbox ACK, plan-B fallback, hold expiry; corrected, mapped MyMuslimLife/ARFIX/Selleranalyticshub (2027-01-02)
- `references/portfolio-presentation-hero-number-complete-account.md` — complete-account watch+listen (441 posts, 27/28 reels watched music-only, 361/361 covers): hero number+verdict, background-as-stage, accent spend order, silent count-up grammar, fitness home strip/hero/state-row, demotion audit (added 2026-12-26)
- `references/ai-first-product-design-complete-account.md` — complete-account watch+listen (194 posts, 180/181 videos watched, 109 transcripts; AI-tools-first, minority core UI): hierarchy by job not completeness, answer-on-card, CTA state morph, discoverability labelled row, AI trust = permission+visibility+undo, invisible cost visible number, uncertainty/stance states, taste/critique, migration ledger, generated-report template, 16 colour trios applied, fixed-anchor accumulating settling, withholding/redaction anti-patterns (added 2026-12-24)
- `screenshots/` — 122 reference frames (spacing, cards, dark mode, buttons, navigation, tables, charts, loading, notifications, pagination, OTP, icons, theme picker, drawer, empty states, paywall/fintech/health, commerce/social/AI/maps, widgets/toasts/tokens)

## Precise definitions (measurable, no vibe words)
- **Clear hierarchy**: exactly one element per view is largest+boldest; title ≥18px semibold, body 14-16px, meta 12-13px muted. If two elements compete at same size/weight/color, hierarchy fails.
- **Quiet secondary**: muted color token, ≥4.5:1 contrast, smaller than content, never bold-black. Headers/labels/metadata only.
- **Soft depth**: 1px border at 8% ink + shadow blur ≥3× offset, opacity ≤10%. No hard drop shadows.
- **Premium/expensive look**: whitespace ≥24px around key content, ≤1 accent color per view, aligned baselines, equal padding. Measurable, not a feeling.
- **60-30-10**: ~60% of pixels neutral bg, ~30% surface/secondary, ≤10% accent. Accent pixels only on action/selection/key number.
- **Nested radius**: outer = inner + gap. Card radius 20px, padding 24px → image radius max(8, 20-12)=8px when image inset is 12px; if padding ≥ outer radius, use inner radius 8-12px directly (never negative).
- **8pt grid scope**: spacing/size/position snap to 8; typography and tap-minimum (44pt) are exempt by platform convention.

## Motion specification schema (every motion must define all fields)
| Pattern | Trigger | From → To | Duration/Easing | Exit | Reduced-motion |
|---|---|---|---|---|---|
| Press feedback | pointer down/up | scale 1 → .96 → 1 | 120ms ease-out | reverse on release | opacity .8 instead |
| Fade-up entrance | enters viewport ≥20% | opacity 0, y+16 → 1, y0 | 300ms cubic-bezier(.22,1,.36,1) | none (once) | opacity only |
| List stagger | list mount | each item fade-up, delay i×40ms, cap 8 items | 300ms ease-out | — | no stagger |
| Page slide (depth) | navigate deeper | x+24, opacity 0 → x0, 1 | 250ms ease-out | reverse slide | crossfade 150ms |
| Shared element | tap card → detail | card bounds → hero bounds, radius morph | 300ms ease-out | reverse to card | crossfade |
| Toggle | tap row/switch | thumb x0→x20, track muted→accent, check fades in | 200ms ease-out | reverse | instant state + icon |
| Delete collapse | swipe/delete confirm | height→0, opacity→0, gap closes | 250ms ease-out + Undo snackbar 5s | undo restores | instant + undo |
| Skeleton shimmer | data loading >300ms | gradient x-100%→100% loop | 1200ms linear loop (only linear allowed) | crossfade to content 200ms | static skeleton |
| OTP success | correct code entered | cells accent border → check morph → navigate | 200ms + 400ms hold | — | check + navigate |
| Bottom sheet | tap filter/action | y+100% → y0, scrim 0→40% | 300ms ease-out, drag-dismiss | slide down 200ms | fade |
Rules: motion explains origin/destination; interruptible (user can tap during); skippable on repeat; never linear except shimmer/progress; respect prefers-reduced-motion.
Frame evidence: screenshots/ contains 112 frames incl. motion-topic thumbnails. No video URL exists in any instagram-cli surface (verified hours 2–5), so multi-frame start/mid/end strips could not be extracted from that route; motion is specified above as described sequences (trigger, from→to, duration, easing, exit, reduced-motion) — do not claim frame-strip proof.

## New-account rules (hour 1, 8 accounts, 31 rules)
Jakob's law placement (Save/Cancel where users expect), error prevention over error messages, 5s undo grace for sends, scroll signifiers (peek next item), grayscale-first color workflow, sidebar 240/80px rail with tooltips, OTP auto-advance + success sequence, Caps-Lock warning, live consequence preview, animation principles (anticipation, follow-through, interruptible). Full evidence: references/hour1-new-accounts.md.

## Platform specs iOS vs Android (hour 2, official HIG + Material 3)
Full verified tables + source URLs: `references/hour2-platform-specs-ios-android.md`. Numbers below are from opened official pages; anything else in that file marked unverified must be re-checked before quoting as official.
- **Tap target**: iOS hit region ≥44×44pt; Android ≥48×48dp, ≥8dp between targets. Cross-platform compromise: design 48 tall/wide, never below 44.
- **Type**: iOS default body 17pt, minimum 11pt, Dynamic Type styles (Large Title→Caption), line-height baked into styles; M3 5 roles×3 sizes, line-height ~1.2× display/headline/title, ~1.5× body/label, buttons label-large. Support 200% text scaling without clipping (test, don't assume).
- **Shape**: M3 radius scale 0/4/8/12/16/20/28/32/48/full; inner = outer − padding (same nested rule). Dialogs 28dp radius, 280–560dp wide, 24dp padding.
- **Lists**: M3 rows 56/72/88dp by content; ≥88dp or ≥3 lines top-aligns.
- **Navigation**: tab/nav bar is navigation, never actions; 3–5 destinations, icon+label (single word iOS), one always active; iOS filled SF Symbols, Android active indicator pill.
- **Buttons**: M3 default 40dp tall fully-rounded, 16dp small padding, 20dp icon — but our 48px CTA height wins on mobile flows (exceeds both minimums); iOS 1–2 prominent per view, preferred choice distinguished by style not size, never primary+destructive together.
- **Sheets**: iOS detents medium≈half / large=full, grabber, swipe-dismiss, Cancel leading / Done trailing; M3 bottom sheet max 640dp wide, top margin 72dp, handle padding 22dp.
- **Motion**: M3 easing — emphasized-decelerate cubic-bezier(.05,.7,.1,1), emphasized-accelerate (.3,0,.8,.15), standard (.2,0,0,1), standard-decelerate (0,0,0,1), standard-accelerate (.3,0,1,1); durations short 50–200 / medium 250–400 / long 450–600 / extra-long 700–1000ms. Our 150/200/300 + (.22,1,.36,1) sits inside M3 short/medium; use M3 emphasized-decelerate for Android-native feel, spring for iOS gesture-tracking.
- **Elevation/color**: M3 6 levels 0..+5 (resting 0–+3, +4/+5 hover/drag), scrim 32%; color roles primary/secondary/tertiary/error + container + on-* pairs, surface + 5 surface-containers — always pair on-X text on X. iOS semantic label/background colors, dark base vs elevated backgrounds.
- **Contrast**: ≥4.5:1 small text, ≥3:1 large (both platforms); iOS dark-mode guidance: strive 7:1 for custom small text.
- **App icon iOS**: 1024×1024, square→rounded mask, default/dark/clear/tinted appearances.
Decision rule: platform-adaptive chrome (nav, sheets, back gesture, haptics), shared tokens/content; never ship iOS tab bar styling on Android or M3 FAB on iOS.

## Component recipes (hour 2)
`references/component-code-recipes.md`: tokens in RN/Flutter/SwiftUI/Compose/Tailwind; anatomy+states+code for button, card, text field, OTP (frame sequence), bottom sheet, list/settings row, tab bar, toggle; mandatory loading/empty/error/success/partial states; flip-card motion (rotateY 0→180, 450ms, scale 1.02 at 90°); anti-pattern list; mobile process research→flow map→grayscale wireframe→tokens→components→motion→handoff→QA at 360×800 + 390×844, dark, 200% text, reduced motion.

## Verification loop (mandatory)
1. Render screen. 2. Screenshot at phone size. 3. Score rubric 0/1 each: scale, grouping, margin, equal padding, one primary, targets ≥44, contrast AA, motion spec complete, states (loading/empty/error/disabled), dark mode. 4. Fix lowest scores, re-render. Ship only at ≥9/10.
- Run `python3 scripts/contrast.py --pairs` after any token/color change; every text pair must pass AA (≥4.5:1). Ad-hoc: `python3 scripts/contrast.py '<fg>' '<bg>'`. (Hour 2 caught --success #16A34A at 3.30:1 → fixed to #15803D, 5.02:1; palette now 14/14.)
- Run `python3 scripts/token_lint.py <file>` on produced CSS/TSX/JSX; zero off-token spacing/radius/duration/linear-easing before shipping.
- Evals in `evals/` (12 output prompts, 82 numeric assertions + 26 trigger queries); protocol in `evals/README.md` — grade outcome assertions, never process; compare with-skill vs baseline.

## Mobile flows (hour 2, 8 new accounts, 26 rules)
Full evidence: `references/hour2-new-accounts-mobile-flows.md` (18 new frames, 58 total; no video URL exists in instagram-cli surfaces, so multi-frame strips need browser extraction — candidates listed there). Rules marked [synthesis] in the reference are anchored inferences, not primary posts.
- **Confusion budget, not click budget**: 1 decision/screen in onboarding/auth/paywall, progress + back always visible, signup <60s. Clear 5 steps beats confusing 2.
- **No hidden fees**: every charge a visible bill line ≥13px; total = sum of visible lines, checkable by eye; nothing material only in a tooltip. Paywall same rule: plan, renewal price/date, trial-end, cancel path, restore link, close ≥44 — all on the CTA screen, price ≥24 semibold.
- **Express checkout first**: wallet button 48–56 tall full-width above fold, total inside button; card form is fallback.
- **Permission priming**: in-app pre-prompt (benefit ≤6-word headline, real-size example, Turn on / Not now) after first value moment, never cold on first launch — OS prompt is one-shot.
- **Onboarding**: ≤3 cards, one outcome + one visual + ≤2 lines each (headline 24–28, body ≤90 chars), dots + Skip ≥44 + 48 CTA, guest path when content allows; signup separate and minimal.
- **Empty = next action**: never "No data yet"; icon ≤120, headline 18, one muted line, one 48 CTA, chrome stays visible.
- **Named loading**: object-tied labelled animation, show after 300ms, min display 500ms, success check morph 200ms + 400ms hold, retry in place. Live numbers: tabular figures, fixed slots, count 300–500ms, ≤1 update/s, zero layout jitter.
- **Theme picker**: swipeable ~80%-width preview cards with peek, live re-theme, dots, sticky 52 pill Save enabled only when changed.
- **One primary nav**: bottom tabs 4–5 OR drawer 280–320 (250–300ms, scrim 40%), never both as equals; FAB 56 only for the single create action.
- **Utility apps**: one-tap core control ≥120 diameter center-screen, status word ≥20 readable at arm's length.
- **3D tilt budget**: rotateX/Y ≤10°, perspective 800–1000, spring return 300ms, off under reduced-motion/low-end, never on text-heavy cards.
- **App icon**: one glyph 60–80% of canvas, ≤3 colors, no text, ~10% safe margin, test 60/40/29pt + grayscale. Splash = icon glyph 96–120 on first-screen bg, <1s, no spinner, no artificial delay.
- **Mobile type floor**: reading body ≥16pt, line-height 140–180%, ≤70–80 chars/line, ≤2 families. (Token body 14 is for dense secondary/label text only — primary reading text uses body-lg 16.) Centered text ≤2–3 lines only; ≥4 lines left-align.
- **Psychology with ethics line**: ratings with counts near CTA, setup checklist 3–5 items with % (Zeigarnik), key actions first/last, designed success peak; never fake scarcity/countdowns.
- **Color = strategy map**: one job per hue (blue trust, green success, red destructive-only, purple premium), destructive red never reused as brand CTA.
- **Handoff = flows + annotations + 5 states/screen (ideal/loading/empty/error/partial) + prototype**, tokens named; screens alone fail handoff.

## Paywall, fintech & health flows (hour 3, 8 new accounts, 30 rules)
Full evidence: `references/hour3-new-accounts-paywall-fintech-health.md` (18 new frames, 76 total). [S]=synthesis anchored in adjacent evidence, [P]=primary post.
- **Paywall anatomy order** [S]: close ≥44 top corner → outcome headline 24–28 → ≤4 benefit rows (icon 24 + ≤6 words) → plan cards (selected = 2px accent border + filled radio; price ≥24 semibold, per-month equivalent + billed total both shown) → trial timeline if trial → CTA 52–56 with price in label → restore/terms/cancel line ≥13px. Never pre-select the most expensive plan silently; annual saving % must be arithmetic-true.
- **Trial timeline** [S]: 3 nodes — Today (full access, ₹0), Day X−2 (reminder), Day X (charged ₹Y) — vertical, icon+date+one line each; kills "surprise charge" refunds better than fine print.
- **Cancel parity** [S]: cancelling takes ≤ the taps subscribing took; one save-offer screen max, decline button same size/contrast as accept; confirmation states exact access-end date.
- **Fintech onboarding** [P]: one branching question before KYC (personal/business), justify every field with a one-line why under it, progress as "Step 2 of 5 · ~2 min left", verification wait-state contract (what's happening, how long, what happens next, notify-me), regulatory/licence block adjacent to CTA not buried in footer.
- **Money screen trust quartet** [P]: balance hero (≥32 semibold, tabular), masked account id, last-sync timestamp, one-tap hide-balance eye. Celebrate outcomes (goal reached), never transactions (no confetti on spend).
- **Card input** [S]: auto-format 4-4-4-4, detect brand from first digits, expiry MM/YY auto-slash, numeric keyboard, error inline at field, never clear entered digits on error.
- **Biometric** [S]: offer after first successful password login, not during signup; fallback PIN always visible; explain what is stored (on-device only) in one line.
- **Health** [P]: medication schedule = time-ordered list, dose confirm is one 48+ tap with undo; metric hero number + spark bars, unit always attached, abnormal range shown as band not color-only; clinician schedule day-column with now-line.
- **Splash** [S]: ≤1.5s, icon glyph on first-screen bg, no spinner, no logo animation >600ms, deep-link/restore state beats splash.

## Platform verification update (hour 3, official sources)
Appended to `references/hour2-platform-specs-ios-android.md` §Hour 3 verification.
- **M3 type scale verified**: display 57/64·45/52·36/44, headline 32/40·28/36·24/32, title 22/28·16/24·14/20, body 16/24·14/20·12/16, label 14/20·12/16·11/16 (size/line-height dp).
- **M3 switch verified**: track 52×32dp, outline 2dp, handle 16 unselected / 24 selected+icon / 28 pressed, target 48dp.
- **Android adaptive icon corrected**: layers 108×108dp, safe zone 66×66dp (72dp is masked viewport, NOT safe zone — design logo 48–66dp inside 66).
- **iOS verified**: control default 44×44pt / min 28×28pt; Dynamic Type body 14/19 smallest-standard → 28/34 accessibility, >300% at AX5 — layouts must survive it; Reduce Motion = cut zoom/scale/peripheral/repetitive, fades over axis transitions, no blur animation; haptics = notification/impact/selection generators, optional, never overuse.
- **Still unverified — do not quote as official**: iOS tab/nav bar height (49/44pt convention only; current HIG publishes no iOS height, tvOS 68pt is not iOS — rechecked 2026-12-24). (M3 elevation/nav verified 2026-12-23; text-field 56dp = TextFieldDefaults.MinHeight floor, NOT a token, and spring tokens verified 2026-12-24 — see daily reference.)

## Commerce, social, AI chat & maps (hour 4, 8 new accounts, 30 rules)
Full evidence: `references/hour4-new-accounts-commerce-social-ai-maps.md` (18 new frames, 94 total) + `references/hour4-authoritative-commerce-ai-maps-skills.md` (12 official sources, 67 verified numeric mentions, 8 unverified flagged — do not quote those as official).
- **Checkout element budget** [verified Baymard]: ideal 12–14 form elements (7–8 fields) vs average US 23.48 elements; every extra field must justify itself. Total cost incl. fees/shipping visible before payment step (40% abandon over extra costs excl. browsing); guest checkout first (18% abandon on forced account); express wallet above card form.
- **Checkout order**: address → item strip → payment (saved-card selector beats payment-logo row) → itemised breakdown incl. $0.00 rows, total = sum of visible lines → sticky CTA "Pay ₹X" 48–56. Discount = quiet row, never a second primary. Heading must match section content (mislabeled heading = anti-pattern proof in hour4 file).
- **Product grid card**: image → name → price → circular "+" add (≥44 target); category pills, not dropdown filters; header budget = logo + search + cart only.
- **Confirmation**: amount + recipient + date/time + receipt/next step — never bare "Payment successful".
- **Tracking sheet hierarchy**: ETA hero ("Arriving 9:52 PM", latest bound) → segmented progress + status sentence → rider/driver row → compact order/receipt; cancel = quiet red text, separated. Map stays interactive; attribution padding iOS 7pt sides / 10pt top-bottom, card 10pt above bottom [verified HIG]; cluster radius/pin size unverified — use ≥44 targets, label [S].
- **Social/feed**: labeled tab bar, center create only if creation is core; Follow filled vs Message outline (one primary per profile header); settings grouped Account/Preferences/Support with inline values; hero metric first on scannable cards.
- **AI chat** [HIG qualitative, no official numbers — numeric values are synthesis]: disclose AI, user control always (stop, retry, edit/regenerate, revert), confirm before irreversible actions, scope claims (hallucination warning where stakes high), specific latency status ("Reading your file…", not spinner-only), privacy line. Layout [S]: greeting + ≤3 mode cards + recents + sticky composer/Start pill; streaming text with faded tail, stop button replaces send while generating; citations as tappable source chips when sources exist.
- **Wallet buttons** [verified Google Pay]: 8dp clear space, ≥90dp wide (≥152dp "Buy with…"); Apple Pay primary but never sole option, 60×60pt icon minimum context.

## Forms accessibility contract (hour 4 eval fix — was missing, caused only with-skill failures)
- On failed submit: ≥2 errors or any error off-screen → error summary + inline errors (same string, wording identical), accessibility focus to summary heading XOR live-region announcement (never both), row tap scrolls label+error+field into view above keyboard then focuses first erroneous sub-field/first option; single on-screen error → focus that field + inline + announce. Never summary-without-inline, never toast-only, never leave focus on submit button (full contract: `references/daily-2026-12-31-error-summary-labels.md`).
- Wire `aria-invalid="true"` + `aria-describedby="<field>-error"` (web) / accessibility hint+error announcement (native); error text ≥4.5:1, icon+text, not color-only.
- Autocomplete/inputmode table (mandatory values): name `autocomplete=name`, email `email`+`inputmode=email`, card `cc-number`+`inputmode=numeric` format 4-4-4-4, expiry `cc-exp` MM/YY auto-slash, CVC `cc-csc` numeric, ZIP `postal-code`, tel `tel`. Never clear entered digits on error; forgive spaces/dashes in card/phone parsing.
- WCAG 2.2 [verified]: target ≥24×24 CSS px floor (our 44/48 exceeds it), redundant entry (don't re-ask known data), accessible authentication (allow paste, no cognitive-function-only test), focus indicator ≥2px perimeter 3:1, dragging alternatives for slider/sheet actions.
- Paywall CTA 52–56 tall is a sanctioned exception to h48 token (conversion surface); all other CTAs 48.
- token_lint (hour 5) also flags sub-44px interactive heights (min-height always; height/h-* when the line names an interactive element) — widths and non-interactive heights are not checked, so verify target width/spacing in the rubric. Duration 250ms is sanctioned (page slide) in lint set {120,150,200,250,300,1200-shimmer}.

## Eval results (hour 4)
`references/hour4-eval-results.md`: with-skill 19/21 vs simulated baseline 12/21 on paywall/checkout/filter-sheet (baseline simulated, not independent run — fresh-context full 10-prompt run still owed). Delta concentrated in numeric specificity + motion/reduced-motion completeness. Recipes §14–17 added: paywall, KYC stepper, card-input, medication-list (`references/component-code-recipes.md`, 384 lines).


## Notifications, widgets, accessibility & tokens (hour 5, 8 new accounts + official verification)
Full evidence: `references/hour5-new-accounts-notifications-widgets-accessibility.md` (32 rules, 18 new frames, 112 total) + `references/hour5-authoritative-notifications-widgets-accessibility.md` (35 verified fact-groups, 13 unverified flagged — do not quote those). Evals sharpened: 12 cases/82 assertions, 26 trigger queries (`references/hour5-eval-sharpening.md`); fresh-context independent with/without run still owed — protocol in that file, no scores claimed for it.
- **Interruption taxonomy before copy** [P]: badge (passive) → in-app banner/toast → push → modal dialog; pick the lowest surface that works. Toast timing tiers: info 4–5s, warning 7–8s, error persists until dismissed; max 3 stacked; spring in (damping ~20, stiffness ~180 [S] — not an M3 value; M3 expressive default spatial is ratio 0.8/stiffness 380, retune if that feel is intended), mobile top, never center-screen; color + icon + text, never color-only (proof: hour5-designmotionhq-toasts-done-right.jpg).
- **Push permission is earned** [P]: soft pre-prompt after first value, naming the concrete gain ("Know when your order ships — one message, nothing else"), Turn on / Not now; iOS gives one system chance. Push copy <50 chars, trigger-based, no app name in title (proof: hour5-theglidestudio-notification-permission.jpg, hour5-ux-amish-push-notifications-guide.jpg).
- **iOS interruption levels** [verified HIG]: Passive/Active never break Focus or Ring/Silent; Time Sensitive breaks Focus + scheduled delivery, not Ring/Silent, only for events within 1 hour; Critical = health/safety only. Marketing: explicit opt-in, never Time Sensitive, in-app notification settings screen required.
- **Android channels** [verified]: mandatory API 26+, one channel per type, importance user-owned after creation (HIGH 4 sound+heads-up / DEFAULT 3 sound / LOW 2 silent / MIN 1 / NONE 0) — wrong initial importance is permanent. Copy: title ≤30 chars, body ≤40, ≤3 actions expanded. iOS has NO official title/body/action limits — do not invent them.
- **Notification list** [P]: identity visual (avatar/logo) not a bell icon, day grouping + relative time (1h/2h), proximity over divider lines (finance lists may keep dividers for scannability) (proof: hour5-glean-ux-notification-redesign.jpg).
- **Widgets** [verified]: iOS small/medium/large on iPhone (393×852 screen: 158×158 / 338×158 / 338×354pt), 16pt margin (11 tight), type ≥11pt never rasterized, update animation ≤2s, design per family not stretched. Live Activities: 8h active + ≤4h Lock Screen (12h max), no network/location in sandbox, all 5 presentations mandatory. Android: size in cells, verify dp — portrait ≈(73n−16)×(118m−16), landscape ≈(142n−15)×(66m−15); layout must survive full resize range.
- **Accessibility numbers** [verified]: contrast by size — Apple ≤17pt → 4.5:1, 18pt or bold any size → 3:1; Android <18sp or bold <14sp → 4.5:1. Padding ~12pt bezeled / ~24pt non-bezeled around iOS controls. Text scaling to 200% both platforms (Android 14+ nonlinear; sp for text/lineHeight, never padding). Screen-reader label = purpose only, no control type in label, decorative images excluded. WCAG 2.2: focus never entirely obscured by sticky UI (AA), every drag needs a single-pointer alternative (keyboard alone doesn't count).
- **Token architecture** [P]: hex → primitive → semantic; components bind semantic tokens only, never primitives; naming grammar color-element-priority-state; five foundations (color roles, spacing, type 28/20/16/13, nested radius outer=inner+padding e.g. 24=8+16, two shadow levels) (proof: hour5-memorisely-token-naming.jpg, hour5-designmotionhq-five-tokens.jpg). Note: token spacing base 4 in sources vs our 8pt grid — 8pt values are a subset, keep 8 for layout, allow 4 half-step only inside components.
- **Dashboard** [P]: 3-KPI row (value + signed delta + micro-bar), one hero chart + range switcher, scrub tooltip with exact value; chart type matched to question (trend=line, compare=bar, part-to-whole=stacked/donut ≤5 slices) (proof: hour5-kadapps-mobile-analytics-dashboard.jpg).
- **Settings as system** [P]: profile card → grouped sections → isolated red logout; inline toggles (instant save) vs explicit Save for multi-field; settings search when ≥20 rows; danger zone typed-confirm (proof: hour5-designmotionhq-settings-system.jpg, hour5-byandrej-settings-screen.jpg).
- **Search/filter** [P]: recent + trending before typing, filter chips with counts, applied filters visible and individually removable, zero-results = suggestion + clear-filters CTA, never blank (proof: hour5-byandrej-search-screen.jpg).

## Ride-hailing map flow (Flutter, added 2026-12-21)
Full evidence + Flutter patterns: `references/ride-hailing-map-flutter.md` ([P] observed screens, [S] synthesis; no frame extractable from media surfaces, motion = described sequences).
- **4 states, 1 decision each**: intent (greeting + "Where to next?" + search-as-button + saved places + usual-ride shortcut) → destination search (autofocus, recents first, select = advance, no confirm screen) → choose ride → live tracking (reassurance only, no decision).
- **Map is background, sheet is interface**: `Stack[map, DraggableScrollableSheet]` detents peek ~35% / half ~55% / full ~90%, snap, 300ms easeOutCubic; map camera padding follows sheet extent so route/pins never hide under sheet; camera animates, never cuts; route polyline 4–5px accent with casing stroke; car marker lerps between GPS fixes (1s linear geo interpolation exempt from ease-out rule), rotates to heading.
- **Choose ride = money screen**: 3–5 tier radio cards (72–88 tall): name + ≤4-word benefit + price + labeled pickup ETA ("2 min away"); selected = 2px border + filled radio + tint (never color-only), 150ms; route summary header tappable to edit; sticky Confirm 52–56 verb+tier/price ("Confirm Comfort • AED 36"), payment row above CTA; preselect usual/mid tier, never priciest silently; surge/fees visible lines, price shown = price charged.
- **Tracking hierarchy**: ETA hero ≥28 (latest-bound), driver photo+name+rating/trips, car + plate chip ≥16 letter-spaced (matched in real world), status sentence + segmented progress, call/message/share equal 48+ buttons, cancel quiet-red separated ≥24 with fee consequence before confirming; safety/share ≤2 taps.
- **Flutter**: flow state machine (intent→search→choose→tracking), map layer isolated (`RepaintBoundary`, no whole-page rebuild on sheet drag), implicit animations first (`AnimatedSwitcher` sheet content, `Hero` search expand), tier `Semantics(selected, inMutuallyExclusiveGroup)`, ETA `liveRegion` throttled, all critical info also in text (never map-only), 200% text + low-end Android test.

## Flutter animation & settling system (complete-account study, 80 reels, 2026-12-21)
Full evidence: `references/flutter-animation-settling-complete-account.md` (all 80 reels per-reel appendix; [O] observed / [S] synthesis / ND not described; no frame strips extractable, durations are reconstruction recipes, never observed).
- **Grammar**: home/list → detail → commit → payoff; payoff = CTA/label morph in place (Reserve→Reserved, Dose logged), never navigate away to confirm; **return trip** — hub visibly reconciles (92%→100%, score updates).
- **Selection = re-skin**: mood/plan/chip choice interpolates hero colour/face/score/copy (250ms [S]), selected never colour-only.
- **Settling**: fixed geometry, swapping content — ring centre/featured card/rows never reflow on state change; hero object → stat trio → list; sticky CTA; chips replace content in place.
- **Alive numbers**: count-up 300–500ms tabular fixed slots; celebration particles only at commit, once; ambient motion only on hero/voice/success, never data screens; sheets rare/purposeful, full-screen flow default.
- **Spring honesty**: spring/elastic/peek-&-settle named in ~4/80 kit reels only — overshoot ≤6%, damping ~20/stiffness ~180 [S], picker/hero only, dense lists settle flat.
- **Flutter**: implicit first (`AnimatedSwitcher` keyed morphs, `AnimatedContainer` re-skin, `TweenAnimationBuilder` count-up/ring), one controller + `Interval` stagger for entry (hero→stats→list→CTA, 40ms), `CustomPainter` hero in `RepaintBoundary`, flow state machine, reduced-motion + semantics for every payoff.

## Fashion variant picker / product detail (added 2026-12-21)
Full evidence: `references/fashion-variant-picker-commerce.md` ([P] observed before/after carousel, [S] synthesis; no frame exposed, anatomy from caption+narrative).
- **State on the control**: stock lives on each size — sold out greyed + "Sold out" text, low stock "Only 2 left" orange text inside its card, selected = 2px dark ring (accent saved for CTA). Never identical options + 9px footnote; cover test — picker alone must answer availability.
- **Sold-out stays visible** in scale order XS→XXL, equal card heights, wrap don't scroll-hide; "Notify me" converts dead end. Low-stock only when true and ≤3–5; fake scarcity banned; orange small text must pass 4.5:1.
- **Never color-only**: every state = text + treatment, grayscale-distinguishable; radio-group semantics, label includes stock ("Size M, only 2 left").
- **Color named in text** ("Color: Camel") + ringed swatch (2px ink ring, 2px offset, border on light swatches); stock is per color×size variant.
- **Name+price one line**, fabric/care quiet under it. **Sticky bar = heart + Add to Bag only** (52–56); no-size tap prompts/scrolls to picker, never silent disabled; added morphs in place + badge.
- **Redesign audit**: "What does the backend know that this screen makes the user guess?" Move each hidden fact onto its decision control; design component states, not one screen.

## Before/after redesign system (complete-account study, 125 posts, 2026-12-21)
Full evidence: `references/before-after-redesign-system-complete-account.md` (100 redesign carousels frame-verified slide-01 2026-12-25, [W]/[O]/[S] marked; reels login-walled 0/200 watched, motion specs absent in redesigns — do not attribute any).
- **Answer burial is the core flaw**: the screen knows the one answer (price after trial, platform, true total, stock, balance, arrival) and buries it in 8–13px grey under a promo. Audit: "What does this screen know that it makes the user guess, squint for, or tap to reveal?"
- **Invert, don't add**: same content re-ranked in exactly four changes — promote the one answer first/biggest/on-the-control (ranked by user's next physical action), attach its state sentence ("On time · Platform confirmed", "Charged on Dec 7"), flatten tiles/banners to plain rows with value at right, demote the shout to one quiet row (never delete business content).
- **One CTA**: filled, sentence-case, verb+object, bottom bar carries price+date in commerce; secondaries quiet links or calm equal pair; **design the exit** ("Not now", "Save for Later", two-tap cancel = trust feature).
- **Pricing honesty**: largest number = amount actually paid + period + charge date; unit math demoted but converted ($1.15/week second line, 18% = $5.11); price never without its condition; trust = specifics with denominators, never adjectives.
- **Copy**: sentence case, specifics over categories ("Arrives Thursday, Dec 3"), relative time when waiting, complete glanceable answer sentences.
- **Gaps not to inherit**: source shows no loading/empty/error states, no motion specs, confounded A/B polls with no verdicts — design those from this skill's other sections.

## Light vs dark, background weight & element settling (complete-account study, 140 posts, 2026-12-21)
Full evidence: `references/light-dark-background-settling-complete-account.md` (140 fetched, all media-understood in 4 passes, 5 empty excluded; [O] observed / [S] synthesis; no frames exposed).
- **Comparison validity**: caption ≠ screen proof. The studied post's caption claimed light-vs-dark; the image was AI-vs-human with different person/month/metric per side, score held at 78%. Hold data constant, change only the named variable; extract layout grammar, never efficacy claims.
- **Theme = token swap, never re-layout**: identical skeleton/geometry/copy/nav in light and dark; only tokens change (bg #F7F8FA→#0E1116, surface #FFF→#171C24, ink #14181F→#F2F4F7, muted #5B6472→#A0A6AE, accent lightened/desaturated ~10–15% in dark, shadow→border+surface step, ring track ink8%→white10–12%). If dark mode moves anything, it's a bug. Theme follows domain: dark=finance/utility focus, light-soft=health/commerce calm.
- **Visual weight budget [S]**: background 55–70% of pixels but ~10% of attention (mood + contrast floor, then disappear); text 5–10% of pixels, ~45% of attention (the answer); cards ~15%, data-viz ~15%, icons/imagery ~10%, nav/CTA ~5% at rest. Emotion lives in background+imagery, clarity in text — never reverse. Gradient behind text ≤8–10% lightness travel, test contrast on both stops; decision text always ink, never muted; blur test must show only hero + CTA + nav.
- **Health data without clutter**: greeting → calendar strip (today=filled pill, selected=ring, completed=dot — three states, three treatments) → hero score ring + state sentence → 2–4 metric cards (value+unit+severity word; pollen/UV colour is decoration, word is data) → recommendation card → labelled bottom nav. One viz per section, goal beside value, tabular fixed slots.
- **Element setting order**: layer stack background → tint zones → cards → viz → text/icons → sticky nav/CTA → overlays. Vertical: header → calendar/search anchor → hero card (fixed height) → metric row → list → fixed nav (content padding clears it). Entrance: bg instant, header 150ms, hero rise 8px/250ms, metrics stagger 40ms, nav/CTA from frame 1; theme switch cross-fades tokens 200–300ms, geometry frozen. Fixed frame, content swaps — state change moving a fixed element is a defect.
- **Flutter**: one `ThemeExtension` token set ×2 with `lerp` for theme cross-fade; no brightness branching in layout; ring `CustomPainter`+`TweenAnimationBuilder` in `RepaintBoundary` with semantics label; severity = icon+word row, never dot alone.

## Jetpack Compose + Flutter pro implementation (added 2026-12-21)
Full evidence: `references/jetpack-compose-flutter-pro.md` (official Material 3/Android guidance [V], design-system repos compose-samples/Jetsnack, nowinandroid, flutter/samples, Primer, Forui [O], synthesis [S]; version-sensitive APIs flagged — pin BOM/SDK before asserting). User is an Android developer (Compose + Flutter): default code answers to these stacks, think like a 10-year pro designer.
- **Tokens before values**: primitive → semantic → component; features touch semantic/component only; raw hex/dp/sp/duration in feature code = bug. Compose `MaterialTheme(colorScheme, typography, shapes)` + own `Spacing/Motion` objects (no built-in spacing API); extra tokens via `CompositionLocal` (Jetsnack pattern). Flutter: map onto `ColorScheme/TextTheme`/component themes + `ThemeExtension` with `copyWith` re-derivation, `lerp`, value equality, `context.*` accessors.
- **Role pairs + dynamic color policy**: always `onPrimary` on `primary` etc.; surface-container family for elevation; dynamic color Android 12+ (`dynamicLight/DarkColorScheme`, API 31 gate + brand fallback) is an explicit product decision (dynamic-first vs brand-fixed), never half. Dark = token swap, geometry frozen; accent lightened ~10–15% in dark.
- **Modifier order is design**: clickable before tap-target padding, clip before background/ripple, shadow before background, `minimumInteractiveComponentSize()` before `size()`; Compose has no margin — padding+gaps (`Arrangement.spacedBy`).
- **Component API**: stateless + state hoisting, slots over boolean explosion, enum variant/size, `modifier` first-optional on outermost node; Flutter controlled widgets + `style` object. States all designed: pressed/focused/disabled/loading/empty/error/overflow, state layers hover 8/focus 10/press 10/drag 16%.
- **Animation decision tree**: single value `animate*AsState` (~70%, always `label`), `AnimatedVisibility/Content`, `updateTransition`, `Animatable` for interrupt/velocity, `SharedTransitionLayout`+`sharedElement/sharedBounds`, `anchoredDraggable` (not deprecated `swipeable`); Flutter implicit first, one controller + `Interval` stagger, `Hero`, `SpringSimulation`. Springs: damping 0.2/0.5/0.75/1.0, stiffness 50/200/400/1500/10000 [V]; spatial overshoot per verified tokens (expressive 0.6 fast/0.8 default+slow, standard 0.9; stiffness 200–1400), alpha/color must not (1.0, stiffness 800–3800). `graphicsLayer{}` lambda = draw-phase only.
- **Settling**: background instant → header 150ms → hero rise 8px/250ms → stagger 40ms capped → nav/CTA frame 1; drag 1:1 then decay/spring preserving release velocity; fixed geometry, content swaps; reduced-motion collapses to instant.
- **Semantics**: 48dp targets, `contentDescription` null=decorative, merge/clear/hide correctly (clear removes for tests too), `onClickLabel`, `heading()`, live regions throttled; Flutter `Semantics(selected, inMutuallyExclusiveGroup, liveRegion)`, never color/map-only info.
- **Hygiene**: lazy keys + `animateItem`, `collectAsStateWithLifecycle`, previews theme-wrapped with state providers (light/dark/fontScale/RTL matrix), catalog app; ban hardcoded values, boolean APIs, tween settling ignoring velocity, half-custom themes.

## Adaptive, headless, micro-interactions (daily loop 2026-12-22)
Full evidence: `references/daily-2026-12-22-adaptive-headless-microinteractions.md` (3 NEW IG accounts, 9 media-understanding, no 429; GitHub compose-unstyled/flutter-shadcn-ui/skydoves compose-animations [O], tivi+gallery deprecated not cited; official Android/M3/Flutter pages [V]; unverified flagged, do not quote).
- **Window, not device [V]**: width Compact <600 / Medium 600–<840 / Expanded 840–<1200 / Large 1200–<1600 / XL ≥1600dp; height <480 / 480–<900 / ≥900. Never `isTablet`/orientation branching. Compose `currentWindowAdaptiveInfo()` (+`supportLargeAndXLargeWidth`), Flutter `MediaQuery.sizeOf` (window) vs `LayoutBuilder` (local), same thresholds both stacks; nav bar <600, rail ≥600. Compact height = shrink chrome first. Migrate compact→Expanded first, test at 600/840 boundaries.
- **Canonical layouts [V]**: list-detail two panes ≥840 with placeholder + hoisted selection surviving resize, single pane + back below; supporting pane 70/30 expanded, 50/50 medium, sheet/below compact; feed = min-item-width grid (example 180dp), not column count.
- **Android 16 / API 36 [V]**: orientation/resize locks ignored at smallest-width ≥600dp; predictive back on by default, `onBackPressed`/`KEYCODE_BACK` dead. `PredictiveBackHandler` progress 0–1 drives UI, cancel restores + rethrows. Opt-outs are expiring debt.
- **M3 Expressive motion [V]**: physics schemes expressive (overshoot, default) vs standard; spatial (may overshoot) vs effects color/opacity (never) × fast/default/slow by element size. Flutter motion physics officially Unavailable — approximate non-interruptible motion with curve conversions (expressive default spatial cubic-bezier(.38,1.21,.22,1) 500ms), springs for gestures. Shape ten steps 0/4/8/12/16/20/28/32/48/full, inner=outer−padding, no large corners on dense cards. Spring tokens verified 2026-12-24 (see daily section); shape library 35 shapes verified 2026-12-25.
- **Headless when brand≠Material [O/S]**: slot anatomy Container{Panel{Handle,Content}}+Scrim slot; detents as container fractions (peek 0.6), O(1), invalidate on measured change; verbs target/animateTo/jumpTo, never delay(); drag handle = semantic expand/collapse/dismiss control ≥48dp; dialog contract focus-trap + Back/Escape/outside individually disable-able + paneTitle. compose-unstyled 2.0 breaking, BottomSheet→Drawer InPlace.
- **Roles + contrast traps [O, recomputed]**: add card/popover/muted/accent/border/input/ring/selection roles; check the pair actually stacked — muted #64748B on muted #F1F5F9 = 4.34:1 FAILS AA (use #475569 = 6.92:1); destructive #EF4444 on white 3.76:1 large/icon only; hairline border 1.23:1 decoration only, interactive boundary ≥3:1. Dark primary may invert near-white #F8FAFC + #0F172A label (17.06:1). Per-variant component themes merge field-wise; one AppButton(variant) wrapper.
- **Motion tuning loop [O]**: named tunables at top with feel comments, tuned on device 60/120Hz, not read. Directional AnimatedContent: direction from target>initial, fade ~0.7× slide, offset divisor 4 subtle / 1 hero, always label, SizeTransform when width animates.
- **Micro-interactions [O/S]**: nav indicator species pick one — sliding disc (mild stretch, NOT gooey merge [W]), raised disc, expanding pill (label width only on active tab, fade label after width or it clips [W]); never stack two. Like = fill+burst→overshoot→settle, counter increments at burst start, no shrink phase [W]. Theme toggle previews target theme inside the control, geometry frozen. Swipe-to-confirm only for irreversible (thumb=progress, >> cue, snap-back, threshold ~75–85%). Live-tune one token at a time (card radius 28→12dp, title 14→22sp, loud→calm accent); settling order title→media→affordance→state; every element traceable to one token/source line. Compose Style API benchmarks unverified — do not quote.
- **Flutter animation hygiene [V]**: controller vsync + dispose in dispose(), AnimatedBuilder with cached child over addListener+setState, stop() silent to status listeners.

## App redesign / super-app system (complete-account study, 137 posts, 2026-12-23)
Full evidence: `references/app-redesign-superapp-complete-account.md` ([O] watched frames + heard voiceover, verified 2026-12-23: 25/28 redesign reels downloaded, 200 frames read, 18 voiceovers transcribed; [S] synthesis; concept redesigns, no metric data).
- **Method**: one-sentence diagnosis → keep brand, fix structure → Home → core task → menu → explicitly spare screens that work. Five moves: demote/remove, group flat lists into named sections, promote personal, give core content space, ≤1 signature effort-removing feature.
- **Competition budget**: one worker element per surface (favourite service / map+pin / orderable restaurant), ≤1 saturated hero + 1 primary CTA per viewport; blur test must show one "start here". Hierarchy mainly by demotion — shrink hero/logo/balance to fund content.
- **Super-app Home order**: quiet header → Your Favourites ≤4 stable → balance/toll own compact neutral strip (never interleaved in service rails: verbs ≠ state ≠ records) → catalogue grid not twin horizontal rails → previous activities with one-tap Repeat/Track → promo last. Cold start: no empty labelled sections.
- **Map-first rides**: map ≥55–65% viewport [S], header collapses to floating chrome, pickup pre-filled confirm-not-fill, recent/favourite destinations before keyboard, sheet detents + camera re-centre so pin never under sheet, ETA+price together.
- **Food order**: delivery context → search → cuisines under search → filters incl. Favourites as composable chip → first complete restaurant above fold (0 scrolls to orderable) → promo below restaurants.
- **Background vs text**: hero is a budget — shrink recognition-only heroes, enlarge imagery when imagery is product; text-over-photo = simplified photo + short headline + 1 CTA; brand colour in bands/structure screens, neutral on content; chrome lightest (dark saturated tab bar out-shouts content); glass only chrome, never prices/body.
- **Settling**: state → personal shortcuts → discovery → promotion → exhaustive lists; stable anchors (personalise content, never position); tab surgery merge overlaps, freed slot to buried-loved feature; rails personal/ranked, grid comparable inventory, accordion deep taxonomy; ≤2 fields before task, optional legs on demand; state-aware Home re-settles per user state.

## Optical spacing, expressive chrome (daily loop 2026-12-23)
Full evidence: `references/daily-2026-12-23-optical-spacing-expressive-chrome.md` (backlog: redesign studio retry still login-walled 0/200; hour-1 curation account 33 new reels downloaded/watched 594 frames, 19/33 transcripts, 117/275 transcripts total, stopped at login-wall reel 64/275 — not complete; GitHub 5 repos + official M3/Android/Flutter [V]).
- **Curation ≠ authorship [W]**: repost accounts credit original authors in captions and show other creators' faces — verify authorship/specialty from frames; reposts are funnel, not consensus.
- **Optical spacing [W/L]**: measure to text/optical edge, not container edge — bare system text 24 from edge, user bubble 16 from edge + 16 inside = 32 to text. Asymmetric margins correct when one side is filled, other bare; filled-vs-filled aligns container edges. Compose/Flutter code in reference.
- **Scalability test [W/L]**: card must survive 3-line title/longest name/largest number; status tag must not look like a button; tag above title gives expansion room.
- **Smallest first [W/L]**: design compact/smallest width first, scale up; responsive = min/max constraints (adaptive grid min-size, overlay icon absolute, max-width container), 2D grid for bento/dashboard.
- **Gaze lines [W/L]**: hero imagery lines must terminate at headline/CTA; flip/crop imagery that leads the eye off-screen.
- **Verified values [V]**: M3 elevation 0..+5 = 0/1/3/6/8/12dp; nav bar 64dp flexible / 80dp tall, 3dp elevation, surfaceContainer, icon 24, icon-label 4 — quotable now (retires old flag). Text-field 56dp + spring numbers resolved 2026-12-24 (MinHeight floor; token table); iOS tab/nav height still unverified (HIG silent).
- **Expressive chrome [V]**: short/flexible nav bar (label visible to 2x text, grow don't truncate), docked/floating toolbar 64dp replaces bottom app bar, expanded rail replaces drawer; connected ToggleButton groups replace segmented buttons in Compose (Role.RadioButton single-select, never wrap, overflow menu), Flutter SegmentedButton 2-5.
- **State-based fields + search [V]**: hoist TextFieldState (value overloads deprecated), SecureTextField for passwords; search bar contained 56dp, 360-720dp wide, margins 24→12 on focus; Flutter SearchAnchor.bar.
- **Flutter material_ui decoupling [V]**: standalone package imports, dart fix migration, bridge temporary — pin design-library version explicitly in both stacks.
- **Feedback [V]**: action SnackBar persists (explicit close, no stacking), scrim 32%, sheet respects PopScope guard for unsaved forms; pull-to-refresh/swipe-dismiss always with tap/Undo alternative.

## Surface cost, verified springs, expressive controls (daily loop 2026-12-24)
Full evidence: `references/daily-2026-12-24-surface-cost-springs-expressive-controls.md` (backlog: redesign studio retry still login-walled 0/200; curation account +48 reels watched 864 frames, 19 usable voiceovers, now 111/275 — curated examples, not author evidence; GitHub 5 repos + HIG/Nav3/Flutter docs [V]).
- **Card surface cost [W+L]**: container (bg+border+padding) is paid per grid cell — drop it in dense grids, convert padding to inter-card whitespace, restore surface only for hover/pressed/preview. Surface = state signal, not wallpaper.
- **Colour-removal order [W+L]**: neutralise chrome → chips (non-hue selected state) → ground → card backgrounds to keyline/whitespace → summary block light, colour only on accessible primary. Demote saturation before adding emphasis; lost hue-coding replaced by label/icon/position.
- **Spacing ratio [W/S]**: outer gap ≥2× inner at every nesting level (8/16/24); inner approaching outer = grouping disconnects, whatever absolute values. Background identity/occlusion depth only with protected quiet zone for action text; hero settles before image (hide image, hierarchy must survive); fix anchor, swap field in carousels.
- **Waiting taxonomy [W+L]**: determinate bar / typing dots / pulse / spinner / staggered waveform (synchronized=loading, staggered=voice) matched to perceived wait; typing ~500ms/char max short words, reserve final width. AI generation = draft state: narrate status, regenerate in place, lock liked parts, verify generated text contrast.
- **Auth/commit [W]**: email-first merged login/signup, password deferred, social below "or" (fix placeholder-as-label); swipe-to-send morphs track→success badge in place, irreversible only; before/after slider object pixel-static, clip moves, handle+labels; empty state keeps filled-state action geometry.
- **Responsive [W]**: preserve priority, reflow rest — pin CTA/rail, crop hero cards not shrink, card recipe = 2 fill containers + min/max on card and containers + wrap tags and card (Compose BoxWithConstraints/widthIn, Flutter LayoutBuilder+Wrap). Approve at 100% real scale; contrast stepped on actual pair (2.9→3.0→4.5), fix colour not scrim.
- **Springs verified [V]**: expressive spatial damping/stiffness fast 0.6/800, default 0.8/380, slow 0.8/200; standard spatial 0.9 (1400/700/300); effects always 1.0 (3800/1600/800) both schemes. Use `MaterialTheme.motionScheme.*SpatialSpec()`; Flutter: use material_ui `Springs.*` tokens (verified 2026-12-25), never hand-ported constants.
- **Text field [V]**: 56dp = `TextFieldDefaults.MinHeight` floor, NOT a token — fields grow (200% text); outline 1→3dp on focus is the signal, icons 24dp, disabled opacities 0.38/0.12. Flutter minHeight 56 floor only.
- **Expressive controls [V]**: button sizes XS32/S40/M56/L96/XL136 (48 = target floor, shape tightens on press); split button 40dp/2dp seam/one 48 envelope; FAB menu staggered labelled items, single create stays plain FAB; shape-morphing LoadingIndicator 38dp/contained 48 replaces spinner; carousel peek compresses 40–56dp, single-advance fling, Flutter `CarouselView.weighted([3,2,1])`; Navigation 3 owned back stack + scene strategies; iOS tab bar floats on Liquid Glass/minimizes, no official height — never hard-code 49/44.

## Concentric radius, redundant CTA, Flutter Expressive (daily loop 2026-12-25)
Full evidence: `references/daily-2026-12-25-concentric-redundant-cta-flutter-expressive.md` (backlog: redesign studio retry still login-walled 0/200; curation account +48 reels, 864 frames, 16 usable voiceovers, now 159/275 — curated examples, not author evidence; GitHub/docs [V], no releases since 2026-12-24).
- **Concentric radius [W]**: outer = inner + padding; equal nested radius is the error. Cap by reducing inner/padding, never break concentricity.
- **Redundant CTA [W]**: whole-card link → remove inner button, pressed state + a11y label replace it, keep price/rating anchors. One action, one affordance.
- **Selection staging [W]**: peek-strip (expanded card owns text, siblings identity strips), ghost-neighbour numeric picker (focal full, neighbours dissolved; tap/type alternative mandatory), offstage staging (elements park outside frame/0% then animate in; centre 100% vs neighbours 25%).
- **Variant + accent cap [W]**: variant change recolours whole field, not a chip (pair with text label); one accent hue, max three jobs (price+CTA+zone) — a fourth job means it means nothing.
- **Bounds [W+L]**: type ratio 1.618 hero/poster only, cap ~1.2 dense app UI; glass needs saturated shapes behind + legibility panel over photos, data text off glass; generated palettes still need manual contrast verification.
- **Flutter Expressive verified [V]**: material_ui `Springs.*` tokens (stop hand-porting), `LoadingIndicator` 48 box/38 active, per-component `StyleVariant` opt-in in theme (never assume expressive defaults; Compose is scheme-level, don't mirror 1:1), sheet dismissal respects PopScope, scrim `ColorScheme.scrim` 32% (never black54), `Typography.material2025` emphasized opt-in (null otherwise).
- **Components/flags [V]**: shape library 35 shapes; expressive segmented lists (4dp inner/16dp outer → 16dp selected, shape+colour); scroll fields for bounded numeric/unit choice with input-mode alternative; connected text fields; FlexBox+Grid stable Compose 1.13, FlexBox supersedes FlowRow/FlowColumn; backdropBlur alpha-only with opaque fallback; CarouselView infinite verified (ambient only); clear glass over bright = 35% dimming; WCAG 2.4.12/3.2.6/3.3.9 verified.

## Alias tokens, ambient state, heads-up/labels verified (daily loop 2026-12-26)
Full evidence: `references/daily-2026-12-26-alias-tokens-ambient-headsup-labels.md` (backlog: redesign studio retry still login-walled 0/200; curation account +48 reels, 864 frames, 21 usable voiceovers transcribed locally, now 207/275 — curated examples, not author evidence; GitHub/docs [V], nothing new since 2026-12-25, three flagged items verified instead).
- **Alias tokens [W+L]**: identical element-level names (controls-bg, button-bg), light/dark/brand = swapped value sets; dark is a token set, never a component variant axis. Master-element slots + booleans, variants only size/state/type; text does not scale with component (re-specify per size); identity fallback photo→initials→placeholder, "+7" overflow.
- **Ambient ≠ dimmed-active [W+L]**: always-on/idle surface is a different design (dead-black, outline type, one glanceable fact), never active × 0.4 alpha — dimmed-identical false-alarms.
- **Motion computes / hands off [W+L]**: animate the arithmetic (send→received→fee, final frame = receipt); loader expands into destination colour (last frame = next first frame, cap + error handoff); seamless loop end=start, linear legal, motion in bottom band, CTA static; card-stack depth 100/60/20/0% opacity, −10/−20% scale; icon morph needs intermediate state; scale spec = multiplier + origin.
- **Settled decisions [W+L]**: dialog primary follows platform convention, never relitigated; pagination for findable lists, infinite only consumption + load-more control; drawer+tabs and icon-only tabs rejected; nav dot = accent (red = badge), home-indicator zone empty.
- **Colour inheritance [W]**: card colour becomes detail ground (immerse) vs stable-field swap (compare) — choose by task; commerce recolours hero panel only, chrome/CTA fixed.
- **Responsive proof [W+L]**: drag-resize QA gate finds break width; auto-layout components before breakpoints; dual baselines 375×812 + 360×800 one grid (margin 16, gutter 8 grid-internal only).
- **Generated asset, hand-built chrome [W]**: AI hero only; price/rating/stats/CTA from real data, never generated. Hover-only effects ship lit resting state on touch.
- **Verified [V]**: heads-up unlocked-only, might-trigger (fullScreenIntent / high-importance channel API ≥26) — design drawer-first, channel per urgency, auto-dismiss seconds do-not-quote; a11y label never contains type/state (trait's job), out-of-context-safe, destructive names target (Compose contentDescription vs role/stateDescription; Flutter Semantics label vs checked/button); Reduce Transparency = frostier/obscures more (not "opaque"), custom blur ships its own 3 accessibility branches; reading position survives refresh; modal = focus trap + escape; pin Compose BOM 2026.12.00 / material_ui 1.14.0, alpha flagged.

## Portfolio presentation & hero-number system (complete account, 2026-12-26)
Full evidence: `references/portfolio-presentation-hero-number-complete-account.md` (441 posts, 401 retrieved, 27/28 reels watched, 0 speech music-only, 361/361 covers read; portfolio evidence, happy-path only — verify domain values independently).
- **Hero number + verdict [W]**: one numeral 4–8× label size upper-third + one verdict sentence; supporting metrics bento/rail demoted; numbers rank, words explain.
- **Background = stage [W]**: mood field carries emotion, card carries proof; background weight inversely tracks product confidence; outer field quiet grey OR one saturated/dark, never both. Real screens: mood in header/empty, neutral working surface.
- **Accent spent in order [W]**: CTA/key card → dominant chart → badges; status colour one meaning only; rainbow bento = hierarchy failure.
- **Silent motion [W]**: count-up narrates, settling order = priority order, skeleton→staggered rebuild→tour→hold; intermediate values plausible only.
- **Fitness home grammar [W]**: date strip three-state treatments → hero session card (duration numeral, meta line, Start verb inside hero) → chips → state-on-row list (done check / Set 3/4 chip) → floating labelled tab bar.
- **Demotion audit [W]**: portfolio demotes fees/ranges/axes; in product, demoted decision = harm. Ask who gets hurt if they miss it.

## Bleed budget, async CTA, layer tokens (daily loop 2026-12-27)
Full evidence: `references/daily-2026-12-27-bleed-budget-async-cta-layer-tokens.md` (backlog: redesign studio retry still login-walled 0/200; curation account final +68 reels, 1,224 frames, 24 usable voiceovers transcribed locally, now **275/275 complete** — curated examples, not author evidence; GitHub/docs [V], nothing new since 2026-12-26, flagged items verified instead).
- **Bleed budget [W]**: one element may break its container edge, only if the cropped part is non-informative; never crop decision data (CTA, spec silhouette). Second bleed = layout error.
- **State-as-shape + static twin [W]**: fill/bars/arc/waveform read at a glance but always pair numeric/text value + reduced-motion fallback; arc > gradient ring (one variable, one meaning).
- **Sell ≠ use, browse ≠ decide [W]**: saturation/scale on entry, withdrawn for work; light dense scan list vs dark hero decide surface; one accent + type family across the seam. Proof attaches to the artefact (rating on photo edge, spec leader lines, itemised price under CTA), never a trust section; never full card number on marketing.
- **Async CTA in place [W+L]**: button morphs label → spinner → check, same footprint, no navigation/shift; overshoot success-only; failure morph + retry specified, data preserved. Long ops get progress + escape instead.
- **Authored intermediates [W+L]**: mass morphs need a stretched intermediate keyframe (~300ms, one tap = full gesture); confirmation triple-encoded (fill + burst + count, burst primary-only); affordance icon = future state when current state legible elsewhere (password eye) + toggling a11y label; time-pressure = binary by position/colour, branching as text after commitment (only icon-only exception); hover-reveal never transfers to touch; rolling digits coupled to slider thumb during drag; speed-dial emerges from FAB, labels required, ≤3 actions; price numeral+period baseline-locked (period ≤50%); date cells none→tint→solid.
- **Bound, not copied [W+L]**: connectors/annotations/instances stay bound to references; non-happy states generated from happy layout same pass; skeleton-first skin-swap proof (identical geometry grey→light→dark); numbered sketch inventory = build checklist; silhouette-first icons.
- **Verified [V/O]**: Flutter pin ≥3.50.4/Dart 3.14.4 over Android platform views (Impeller leak); Live Activity attributes ≤4KB or start fails, APNs ≤4096 bytes — IDs+scalars only; iOS grouping = threadIdentifier per entity + summary count sentence (threshold do-not-quote), notification actions ≤4 in detail view (verified 2026-12-28, first two sufficient alone); contextual layer tokens — ambient depth (Compose CompositionLocal / Flutter InheritedWidget) steps surface token, cap 3 then border, never absolute step hard-coded per component; motion tokens named productive (70/150ms class) vs expressive, sub-100ms user-caused flips only.

## Boundary state, nudge, control tokens (daily loop 2026-12-28)
Full evidence: `references/daily-2026-12-28-boundary-state-nudge-tokens.md` (backlog: redesign studio retry still login-walled 0/200; new author account 48/92 reels downloaded, ~863 frames, 48/48 voiceovers transcribed locally — synthetic demos, principles stated not product-proven, 44 remain; GitHub/docs [V/O], no releases since 2026-12-27, U02 retired).
- **Impossible states unrepresentable [W+L]**: boundary inside the state holder — value clamps at the limit, control stops and names it ("Maximum reached"), validity is one Boolean; state → decision → outcome, never a screen per state. Every reachable value reads as a promise. Compose `coerceIn` + derived `canIncrement`; Flutter clamp in notifier.
- **Choice-count controls [W+L]**: 2/few short choices visible segmented (see → choose); dropdown = click → discover → choose, reserve for long/rare sets.
- **Wait-expectation contract [W+L]**: any long processing names work + expected duration + progress ("usually about 2 minutes"); unknown duration reads as stuck. Honest range, updated on overrun.
- **Guided defaults [W+L]**: flexible ≠ uncontrolled — defaults encode preferred values, tokens scoped by purpose so wrong picks are not offered; token types separated so spacing cannot land in a colour slot.
- **Annotate intent [W+L]**: non-obvious states carry trigger/outcome/accessibility in spec/decision record/code comment; in-UI reason serves user, annotation serves builder.
- **Edge-case sweep [W+L]**: per flow — long input, session expiry, duplicate submission, network failure — before done; AI clusters evidence, human validates.
- **Type/alpha [W+L]**: never scaleX/scaleY resting text (condensed face or shorter label); opacity is its own token dimension, never fork a colour token for alpha.
- **Nudge [O]**: non-task recommendation = in-flow card under nav pushing content, one tinted (never filled-primary) action + persistent dismiss, max one/screen, dismissal remembered; accent-fact row carries the one decision fact; swipe 0.3-width/300ms springs back if it does not complete, button owns the action; ≥48dp dismiss, announce once.
- **Control-token tier [O]**: global → alias/semantic → per-control resolver functions taking state/variant info, individually overridable; components read control tokens only; state = rest/pressed/focused bundles.
- **Verified [V]**: iOS notification detail view up to four action buttons (watchOS long look four + Dismiss, double-tap = first nondestructive) — register ≤4 ordered by frequency, first two sufficient alone, destructive last; badge = unread count only. Pins stand: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter 3.50.4, material_ui 1.14.0.

## Polish is not proof, preview staging, mode sets (daily loop 2026-12-29)
Full evidence: `references/daily-2026-12-29-polish-preview-mode-sets.md` (backlog: redesign studio retry still login-walled 0/200; author account finished 44/44 reels, 787 frames, 43 voiceovers + 1 music-only, now **92/92 complete** — synthetic demos, principles stated not product-proven; GitHub/docs [V/O], no releases since 2026-12-28, U05 retired).
- **Polish masks failure [W+L]**: aesthetic quality biases usability judgement — score looks and observed task success as separate gates; screenshot approval never ships. Review ugly paths deliberately (error/empty/offline/long content/200% text); gate done on primary-verb + one failure-path task test.
- **Preview = staging [W+L]**: significant visual change previews with Back/Apply, draft state separate from committed; confirm dialog = irreversible+predictable only, undo = cheap reversal. Pick by test, not habit.
- **Carry choice forward [W+L]**: review/commit re-shows earlier price/outcome choices in user's terms + change affordance; never a memory test at commitment. One flow state holder; review reads what picker wrote.
- **Copy contract [W+L]**: status = user's moment + outcome, never system language; error = what happened (no blame) + exact fix/example format.
- **States [W+L]**: per data screen — loading/empty/error/offline (retry won't help, say so)/permission-denied (route to grant). Bounded AI critique for review: named lens, fixed findings, human validates.
- **Mode sets [O]**: appearance × density × contrast are independent axes with defaults, resolved by combination — never whole "dark-large" themes; omission = default, only non-default adds specificity, explicit combination token only for proven interaction, coverage lint (dark needs light peer), platform restrictions pre-filter. Components read resolved tokens, never branch on modes; density scales type + target together. Name axes by user meaning; keep tool modes out of runtime.
- **Verified [V]**: Live Activity static attributes ≤4KB (start fails over), APNs payload ≤4096 bytes — budget separately, deltas/ids not objects, fallback plain notification. Pins stand: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter 3.50.4, material_ui 1.14.0.

## Layout shift, delete ladder, step = job (daily loop 2026-12-30)
Full evidence: `references/daily-2026-12-30-layout-shift-step-jobs.md` (backlog: redesign studio retry 0/3, exact empty-media error retained, still login-walled 0/200; new author account complete 30/30 reels, 540 frames, 30/30 voiceovers — rankings argued opinion, creator stats unverified and not adopted; GitHub/docs [V/O], no releases since 2026-12-29, U13 retired).
- **Layout shift [W+L]**: async elements reserve final footprint (skeleton geometry = final geometry); late items append below tappable region, never insert above a row under the finger; unavoidable insertion freezes positions until interaction ends. Wrong-recipient tap is the cost model.
- **Progress shape [W+L]**: late stall feels slowest — run slow/uncertain real step first, name current step, finish accelerates. Sequence honest work; never fake percentages.
- **Delete ladder [W+L]**: friction scales with loss, one rung only — small/reversible undo; single valuable item named confirm (object+size+irreversibility, verb buttons, never OK/Yes); large/irreversible type-the-name or hold. Undo-alone demoted: noticed-too-late deletions outlive the toast.
- **Persistent errors [W+L]**: failure inline at failed control until retry/dismiss, data kept, next step named; timed toast = confirmations only (glanced-away error reads as success); popup only when undo impossible; raw error codes never shown.
- **Sign-in [W+L]**: passkey primary + non-passkey backup, social offered not forced, typed code over magic link across app/browser boundaries (wrong-browser expiry). UX ranking only — recovery cost flagged.
- **Empty/success contracts [W+L]**: empty = why + one named step (illustration-only only when nothing left to do; never spinner for known-empty). Success = what you got → next charge/event + cancel → first-step CTA, never home dump + 1s chip.
- **Funnel/numbers [W+L]**: total invariant from first screen (every fee named under price); load-more count + exact scroll restore; post-purchase account offer with email pre-filled; number grouping locale-owned (Indian 12,34,567), money two decimals; dropdown tick on reopen + float not push; destructive separated from primary adjacency; pricing who-for line; sorted bars for comparison, no tilted pie. Sound-per-state and rotating placeholders rejected as defaults.
- **Colour step = job [O]**: 12 steps/hue (1–2 bg, 3–5 component, 6–8 border, 9–10 solid, 11–12 text), light/dark share step names, pairings are the contract (11/12 on 1–2, verify once per hue). Solid ≠ readable: white on solid blue #0090ff = 3.26:1 fails AA — verify onSolid per hue. Touch: pressed = step 5, ring = step 8 + 2dp. Never mix fixed scale with M3 dynamic colour per component.
- **Verified [O]**: skill-creator at source — SKILL.md <500 lines, references >300 lines get TOC, 20 trigger queries 60/40 split ×3 runs, benchmark pass_rate/time/tokens. Pins stand: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter 3.50.4, material_ui 1.14.0.

## Error summary contract, labels verified (daily loop 2026-12-31)
Full evidence: `references/daily-2026-12-31-error-summary-labels.md` (Instagram: backlog retry 0/3 empty-media, still login-walled 0/200; new-account discovery halted by 429 stop — 0 reels watched/listened today, no caption-derived rules added; GitHub/docs [O][V], no releases since 2026-12-30, U08 label half retired).
- **Summary + inline, both [O][V]**: failed submit on a long form shows an error summary (heading with count, one tappable row per error) AND inline error at each field, generated from the same string object so wording cannot drift. Duplication is the index that makes errors findable.
- **When [S]**: summary mandatory when ≥2 errors or any error off-screen/form scrolls; single on-screen error → focus that field + inline + announce (summary would duplicate and steal focus). Never summary-without-inline, never toast-only, never leave focus on submit.
- **Jump mechanics [O]**: row tap scrolls label/legend into view first, then focuses field with scroll prevented — anchor scroll alone hides the label. Half-viewport rule: legend only if label-to-field-bottom < ~50% viewport, else anchor on field so keyboard doesn't obscure it. Targets: first erroneous sub-field / first option, never group container.
- **One announcement path [O→S]**: accessibility focus to summary heading XOR live-region announcement, never both (focus+alert on same node races and announcements get missed).
- **Anatomy [O]**: ~5dp error-colour border (weight = signal; 1dp tinted banner reads as info), 16dp padding, heading 20–24sp bold with count, rows ≥48dp bold error-coloured, error red on white 5.16:1 AA. Focus ring ≥2dp error/text colour — source's yellow outline is 1.35:1 on white, fails non-text contrast, do not copy. Map error to platform role per mode; no dark hexes at source.
- **Labels Apple-official [V]**: screen-reader label = purpose only, never control type/state in label (traits/role carry those; "checkbox, checkbox" redundancy otherwise), concise, meaningful out of context, repeated actions name their target, reading position survives reload, modal traps cursor. Trait enumeration still do-not-quote.
- **Pins stand**: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter 3.50.4, material_ui 1.14.0, WCAG 2.2 AA.

## Five Claude website-design tools (added 2027-01-01, official-source verified)
Full evidence: `references/claude-website-design-tools-five.md` (each tool opened at official docs/repo 2027-01-01; [V] verified / [S] synthesis / [U] do-not-quote — Astryx current version, 21st paid prices, 21st component terms unverified).
- **Not five plugins [V]**: Astryx = React 19+ design system+CLI (beta, MIT, 150+ components, 7 themes; pin core/theme/CLI exact same version; charts canary-only); Hairline = 33 pointer-reactive line figures (library + hairline-create/adopt skills, MIT, React 18+ optional peer); Unslop = skill-as-plugin, audit→approved direction→9 passes (spacing→motion) on existing screens (CC BY 4.0, credit required); Hallmark = design skill, deals 3 of 50 materials, hero-first, sloplint 8 widths, Floor/Reflex/Finish gates, named redesign/audit only (MIT, Node 18+); 21st MCP = hosted MCP+CLI, **formerly Magic MCP — old keys reset, OAuth sign-in no key** (`npx -y @21st-dev/cli@latest setup`), x-api-key only for no-OAuth clients, free search + 2 installs/day, AI needs credits.
- **One direction owner per page [S]**: Astryx theme XOR Hallmark material XOR Unslop direction; 21st sections and Hairline detail only serve the owner, re-tokened + licence-checked. Stacking all blindly = three token systems fighting.
- **Route [S]**: new React19 app→Astryx; new landing→Hallmark; existing AI-looking screen, structure right→Unslop; structure wrong, content must survive→Hallmark redesign with sloplint --before/--kept; one section→21st candidate; one crafted detail→Hairline with touch play/static rest, never hover-gated meaning.
- **Audit before redesign, hero cold-reviewed before rest, floor gates before ship** (contrast/focus/reduced-motion/no invented facts/phone widths/fresh review) [S].
- **Compose/Flutter [S]**: install none of the five; transfer method only — floor gates, audit→direction→ordered passes, hero-first review, one token owner + exact pinning, one Canvas/CustomPainter signature detail, real-screen anatomy rebuilt natively.
- **Key/cost safety [S]**: 21st key in env/secure storage only, never chat/commit/screenshot; paid generation/credits/installs ask first with cost; Claude plan billed separately from all five.

## Technique contrast, banner contract, date-picker variant (daily loop 2027-01-01)
Full evidence: `references/daily-2027-01-01-technique-contrast-banner-datepicker.md` (backlog retry 0/3 empty-media, 5th identical failure, still 0/200 — daily retries paused until a changed condition; new author account 47/48 downloaded, ~800 frames, 17 voiceovers + 30 music-only, 16 remain, web/AI-workflow heavy so principles only; GitHub/docs [V/O], no releases since 2026-12-31).
- **Anti-clone [L+W]**: contrast of *technique*, not colour — exactly 1 primary lever per template-looking screen (tactile/photo/3D vs flat, serif display in tech, mascot/personality), max 2 per flow, lever in theme tokens not per-screen hacks. Hero-detail budget: one element carries premium (≤60% viewport height, asset ≥2x display px), rest flat tokens, surrounding type ≤2 sizes. Metaphor before style: promise → metaphor object → 2–3 detail props, never full period costume. Mascot only with state map (idle/success/error/empty/loading), crossfade 200–300ms, no mascot motion during input. Physics sentence (object, from→to, ms, easing, trigger) + riskiest asset prototyped alone before motion code.
- **Banner [O]**: persistent scoped condition; placement = scope (page/section/element); dismissible unless critical/required-action; success→toast unless delayed/persistent/CTA; single theme, 1–2 sentences, ≤1 primary action, never marketing. Announce by tone (critical/warning assertive, else polite); move accessibility focus only after a user submit/action that caused it, never on load/appearance (sharpens error-summary rule); form failure = banner/summary + inline, always both. Reserve/animate its slot so rows under the finger never shift; tone is a closed enum, never a raw colour.
- **Date picker [V]**: variant by temporal distance — near date/range → calendar (full-screen on compact, docked ≥840dp, picker size doesn't scale); distant/known date (DOB, expiry) → input-first, calendar toggle kept, never modal-calendar paging. Bounds + selectable-days in state (initial must satisfy predicate), confirm disabled until valid, Cancel/outside discards draft, today≠selected by fill+semantics not colour alone, format-error ≠ invalid-date error, typed value never cleared. Flutter `showDatePicker` has no restoration — restorable route when process death matters; Compose caller owns confirm enablement. Day-cell/container dp do-not-quote (no M3 dp specs opened).
- **429 honesty**: a rate-limit stop requires an error response (HTTP 429 / "Too Many Requests" / rate-limit body), never a "429" substring inside a success payload; save full raw response before screening.
- **Pins stand**: Compose 1.13.1/m3 1.5.0/BOM 2026.12.00, Flutter 3.50.4, material_ui 1.14.0 (not re-checked today), WCAG 2.2 AA. Next Flutter stable Feb 2027, branch cutoff Jan 5.

## Premium micro-interactions: name, number, trigger (learned 2027-01-02)
Full evidence: `references/premium-microinteractions-named-numbered.md` (2 reels watched+listened, 36 frames, 2 voiceovers; synthetic demos, account is general vibe-coding educator not UI authority; whole account not covered).
- **Mechanism [W+L]**: "make it premium" is not a spec. Each premium detail = named pattern + exact number + trigger + purpose clause. Adjective-only specs rejected in review.
- **Adopt**: skeleton handoff (exact geometry, crossfade 200ms, only if load >300ms), tab pill glide (spring ~300ms, state flips at midpoint), shared element (300ms + radius morph), number roll (changed digits only ~250ms, tabular figures, never OTP/time), stack recede (sheet + behind scale ~0.92–0.96 + dim), button-to-progress (CTA→loader→checkmark, width locked, prevents double-tap), origin-aware menu (grows from anchor 200ms), search expand (morph then keyboard), momentum projection (never position-only snapping), rubber banding (custom surfaces only, not Android whole-screen).
- **Guardrails**: liquid heart/toggle squash delight only on reversible low-stakes toggles, one bounce ≤350ms; haptic detents only stepped scrub controls, respect system off; progressive blur → scrim gradient on low-end Android, contrast over worst image; **hold-to-confirm never for payments** (undiscoverable, motor-excluding) — destructive in-app only + accessible alternative.
- **Reject as defaults**: velocity tilt, liquid-glass/specular sensor tracking (glass only over photo/colour, never white; fake translucent on Android), island morph (iOS-only; design persistent-status job per platform).
- **Selection [S]**: 3–5 patterns per flow by moment (waiting/moving/changing/committing), max one delight animation per screen, reduced-motion fallback named in same spec line.

## Pull-to-refresh contract (daily loop 2027-01-02)
Full evidence: `references/daily-2027-01-02-pull-to-refresh-account-closed.md` (IG: author account finished 14/16 downloaded, 252 frames, 11 voiceovers + 3 music-only, 2 unavailable, closed 61/64 — corroboration only, no new rule, 600ms auto-advance presentation pacing rejected; GitHub/docs [V], no new stable releases since 2027-01-01).
- **Never stands alone [V]**: auto-refresh on cadence/focus return + visible non-gesture trigger (app-bar Refresh button disabled while refreshing). Gesture-only = undiscoverable + inaccessible.
- **Same-frame state [V]**: `isRefreshing=true` before next frame, clear only when new data applied/visible; old content stays (skeleton = first-load only); duplicate triggers no-op.
- **Threshold legible + cancellable [V]**: pre-threshold progress = pull fraction (`distanceFraction` arc / fade / tick reveal), full opacity at threshold, release/reverse cancels; ship platform default token, threshold dp do-not-quote.
- **Placement = scope [V]**: centred over refreshing collection near top, clear of app bar (Flutter displacement 40, edgeOffset, elevation 2); never card-attached/scrolling away; overlay vs in-flow per platform, never both.
- **Empty still refreshes [V][S]**: `AlwaysScrollableScrollPhysics` / empty state inside LazyColumn — replacing the scrollable kills PTR exactly when user needs it.
- **Result [V][S]**: announce once with last-updated, failure keeps stale data + banner Retry, never error-screen clear; hold ≥500ms total on fast fetch [S token].
