# Designer thought process — requirement first, proven UI, sharper every time

A designer is not who just makes designs. A designer understands the app's
requirement, understands what the user is thinking at each moment, and only
then decides what the screen must do. This file is the skill's own thought
process: run it before generating or redesigning any UI, and record the
decision so the next UI starts from past experience instead of from zero.

Evidence marking: [O] observed in watched frames / heard in voiceover /
verified in official docs, [S] synthesis. Guide only — no source links,
no handles.

## 0. The one rule above all rules

**Never design from the caption, the brief's adjectives, or the pretty
reference. Design from the requirement and the user's thought.**

"Modern, clean, premium" is not a requirement. A requirement sounds like:
"a returning user must re-order yesterday's food in under 10 seconds with
one hand, while the business still gets one promo slot." Every layout
decision must be traceable to a sentence like that. If a decision cannot
name the requirement and the user thought it serves, it is decoration —
cut it or demote it.

## 1. The thought process (run in this order, every screen)

### Step 1 — Requirement sentence
Write one sentence per screen: who, in what state, must accomplish what,
how fast / with what constraint, and what the business must also get.
- Returning vs first-time user changes the whole screen (repeat-first vs
  teach-first). State which one this screen is for; if both, personal
  content settles above discovery, never interleaved.
- If the requirement is missing or vague, derive it from the app's core
  loop (the action the app exists for) and state the assumption in the
  decision record (§4). Do not silently design for "everyone".

### Step 2 — User thought model
Model the user's head, in their words, at three moments:
1. **First glance (0–1s):** "What do I look at first?" — exactly one
   worker element must answer this. Blur test: squint/blur the screen;
   one "start here" must survive. Two saturated heroes = no hierarchy.
2. **First tap:** "What do I tap first?" — the primary action must be
   the most saturated, largest-target, thumb-reachable element, labelled
   with the verb the user would say ("Reorder", "Book", "Pay ₹499"),
   not the system's noun ("Submit", "Proceed").
3. **Repeat:** "How fast can I do the thing I did last time?" — repeat,
   recents, favourites and saved state are first-class content, settled
   above discovery and promotion. Personalise content, never position:
   stable anchors, changing contents.

Also name the fear at this screen (wrong charge? wrong size? lost
progress? looking foolish?) and put the reassurance next to the verb it
protects: price + ETA together, size + stock + return note together,
balance next to Pay. State lives beside its verb, never in a distant
header the user must memorise while scrolling.

### Step 3 — Competition budget
Every element spends from one budget: size, saturation, weight, motion,
position. Audit the screen top to bottom (surgery order):
- **Demote before you add.** Hierarchy is created mainly by shrinking
  what does not serve the requirement (logo, hero, balance, promo) to
  fund what does. Adding emphasis to everything emphasises nothing.
- ≤1 saturated hero + ≤1 primary CTA per viewport. Brand colour is
  structure (bands, headers, selected states), neutral on content;
  chrome is the lightest layer — a dark saturated tab bar out-shouts
  the content it navigates.
- Background carries emotion, text carries clarity: background ≈55–70%
  of pixels but ~10% of attention; text ≈5–10% of pixels, ~45% of
  attention. Text over photo only on a simplified photo, short headline,
  one CTA. Prices and body text never sit on glass or imagery.
- Promo settles last, always. If promo must exist, it earns its slot
  after the task is completable above the fold.

### Step 4 — Settling order
Elements settle in the order the user thinks, not the order the org
chart thinks:
**state → personal → discovery → promotion → exhaustive.**
- State: what is true for me right now (order arriving, battery %,
  points to reward, cart total) — compact, neutral, its own strip;
  verbs ≠ state ≠ records, never interleave them in one rail.
- Personal: favourites (≤4, stable, user-editable), recents, repeat.
- Discovery: catalogue as a comparable grid; rails only for personal /
  ranked content, grid for comparable inventory, accordion for deep
  taxonomy. First real, actionable item above the fold — a discovery
  screen whose first restaurant/product needs a scroll has failed.
