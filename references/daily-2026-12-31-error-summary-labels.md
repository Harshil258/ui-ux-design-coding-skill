# Daily 2026-12-31 — error-summary contract, label rules verified, Instagram 429 stop

Evidence marks: [V] opened official page, [O] repo-observed, [S] synthesis,
[W]/[L] watched frames / listened voiceover. Guide only — no source links,
no handles.

## 0. Instagram: honest zero today

- Backlog redesign-studio account retry: 3 attempted, 0 downloaded, exact
  empty-media error retained, not bypassed. Reels watched stays **0/200** —
  still the only backlog item. Same failure class four days running; do not
  burn a daily slot on the same codes without a changed condition [S].
- New-account discovery halted by a **429 stop** during account search.
  Per the absolute rule all Instagram work stopped for the day, no
  verification call. Counts: listed 0 / downloaded 0 / frames read 0 /
  voiceovers 0 / unavailable 3. Honesty gap: the screening script matched
  "429" by substring and did not retain the raw payload, so the exact error
  body is not on file; treated as real rather than risking another call.
  Tomorrow's first Instagram call must save its full response before
  screening. A caption-screened lead exists for tomorrow — caption signal
  only, no [W]/[L] evidence, nothing derived from it.
- **No Instagram rules added today.** Zero watched/listened means any rule
  would be caption-derived, which the watch+listen rule forbids. Today's
  sharpening is GitHub/docs only.

## 1. Error summary — the failed-submit contract [O][V]

A mature public-sector design system's error-summary component, read at
source (repo styles/template/script) plus its official component guidance.

### Requirement → user thought → decision
- Requirement: a long form fails validation on submit; errors may be
  off-screen, the user may be on a screen reader, each error must be
  findable and fixable without hunting.
- User thought: "It didn't submit. What did I miss, where is it, and is
  that the only one?" A toast or one red field off-screen answers none.
- Decision [V]: error summary at top **plus** inline error at each failing
  answer — both mandatory, never either/or. Focus moves to the summary;
  fixed heading; each summary item links to its answer; summary wording
  **identical** to inline wording; screen title gets an "Error: " prefix.
- Tradeoff: deliberate duplication and a focus steal, accepted because
  duplication makes the summary a reliable index — read the list once, tap
  through fixes, recognise each inline message as the same item [S].

### Exact anatomy [O][V]
- Container: padding 15px mobile / 20px larger, border **5px** solid error
  colour, no fill, no radius. Error red #ca3535 on white = **5.16:1**
  (recomputed with `scripts/contrast.py`, AA normal text pass).
- Title 24 bold; summary items bold, error-coloured links.
- Focus outline 3px; focus move is component behaviour (script focuses the
  summary on init unless disabled), not caller discipline [O].
- `role="alert"` in a **separate child container**, with a template comment
  explaining the race: focusing + alert on the same node causes
  screen-reader announcements to be missed [O]. Announcement channel and
  focus target are deliberately not the same node.
- Link targets [V]: single field → the field; multi-field (date parts) →
  **first field containing an error**; radios/checkboxes → **first
  option**. Never link to the group container.
- Row tap mechanics [O]: intercept the click, scroll the **label/legend
  into view first**, then focus the input with scroll prevented — default
  anchor scroll puts the input at top with its label off-screen, a field
  without context. Half-viewport rule: use the legend only if
  input-bottom minus legend-top < **half the viewport height**, else the
  label — explicitly so the field is not obscured by the software
  keyboard. This is the mobile-relevant gem.
- Inline pairing [V]: visually-hidden "Error:" prefix, field described-by
  the error id, group carries the error state.

### Flaws — do not copy blindly
- **Focus outline fails non-text contrast**: 3px #ffdd00 on white =
  **1.35:1** recomputed, below WCAG 1.4.11's 3:1. Mobile: error- or
  text-colour ring ≥2dp, not low-contrast yellow alone [O→computed].
- **"Always, even one error" is a page-reload assumption** [S]: in an
  in-place mobile form fitting one viewport, a summary duplicating the
  single inline error pushes fields down and steals focus from the field
  fixable immediately. Decision rule: summary mandatory when **≥2 errors
  or any error off-screen / form scrolls**; single on-screen error →
  focus that field + inline + announcement. Never summary-without-inline.
- **Double-announce risk** [S]: pick ONE announcement path — move
  accessibility focus to the summary heading **or** post a live-region
  announcement, never both.
- **No count in heading** [S]: "There is a problem" doesn't answer "how
  many?" — mobile heading carries the count ("3 things to fix").
