# Daily 2026-12-23 — optical spacing, curation correction, expressive chrome

Guide only, no source links/handles in rules. Marks: [W] frames read
visually, [L] voiceover transcript heard, [V] official docs/source read,
[O] repo observed, [S] synthesis.

## Coverage — honest counts

- Backlog retry (before/after redesign studio): 1 reel download retry
  2026-12-23 → still login-wall (empty media response). Stopped, no
  cookies/bypass. Watched remains 0/200 reels, 0/100 carousels;
  transcripts 26/200 from earlier pass. Retry stays in backlog.
- Next backlog account (hour-1 curation account): listed 308 reel rows
  = 275 own + 33 collab/other-author rows. Downloaded 33 new today
  (63/275 total with earlier 30), then stopped: reel 64 returned
  login-wall. Frames: 33 contact sheets × 18 frames = 594 frames read
  visually today. Listened: transcripts for all 275 own reels via
  media-understanding — 117/275 have speech transcripts (19/33 among
  today's downloads; rest music/silent/no transcript), on-screen text
  227/275. Remaining 212 reels unwatched — account NOT complete,
  stays in backlog ahead of new accounts.
- GitHub/docs: 5 repos inspected (compose-samples, nowinandroid,
  flutter/samples, material-components-android, androidx token source),
  official M3/Android/Flutter pages opened. Apple/WCAG only secondary
  summaries — flagged unverified below.

## Correction: curation account ≠ author evidence [W/L]

Frames show a different creator's face/screen in almost every reel;
captions credit an original author and say "brought to you by" the
account. This is a repost/curation funnel, not a design author.
Rules sourced here in hour 1 keep their content value only where
frames/voiceover prove them; never cite the account as the originator,
and never count its reposts as independent consensus. Same check
applies to every "UI account": verify specialty + authorship from
frames before citing (extends designer-mindset §3).

## Watched/listened patterns (requirement → thought → decision)

1. **Optical spacing beats mathematical spacing [W/L].** Requirement:
   chat must feel balanced. Thought: "why does one side look emptier?"
   Decision: system text 24px from left edge (no bubble), user bubble
   16px from right edge + 16px inside bubble = 32px to text. Equal
   edge margins would make bubble text feel cramped vs bare text.
   Rule: measure spacing to the *text/optical edge*, not the container
   edge; asymmetric container margins are correct when one side has a
   filled bubble/card and the other is bare. Compose: bare row
   `padding(start=24.dp)`, bubble row `padding(end=16.dp)` + bubble
   inner `padding(horizontal=16.dp)`. Flutter: same with
   `EdgeInsets.only(left:24)` vs `right:16` + container padding 16.
   When-not: two filled cards side by side — then container edges align.
2. **Micro-redesign scalability test [W/L].** A card that breaks when
   the title wraps to 2–3 lines is broken now: status tag that looks
   like a button, title with no room to expand, loose spacing, yellow
   tag with white text failing contrast, progress bar stuck on.
   Decision: tag moves above title, title gets expansion room, one
   visual anchor + colour, breathability. Rule: test every card with
   longest real title (3 lines), longest name, largest number before
   shipping; tag ≠ button shape (no pill+shadow if not tappable).
3. **Smallest device first [W/L].** Designing on the biggest phone
   hides overflow; start on the smallest supported width (SE-class /
   360dp compact), scale up. Pairs with window size classes: design
   compact first, verify 600/840 boundaries, 200% text.
4. **Responsive = min/max constraints, not fixed sizes [W].**
   Product grid: image fill-container, heart icon absolute-positioned
   (overlay, not in flow), text auto-layout fill, container max-width,
   each card min-width + fill. Compose: `LazyVerticalGrid(
   GridCells.Adaptive(minSize=160.dp))`, overlay icon in `Box` with
   `align(TopEnd)`. Flutter: `SliverGridDelegateWithMaxCrossAxisExtent(
   maxCrossAxisExtent:220)`, `Stack` + `Positioned` for overlay.
   Grid auto-layout (2D, separate row/column spacing, auto-fill,
   min-max) replaces nested 1D rows for bento/dashboard.
5. **Composition gaze lines [W/L].** Converging product lines point
   the eye at the text; cascading products wrap/frame text on the
   other side. Background imagery is a pointer, not decoration:
   arrange hero imagery so its lines/edges terminate at the headline
   or CTA. If imagery lines lead off-screen, flip/crop it.
6. **Handoff file is a designed product [W/L].** File structure:
   thumbnail → start page (links to PRD/research) → breakdown/problem
   → competitive analysis → design intentions/how-might-we →
   iterations. Developers judge the design by the file; messy file =
   distrusted design. Same for code: named tokens, decision record.
7. **Tool-promo majority [W].** Most of today's 33 reels are AI-tool
   promos, Figma tutorials, portfolio showcases — no requirement, no
   user thought, no transferable rule. Count unique design lessons
   (6 above), not reels watched. Reach/format ≠ teaching.

## GitHub + authoritative [V/O] — values settled, chrome changed

1. **Elevation + nav-bar now verified [V]** (androidx token source):
   elevation 0..+5 = 0/1/3/6/8/12dp; nav bar 64dp flexible / 80dp
   tall, elevation Level2 = 3dp, surfaceContainer, indicator
   CornerFull, icon 24dp, icon-label 4dp. Skill's old "do not quote"
   flag for these two is retired. Still unverified: M3 text-field
   56dp as a token (no ContainerHeight token; search bar 56dp IS
   verified), iOS tab/nav height, spring numeric tokens.
2. **Expressive chrome [V]**: flexible short nav bar replaces
   baseline (vertical items compact <600dp, horizontal 600–839dp,
   label visible to 2× text — grow height, don't truncate); docked/
   floating toolbar replaces bottom app bar (64dp, 16dp outside
   padding, 8dp center gaps, standard=surfaceContainer /
   vibrant=primaryContainer); expanded rail replaces drawer.
   Compose `ShortNavigationBar{}` / `HorizontalFloatingToolbar{}`;
   Flutter approximate `NavigationBar(height:64, labelBehavior:
   alwaysShow)` [S].
3. **Connected ToggleButton groups replace segmented buttons
   (Compose) [V]**: 2–5 peers, shape morph on press/select,
   single-select `Role.RadioButton`, checked filled / unchecked
   outlined icon; ButtonGroup pressed item expands, neighbours
   compress, overflow → menu, never wrap. Split button only for
   default-action + variations (pin BOM: stable SplitButtonLayout
   vs alpha SplitButton). Flutter keeps `SegmentedButton` (2–5;
   >5 chips).
4. **State-based text fields default [V]**: value+onValueChange
   overloads deprecated; hoist `TextFieldState`, `snapshotFlow`,
   `OutlinedSecureTextField` for passwords. Flutter discipline [S]:
   own `TextEditingController`, dispose, never recreate in build.
5. **Search contained style [V]**: bar 56dp, width 360–720dp,
   margins 24dp unfocused → 12dp focused; docked max 2/3 screen;
   full-screen surfaceContainerLow / bar surfaceContainerHigh.
   Compose `SearchBar(state=...)`; Flutter `SearchAnchor.bar`.
6. **Flutter material_ui/cupertino_ui decoupling [V]**: standalone
   packages, in-framework Material frozen/deprecated on the stated
   timeline; migrate imports `package:material_ui/material_ui.dart`,
   `dart fix --apply --code=migrate_design_widgets`, bridge is
   temporary and cannot fix missing Scaffold ancestors — test in
   debug. Design-library version is now an explicit dependency
   decision in both stacks (pin Compose BOM the same way).
7. **Pull-to-refresh / swipe-to-dismiss + non-drag alternative
   [V/S]**: Compose `PullToRefreshBox` / `SwipeToDismissBox`
   (errorContainer background + icon); Flutter `RefreshIndicator` /
   `Dismissible` with confirm + Undo. Every drag needs a tap path
   (overflow action / Undo) — WCAG dragging alternative, exact text
   flagged secondary-source, re-check w3.org before quoting.
8. **Feedback defaults [V]**: Flutter SnackBar with action no longer
   auto-dismisses — design explicit close, never stack action
   snackbars; scrim 32% (not black54); modal sheet respects
   `PopScope(canPop:false)` — guard unsaved-form sheets; TabBar
   indicator ≥24dp.
9. **Emphasized typography [V, alpha-flagged]**: baseline-only
   `Typography()` now derives emphasized styles; letterSpacing
   displayLarge −0.25sp, titleMedium 0.15sp, bodyMedium 0.25sp.
   Flutter [S]: emphasized = weight step, same size/line-height.

## Eval added

Case 15: chat optical spacing + expressive chrome (short nav bar
64dp, connected toggle group / SegmentedButton, state-based field,
action snackbar persistence).