- Promotion, then exhaustive lists behind See-all.
Cold start: no empty labelled sections. A section with nothing personal
yet shows discovery or does not exist; it never shows a grey void
teaching the user the app is empty.

### Step 5 — Fields and friction
- ≤2 fields before the task starts. Confirm, don't fill: pre-filled
  pickup, saved address, last size — user confirms or edits, never
  retypes what the app already knows.
- Recents/favourites before the keyboard. Search opens to answers,
  not to an empty box.
- Optional legs on demand: multi-city, gift wrap, add-ons appear as an
  "add" action inside the flow, never as an up-front choice that taxes
  the 95% who don't need it. Removing a field must not delete a real
  use case — keep the escape hatch.
- Every icon that carries a destination gets a label. Icon-only is for
  universal verbs (search, close, back) and nothing else.

### Step 6 — Motion with a reason
Motion explains where things came from and where they went; it is the
user's spatial memory, not entertainment. Settling choreography:
title → media → affordance → state, staggered, ease-out 200–300ms,
press scale ~0.96. State changes swap in place inside a stable frame
(same map, same sheet, content swaps) — navigating to a new screen per
state destroys the user's place. Decoration-only motion gets cut;
respect reduced-motion. (Full schema: SKILL.md motion specification.)

### Step 7 — Verify like a user, not like the author
- Blur test (one start-here), 1-second test (requirement answerable),
  thumb test (primary action reachable one-handed), repeat test
  (yesterday's task in ≤2 taps), cold-start test (no empty sections),
  dark-mode test (token swap, not inversion; check the pair actually
  stacked for contrast — muted on muted fails AA silently).
- States are mandatory: default, pressed, focus, disabled, loading,
  empty, error, success. An undesigned state is an undesigned screen.
- Score with the review rubric in SKILL.md before calling it done.

## 2. Proven examples (past experience to reuse, not reinvent)

Each entry: requirement → user thought → decision → why it worked.
Retrieve the closest analogue before designing; adapt, don't copy.

1. **Super-app Home.** Requirement: returning user reaches their usual
   service instantly; business wants cross-sell. Thought: "my usual
   thing, where it always is." Decision: quiet header → Your Favourites
   ≤4 stable → balance in its own compact neutral strip → catalogue
   grid (not twin horizontal rails) → previous activities with one-tap
   Repeat → promo last. Why: verbs, state and records never compete in
   one rail; demoting hero/logo funded the task. [O]
2. **Map-first rides.** Requirement: book a ride without typing.
   Thought: "is the pin where I am? what will it cost, how long?"
   Decision: map ≥55–65% of viewport, floating chrome, pickup
   confirm-not-fill, recents/favourites before keyboard, sheet detents
   with camera re-centre so the pin is never under the sheet, ETA and
   price always together. [O]
3. **Food discovery.** Requirement: order food fast, business wants
   promo seen. Thought: "what can I actually order, now?" Decision:
   delivery context → search → cuisines under search → filters with
   Favourites as a composable chip → first orderable restaurant above
   the fold → promo below restaurants. Why: promo above content taxes
   every hungry user for a minority conversion. [O]
4. **Variant picker (fashion).** Requirement: choose size/colour
   without fear of wrong purchase. Thought: "is my size available, what
   if it doesn't fit?" Decision: stock honesty on the swatch itself
   (not colour-only signalling), sticky Add-to-Bag bar with price,
   return reassurance beside the verb. [O]
5. **Tab surgery.** Requirement: buried-but-loved feature must surface.
   Thought: "where is the thing I use every week?" Decision: tab bar
   holds only top-frequency destinations; freed slots go to Favourites /
   Basket / Pass / Watch; Explore demotes into More. Navigation is a
   frequency ranking, not an org chart. [O]
6. **Deciding number.** Requirement: compare options quickly. Thought:
   "which one gives me most?" Decision: the deciding number (points
   earnable, temperature, price, rating+count) gets the largest type in
   the card, with one inline quick action; everything else is metadata.
   Card anatomy: image → name → deciding number → 1–2 metadata → one
   quick action. [O]
7. **Light/dark settling.** Requirement: same hierarchy in both themes.
   Thought: unchanged — "what first, what tap" must not change at
   night. Decision: token swap with per-theme contrast verification,
   visual-weight budget held constant, background emotion / text
   clarity split preserved. [O]
8. **Animation settling (Flutter).** Requirement: screen feels alive
   without feeling slow. Thought: "did it understand my tap, where did
   that go?" Decision: choreographed settling order, implicit before
   explicit animation, Hero only for true continuity, every controller
   disposed. Motion answers the thought; it never performs. [O]

9. **Optical spacing (chat).** Requirement: conversation feels
   balanced. Thought: "why does one side look emptier?" Decision:
   bare system text 24 from edge; filled user bubble 16 from edge +
   16 inside. Why: spacing is measured to the text/optical edge, not
   the container; equal container margins make bubble text cramped.
   Asymmetry with a reason beats symmetry by habit. [O]

10. **Surface cost + colour removal (dense grid).** Requirement:
   compare many items fast on a calm screen. Thought: "why does
   everything shout equally?" Decision: drop per-cell card surfaces
   (padding becomes inter-card whitespace, surface returns only as
   pressed/hover state) and remove colour in order — chrome, chips,
   ground, card backgrounds, summary block — leaving accent only on
   the primary action/number. Why: container cost multiplies per
   cell; saturation in chrome taxes every glance. Hierarchy funded
   by removal, not addition. [O]

11. **Hierarchy by job + AI trust (utility home / agent).**
    Requirement: 15 equal icons, user in a hurry; agent acting while
    user absent. Thought: "book now / is it on time" and "do I still
    feel in control?" Decision: rank by frequency×urgency — #1 job
    biggest + only accent with constraint in its label, status answers
    on cards before the tap, destructive label carries fear-answer,
    tail demoted monochrome; CTA label morphs with selection
    ("Pick a time" → "Choose seats for 10:40 PM"). For agents:
    permission tiers by irreversibility + visible activity + undo
    ship before capability; invisible cost (tokens/credits) becomes
    a visible number beside its verb. Why: completeness is not
    hierarchy, and trust is a control surface, not a feature list.
    Full catalog: `ai-first-product-design-complete-account.md`. [O]

12. **Due-first, not list-first (medication / any time queue).**
    Requirement: user must take the dose due now, not browse six
    equal pills. Thought: "which one, right now, did I already take
    the earlier one?" Decision: taken dose = one quiet line above;
    due-now items grouped in one card with Skip/Take pair; week
    rings replace % chart so the missed day shows itself; rest of
    day by time with object drawn as it looks; refill = quiet row.
    Why: a list sorted by inventory answers the database; a queue
    sorted by due-time answers the person. Frame-verified across
    100 before/after covers. [W]

13. **One action, one affordance (product card).** Requirement: tap
    card to open product. Thought: "the card is the button — why is
    there another button saying the same thing?" Decision: whole-card
    link, inner CTA removed, pressed state + a11y label carry the
    affordance, price/rating stay as trust anchors; nested corners
    concentric (outer = inner + padding). Why: a second affordance
    for the same verb spends competition budget and teaches users the
    card itself might not be tappable. [W]

14. **Ambient proves non-attention (always-on / idle surface).**
    Requirement: glanceable fact with zero false alarm. Thought:
    "is something happening, or is it just on?" Decision: ambient is
    a different design — dead-black ground, outline type, one fact —
    never the active screen dimmed. Why: dimmed-identical reads as
    an event; the interruption ladder escalates badge→modal, ambient
    must de-escalate below badge. Same logic as heads-up: peek is
    earned, drawer is default. [W+L/V]

15. **Hero number answers, stage sells (fitness / score home).**
    Requirement: returning user must know today's session, its cost
    in minutes, and start in <3s. Thought: "am I on track, what is
    it, how long?" Decision: date strip (done/today/future three
    treatments) → hero card with duration numeral 4-8x label size,
    verdict/meta line, Start verb inside the hero → state-on-row
    list. Background mood field carries emotion, card carries proof;
    one accent family, status colour one meaning. Why: numbers rank
    faster than sentences; demoted fees/ranges are portfolio grammar,
    in product the demoted decision is the harm. [W]