- Summary rows need ≥48dp tap height, full-row target [S]. No dark-mode
  token set at source — map error to the platform error role, keep the
  5dp-class border weight as the signal, verify contrast per mode [S].
  Thinning to a 1dp outline + light fill demotes it to a notice [S].

### Rules for generated UI
1. Summary + inline, both, generated from the **same string object** so
   wording cannot drift.
2. ≥2 errors or any off-screen → summary + accessibility focus to its
   heading; single on-screen → focus field + inline + announce. Never
   leave focus on submit; never toast-only failure.
3. Row tap = label-first scroll (label + inline error + field visible
   above keyboard, half-viewport rule), then focus first erroneous
   sub-field / first option.
4. One announcement path: focus-to-heading XOR live-region, never both.
5. Anatomy: ~5dp error-colour border, 16dp padding, heading 20–24sp bold
   with count, rows ≥48dp bold error-coloured, focus ring ≥2dp.

### Code recipes (original, idiomatic)
Compose:
```kotlin
data class FieldError(val fieldId: String, val message: String)
// single source: summary row text == supportingText, same object

@Composable
fun ErrorSummary(errors: List<FieldError>, onJump: (String) -> Unit) {
    val focus = remember { FocusRequester() }
    LaunchedEffect(errors) { focus.requestFocus() } // focus XOR liveRegion
    Column(
        Modifier.fillMaxWidth()
            .border(5.dp, MaterialTheme.colorScheme.error)
            .padding(16.dp)
            .focusRequester(focus).focusable()
            .semantics { heading() }
    ) {
        Text("There is a problem (${errors.size})",
             style = MaterialTheme.typography.titleLarge,
             fontWeight = FontWeight.Bold)
        errors.forEach { e ->
            Text(e.message, color = MaterialTheme.colorScheme.error,
                 fontWeight = FontWeight.Bold,
                 modifier = Modifier.fillMaxWidth()
                     .heightIn(min = 48.dp)
                     .clickable { onJump(e.fieldId) }
                     // caller: bringIntoView(label+field), then focus field
                     .padding(vertical = 12.dp))
        }
    }
}
```
Flutter:
```dart
// errors: Map<String, String> fieldId -> message; inline errorText reads
// the same map entry as the summary row, so wording cannot drift.
class ErrorSummary extends StatelessWidget {
  const ErrorSummary({required this.errors, required this.onJump, super.key});
  final Map<String, String> errors;
  final void Function(String fieldId) onJump;
  // caller: ensureVisible(label) then focusNode.requestFocus()
  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Container(
      decoration: BoxDecoration(
          border: Border.all(color: scheme.error, width: 5)),
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Semantics(header: true, // focus heading XOR liveRegion announce
          child: Text('There is a problem (${errors.length})',
              style: Theme.of(context).textTheme.titleLarge
                  ?.copyWith(fontWeight: FontWeight.bold))),
        for (final e in errors.entries)
          InkWell(onTap: () => onJump(e.key),
            child: Container(
                constraints: const BoxConstraints(minHeight: 48),
                alignment: Alignment.centerLeft,
                child: Text(e.value, style: TextStyle(
                    color: scheme.error, fontWeight: FontWeight.bold)))),
      ]),
    );
  }
}
```

## 2. Screen-reader label rules now Apple-official [V]

Opened the official App Store Connect VoiceOver evaluation-criteria page
named in the unverified list. Now verified [V]:
- **Labels must not include control types or states** — otherwise
  VoiceOver speaks redundancy ("Unsubscribe checkbox, checkbox"); type and
  state belong to traits. The skill's "label = purpose only, no control
  type in label" line is now Apple-official, not just Android discipline.
- Labels concise, meaningful out of context (no "Click here"; repeated
  "Delete" must say which item), field label separate from value,
  decorative images ignored, temporary banners via accessibility
  notification, reading position must not reset on background reload,
  modal content traps the VoiceOver cursor, custom elements match native
  equivalents.
- Still open: that page does **not enumerate trait names/values**, so the
  trait-enumeration half remains do-not-quote. Remaining unverified:
  U01, U06, U09, U11, U12, U07/U08 narrowed.

## 3. Releases — nothing new since 2026-12-30

- Compose/Material3 [V opened]: every group still Dec 16, 2026; stable
  Compose 1.13.1, material3 1.5.0, BOM 2026.12.00 stands.
- Flutter 3.50.4 / Dart 3.14.4 [search]; material_ui 1.14.0, cadence pause
  continues [search]; HIG last tracked change 2026-12-17 [search,
  third-party tracker]; WCAG 2.2 AA target, WCAG 3 draft still Dec 9
  [search]. All pins stand; no version text changes.
