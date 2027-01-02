# Daily 2027-01-02 — pull-to-refresh contract; author account closed

Evidence: [W] watched frames, [L] listened/transcribed, [V] verified official
docs opened today, [S] synthesis. Guide only — no source links, no handles.

## Counts

- Instagram watch+listen: finished the author account started 2027-01-01,
  remaining 16 reels: 14 downloaded, 252 frames read (+6 zooms), 14
  transcripts, 11 usable voiceovers, 3 music-only (frames = evidence),
  2 unavailable (empty-media, not bypassed), 0 real 429. Account closed:
  61/64 watched, 3 unavailable total. Backlog account still 0/200,
  retries paused until a changed condition (not retried today).
- GitHub/docs: no new stable releases since 2027-01-01 [V] (AndroidX
  latest entry 2026-12-21; Flutter next stable Feb 2027, branch cutoff
  Jan 5; HIG no update evidence; WCAG 2.2 AA stands — a WCAG 3.0 editor's
  draft on a preview host is unverified, do-not-quote).

## Instagram yield: corroboration, no new rule [W][L]

Remaining reels were older tutorial/tool/trend style, ~8 unique concepts
of 14 (one tutorial reposted verbatim; tool demos; repeats of Jan 1
patterns). Trend pairs (flat/no-shadow ✗ vs volumetric/tactile ✓, loaded
bento ✗ vs minimalist bento ✓) corroborate technique-contrast + bento
demotion, add no lever. A card-switch at 600ms + 300ms auto-advance is
presentation pacing — rejected for product (shared-element 300ms stands;
never auto-advance a selection UI). Glass-mask headline rejected
(glass = chrome only, never type). Correction: frames label a font
"Inter Tight" where caption/transcript said "Inter" — caption claims
about specifics are not evidence. Next IG day: start a new account.

## Pull-to-refresh & overscroll contract [V][S]

Requirement: data ages; user wants freshness without losing reading
position, plus proof it happened. Thought: "Is this current? Did my pull
work? Did anything change?" A spinner answers only the middle question.

1. **PTR never stands alone** [V]: automatic refresh on cadence/focus
   return + a visible non-gesture trigger (official Compose sample:
   app-bar Refresh IconButton, disabled while refreshing — "accessible
   alternative"). Gesture-only is undiscoverable and fails dragging-
   alternative accessibility.
2. **Same-frame state** [V]: set `isRefreshing=true` before the next
   frame or the indicator hides/reappears; clear only when new data is
   applied and visible. Old content stays composed — skeleton is
   first-load only, never a PTR swap [S]. Duplicate triggers while
   refreshing are no-ops.
3. **Threshold legible + cancellable** [V]: pre-threshold progress =
   pull fraction (Compose `state.distanceFraction` determinate arc;
   Flutter fade to opaque; Cupertino tick reveal), full opacity exactly
   at threshold; release/reverse before it cancels with no fetch. Ship
   the platform default threshold token — its dp is not published,
   do-not-quote, never hard-code a guessed value.
4. **Placement = scope** [V]: indicator centred over the refreshing
   collection near its top, clear of the app bar (Flutter
   `displacement 40`, `edgeOffset` raised to clear app bar, elevation 2,
   margin 4 / padding 12; Compose TopCenter default). Never attached to
   or scrolling away with a card; section data wraps that section's
   scrollable only [S]. Overlay (Material) preserves position; in-flow
   (Cupertino sliver) holds space — platform idiom, never both [S].
5. **Short/empty content still refreshes** [V][S]: Flutter
   `AlwaysScrollableScrollPhysics`; Compose empty state as a LazyColumn
   item, never replacing the scrollable. Most common generated-code PTR
   bug: works with 50 demo items, dead in production empty state.
   Cupertino control needs bouncing physics — clamping can never arm it.
6. **Announce result once; failure keeps data** [V][S]: completion
   announced once via semantics/live region with last-updated ("Updated
   just now", "3 new orders" — HIG title only if it adds value, never
   to explain the gesture). Failure: stale content stays + inline
   banner with Retry, never clear to an error screen. Hold indicator
   ≥500ms total on fast fetches so it doesn't flash unreadably —
   `refreshMinVisible=500ms` is [S], not an official value.

Compose: `PullToRefreshBox(isRefreshing, onRefresh) { LazyColumn {...} }`
+ app-bar refresh button disabled while refreshing.
Flutter: `RefreshIndicator(onRefresh: futureBoundToDataApply,
displacement: 40, child: ListView(physics:
AlwaysScrollableScrollPhysics()))`; iOS flavour =
`CupertinoSliverRefreshControl` first sliver + bouncing physics.
Do-not-quote: Compose positional-threshold dp, Cupertino default
trigger/extent (private constants).