## 3. Learning loop — how experience compounds

New evidence enters this skill only by **watching and listening**, never
by caption alone:
1. Download the video; extract frames (≥8 per reel, more for motion)
   and read them visually — before/after states, cursor/selection,
   settling order, what actually changed on screen.
2. Transcribe the audio locally and listen for intention: the verbs
   (reduce / move up / combine / remove / bring back), the problem as
   the designer states it, the user thought they model. Music-only
   reels are marked as such; their evidence is frames only.
3. Extract in this shape: requirement → user thought → decision →
   tradeoff → proven example (§2 format). A rule without its
   requirement and tradeoff is a caption, not knowledge.
4. Mark [O] only what frames/voiceover/docs actually show; dp/% values
   inferred from video are [S] buildable specs, never quoted as
   measured fact. Concept redesigns prove reasoning, not metrics —
   say so.
5. Dedupe against existing rules: a repeated pattern across accounts
   strengthens a rule (note the count); a contradiction is resolved
   explicitly with the condition that decides each side, never by
   silently overwriting.
6. Add/extend an eval case for every new rule that changes generated
   output, so the next agent's UI is tested against the lesson.

## 4. Decision record (write one per generated/redesigned screen)

```text
Screen:
Requirement (one sentence):
User state (returning / first-time / stressed / browsing):
First glance / first tap / repeat path:
Worker element (the one thing first):
Demoted or removed (and what it funded):
Settling order applied:
Proven analogue reused (§2 entry or reference):
Tradeoff accepted:
Verification (blur / 1s / thumb / repeat / cold-start / dark / states):
```

A screen shipped without this record is a guess. A skill that keeps
these records gets sharper: the next similar requirement starts from
the last decision and its outcome, not from a blank canvas.

## 5. Anti-patterns (each one is a thought-process failure)

- Designing the pretty screen first, inventing the requirement after.
- Two heroes, two CTAs, promo above the task — budget spent on the
  business's thought, not the user's.
- Personalising position (sections move between visits) — destroys
  muscle memory; personalise content only.
- State separated from its verb (balance in header, Pay at bottom).
- Empty labelled sections at cold start.
- Icon-only destinations; unlabelled tab surgery.
- Fields the app could have pre-filled; keyboard before recents.
- Motion that performs instead of explaining; new screen per state.
- Quoting caption claims or concept redesigns as measured proof.
- Copying a reference screen's look without its requirement — the
  look was the answer to a question your app may not be asking.

## 6. Decision checklist (all must pass before output)

- [ ] Requirement sentence written; returning vs first-time stated.
- [ ] First glance: one worker element survives blur/squint test.
- [ ] First tap: primary verb in user's words, thumb-reachable, ≤1
      saturated CTA per viewport; habit spot respected.
- [ ] Repeat path ≤2 taps; personal content above discovery, promo
      last; positions stable across visits.
- [ ] Fear named; reassurance beside its verb; price/state on the
      control and recomputing with every choice.
- [ ] Demoted/removed list exists — hierarchy funded by demotion.
- [ ] Settling order state → personal → discovery → promo →
      exhaustive; background emotion / text clarity; accent rationed.
- [ ] ≤2 fields before task; confirm-don't-fill; recents before
      keyboard; friction only where irreversible, undo where not.
- [ ] Motion explains origin/destination; numbers synced to shape;
      reduced-motion respected.
- [ ] States designed: default/pressed/focus/disabled/loading/empty/
      error/success; cold start has no empty labelled sections.
- [ ] Contrast verified on the actual stacked pair (≥4.5:1 text);
      state never colour-only; targets ≥44pt/48dp.
- [ ] Proven analogue retrieved from §2 / mindset reference; decision
      record (§4) written.

## 7. Self-review scoring (score before shipping; <16/20 = revise)

Score each 0–2 (0 absent, 1 partial, 2 proven on screen):
1. Requirement clarity  2. One worker element  3. User-thought
sequence (glance/tap/repeat)  4. Demotion-funded hierarchy
5. State/price beside verb  6. Settling order + background/text
budget  7. Friction in trust order  8. Motion with reason
9. States + cold start + dark mode  10. Evidence honesty ([O] only
what frames/voice/docs show; no caption claims as proof).
Any 0 on 1–5 blocks output regardless of total. Record score in the
decision record; a repeated low dimension becomes the next learning
target — that is how past experience sharpens the next UI.

16. **One bleed, proof on the artefact (product hero).**
    Requirement: product must feel premium and its price defended.
    Thought: "is it worth it, what exactly do I get?" Decision:
    one non-informative bleed (product breaks card edge), spec
    callouts with leader lines on the object, rating pill on the
    photo edge, itemised bundle price under the CTA; saturation
    spent here, withdrawn on the working screen. Why: proof
    detached in a trust section is read after the decision, if
    ever; proof on the artefact is read during it. [W]

17. **The limit is part of the state (quantity boundary).**
    Requirement: stock-limited stepper must never let the user select
    more than can be fulfilled. Thought: "the + still works, so 11
    must be available" — every reachable value is a promise; a later
    correction feels like the app took something away. Decision: one
    state holder with the boundary inside it; value clamps at the
    limit, + stops with the reason named, validity is one Boolean —
    state → decision → outcome, not a screen per state. Why:
    impossible states unrepresentable means no screen can promise
    what the product cannot do; the limit speaks at the moment of
    intent, not at checkout. [W+L]

18. **Polish is not proof (review gate).**
    Requirement: a finished-looking screen must be judged on whether
    users complete the task, not how premium it screenshots. Thought:
    reviewer "it looks polished, so it must be easy"; actual user hits
    the unpolished path (error, empty, offline, long content) nobody
    reviewed because the happy path looked done. Decision: two separate
    gates — visual score and observed task success (first tap,
    completion, error recovery); review ugly states deliberately;
    screenshot approval alone never ships. Why: aesthetic quality
    actively masks usability failure; the mask lifts in real use, where
    fixing costs most. Verify like the user: primary task + one failure
    path at 200% text; if either fails, polish is irrelevant. [W+L]

19. **The ending is the product (post-payment success).**
    Requirement: after paying, the next screen must remove doubt and
    start the value, not just confirm a transaction. Thought: "did it
    work, what did I get, when am I charged again, where do I begin?"
    Decision: fixed order — what you got, what comes next (next charge
    date + cancel path), first step as single CTA; never home dump +
    1s Success chip. Why: the flow is judged by its ending, and
    subscription anxiety peaks exactly there — next-charge/cancel is
    trust, not fine print. Verify: test purchase; success screen must
    answer got/next/first-step without scrolling or tapping away. [W+L]

20. **The summary is an index, not a duplicate (failed submit).**
    Requirement: long form fails validation, errors off-screen, user
    may be on a screen reader. Thought: "what did I miss, where is
    it, is that the only one?" Decision: error summary + inline
    errors from the same string (identical wording), heading with
    count, focus to heading XOR live-region (never both), row tap
    scrolls label+error+field above the keyboard (half-viewport
    rule) then focuses first erroneous sub-field/first option.
    Single on-screen error skips the summary and focuses the field.
    Why: duplication makes the summary a reliable index; a toast or
    one red field answers none of the three questions. [O][V]

21. **Refresh must prove itself (feed/list).** Requirement: data ages,
    user wants freshness without losing place. Thought: "is this
    current, did my pull work, did anything change?" Decision: PTR is a
    manual override on automatic freshness, with a visible non-gesture
    trigger; old content stays, indicator progress = pull fraction,
    result announced once with last-updated, failure keeps stale data
    + Retry. Why: a spinner answers only "did it work"; freshness and
    change need their own signals, and gesture-only excludes users.
    [V]
