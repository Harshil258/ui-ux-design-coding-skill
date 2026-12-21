# Component anatomy + code recipes (hour 2)

Contents: tokens in 5 stacks · button · card · text field · OTP · bottom sheet ·
list row · tab bar · toggle · empty/error/loading states · flip-card motion ·
review checklist. Every recipe uses the SKILL.md tokens: 8pt grid, 16 margin,
24 card padding, radius 8/12/16/20/pill, tap 48 (min 44), 150/200/300ms
ease-out `cubic-bezier(.22,1,.36,1)`, press scale .96, stagger 40ms.
Proof frames: `screenshots/15-card-ui-design-*.jpg` (card hierarchy),
`screenshots/alexbuildsui-otp-verification.jpg` (OTP cells, accent ring),
`screenshots/janm-ux-flip-card-interaction.jpg` (fintech card + quick actions),
`screenshots/20-button-ui-design-*.jpg`, `screenshots/07-8-mobile-navigation-*.jpg`.

## 1. Tokens, five stacks (same numbers, different syntax)

```ts
// React Native / TypeScript — single source, import everywhere
export const T = {
  s: {1:8, 2:16, 3:24, 4:32, 5:40, 6:48}, margin: 16, cardPad: 24,
  r: {sm:8, md:12, lg:16, xl:20, pill:999},
  type: {caption:12, label:13, body:14, bodyLg:16, title:18, h:24, display:31},
  dur: {fast:150, base:200, slow:300}, pressScale: 0.96, stagger: 40,
  tap: 48, tapMin: 44,
  color: {bg:'#F7F8FA', surface:'#FFFFFF', ink:'#14181F', muted:'#6B7280',
          accent:'#2563EB', danger:'#DC2626', success:'#15803D'},
  dark:  {bg:'#0E1116', surface:'#171C24', ink:'#F2F4F7', muted:'#A0A6AE'},
} as const;
```
```dart
// Flutter
abstract final class T {
  static const s1=8.0, s2=16.0, s3=24.0, s4=32.0, margin=16.0, cardPad=24.0;
  static const rSm=8.0, rMd=12.0, rLg=16.0, rXl=20.0;
  static const durFast=Duration(milliseconds:150), dur=Duration(milliseconds:200),
               durSlow=Duration(milliseconds:300);
  static const ease=Curves.easeOutCubic; // ≈ cubic-bezier(.22,1,.36,1)
  static const tap=48.0, tapMin=44.0, pressScale=0.96;
}
```
```swift
// SwiftUI
enum T { static let s1:CGFloat=8, s2:CGFloat=16, s3:CGFloat=24, margin:CGFloat=16
  static let rMd:CGFloat=12, rLg:CGFloat=16, rXl:CGFloat=20, tap:CGFloat=48
  static let durFast=0.15, dur=0.20, durSlow=0.30
  static let ease=Animation.timingCurve(0.22,1,0.36,1,duration:0.20) }
```
```kotlin
// Jetpack Compose
object T { val s1=8.dp; val s2=16.dp; val s3=24.dp; val margin=16.dp
  val rMd=12.dp; val rLg=16.dp; val rXl=20.dp; val tap=48.dp
  const val durFast=150; const val dur=200; const val durSlow=300
  val ease=CubicBezierEasing(0.22f,1f,0.36f,1f) }
```
Tailwind: `p-6` card, `m-4`/`px-4` margin, `gap-2` in-group, `gap-6` between
groups, `rounded-2xl` (16) card / `rounded-xl` (12) button, `h-12` button,
`duration-200 ease-out active:scale-[.96]`, `text-xs/sm/base/lg/xl/2xl`.

Rule: **why** — one numeric system across stacks means a design review checks
numbers, not taste. **Fail:** any literal 10/14/18/20px spacing, radius 10/14,
duration 250/400 in component code (run `scripts/token_lint.py`).

## 2. Button — anatomy + states
Anatomy: container h48, min-width 88, horizontal padding 24, radius 12 (16 for
full-width mobile CTA), label 16 semibold centered, optional leading icon 20px
+ 8px gap. Hierarchy: primary filled accent/white text → secondary 1px border
`ink 12%`/ink text → tertiary text-only accent → destructive filled danger or
danger text, separated ≥24px from primary. One primary per view.
States: default · pressed scale .96 + 8% darken, 120ms · focus-visible 2px
accent ring offset 2 · disabled: surface-muted bg, muted text ≥4.5:1 if it
carries information, plus reason text adjacent (never silent-disabled) ·
loading: spinner 20px replaces label, width locked, `aria-busy`, no double-tap.
Label = verb+object; price inside/under CTA on checkout ("Pay ₹499").
```tsx
// React Native
<Pressable onPress={pay} disabled={busy} accessibilityRole="button"
  accessibilityState={{disabled:busy,busy}}
  style={({pressed})=>[styles.cta,{transform:[{scale:pressed?0.96:1}]}]}>
  {busy ? <ActivityIndicator color="#fff"/> : <Text style={styles.ctaText}>Pay ₹499</Text>}
</Pressable>
// styles.cta:{height:48,borderRadius:16,backgroundColor:T.color.accent,
//   alignItems:'center',justifyContent:'center',paddingHorizontal:24}
```
```swift
Button("Pay ₹499"){ pay() }.frame(maxWidth:.infinity,minHeight:48)
  .background(Color.accentColor).foregroundStyle(.white)
  .clipShape(RoundedRectangle(cornerRadius:16)).font(.headline)
```
Fail: h<44, two filled accent buttons, "Yes/No" labels, disabled with no reason.

## 3. Card — anatomy (proof: screenshots/15-*.jpg)
Order top→bottom, 8px in-group gaps, 16–24 between groups:
image (radius = card radius − inset, min 8) → title 18 semibold 1–2 lines →
meta 13–14 muted → rating/price row (price 16–18 bold, unit muted) → actions.
Padding 24 equal; radius 16–20; border 1px ink 8%; shadow blur ≥3× offset,
opacity ≤10%. Whole card is the tap target when it navigates; inner actions
≥44 tall and stop propagation. In the proof frame the three actions
(Book now / Save / Share) are equal outline buttons — hierarchy fix: Book now
filled accent, Save/Share ghost, because one primary per view.
```dart
Container(padding:const EdgeInsets.all(T.cardPad),
  decoration:BoxDecoration(color:surface,borderRadius:BorderRadius.circular(T.rXl),
    border:Border.all(color:ink.withValues(alpha:.08))),
  child:Column(crossAxisAlignment:CrossAxisAlignment.start,children:[
    ClipRRect(borderRadius:BorderRadius.circular(12),child:image), // 20-8 inset
    const SizedBox(height:T.s2), Text(title,style:title18),
    const SizedBox(height:T.s1), Text(meta,style:muted14)]))
```

## 4. Text field — anatomy + validation timing
Label 13 medium above, 8px gap; field h≥48 (56 for single-column mobile forms),
padding-x 16, radius 12, border 1px ink 12%; placeholder muted, never the label.
Focus: border accent 2px + halo 4px accent 15%, 150ms. Error: border danger,
message 13 danger + icon below, 8px gap; validate on blur, re-validate on type
after first error; never validate a pristine field while typing. Helper text
13 muted. Keyboard type + autofill hints mandatory (`one-time-code`, `email`,
`tel`); password field gets show/hide toggle ≥44 target + Caps-Lock warning on
web. Success state only when it prevents a later error (username available).
```kotlin
OutlinedTextField(value,onValueChange,label={Text("Email")},isError=error!=null,
  supportingText={ error?.let{Text(it,color=MaterialTheme.colorScheme.error)} },
  modifier=Modifier.fillMaxWidth().heightIn(min=56.dp),
  shape=RoundedCornerShape(T.rMd), singleLine=true,
  keyboardOptions=KeyboardOptions(keyboardType=KeyboardType.Email))
```

## 5. OTP — frame sequence (proof: alexbuildsui-otp-verification.jpg)
Cells: 4–6 boxes, each ≥48×56, radius 12–16, gap 8–12, digit 24 semibold
centered; filled cell border accent (proof frame: orange ring on all filled
cells), active cell 2px accent + halo, empty border ink 12%. Title 24 bold,
subtitle 14 muted naming masked destination ("sent to ••• 0148").
Sequence: type → auto-advance (no tap) → last digit → auto-submit, cells lock,
"Verifying…" 14 muted → success: borders success + check morph 200ms, hold
400ms, navigate → error: shake x ±8, 3 cycles, 300ms total, borders danger,
clear cells, error text + resend countdown (30s, then "Resend code" enabled).
Paste fills all cells; backspace on empty moves back and clears; SMS autofill
(`one-time-code` / SMS Retriever) fills without typing. Reduced motion: no
shake, border+text only.

## 6. Bottom sheet
Scrim ink 40% fade 200ms; sheet radius-top 20, padding 24, drag handle
40×4 radius pill ink 20%, 8px from top; enter y+100%→0, 300ms ease-out;
drag-dismiss with velocity threshold, snap back if <30% dragged; max height
92% viewport, content scrolls inside; primary action sticky at sheet bottom
with safe-area padding 16+inset. iOS: detents medium/large; Android: modal
bottom sheet, predictive-back shrinks sheet. Never sheet for a destructive
confirm — use dialog with verb labels.

## 7. List row / settings row
Min height 56 (48 dense), padding-x 16, leading icon/avatar 40 (radius 12 or
circle), 16 gap, title 16, subtitle 13–14 muted, trailing value 14 muted +
chevron 20 muted / toggle / badge. Separator hairline ink 8% inset to text
start (72px), never full-bleed under avatar. Whole row tappable ≥44; swipe
actions reveal 72px-wide actions, destructive last in danger. Grouped settings:
section label 13 muted uppercase above, group card radius 16, rows inside.

## 8. Tab bar (mobile primary nav)
4–5 items max, icon 24 + label 11–12, bar height 56+safe-area (iOS 49+inset
native; Android navigation bar 80 with indicator pill). Active: filled icon +
accent (+ M3 pill indicator accent 12%); inactive outline icon muted. Badge:
min 18 diameter, danger bg, white 11 bold, top-right of icon, cap "99+".
Hide on scroll-down / reveal scroll-up only for content feeds, never when it
holds the primary action. Center FAB only if creation is the core loop.

## 9. Toggle / switch
Track 52×32 (iOS 51×31 native), thumb 28, travel 20, 200ms ease-out; ON accent
track + check icon in thumb (state not color-only); OFF track ink 16%. Whole
row tappable; label 16 left, description 13 muted under label when consequence
is non-obvious; haptic light on change (iOS selection / Android tick).
```tsx
// Tailwind web toggle thumb: translate-x-0 -> translate-x-5 (20px), duration-200
<button role="switch" aria-checked={on} onClick={toggle}
  className={`h-8 w-[52px] rounded-full p-0.5 transition-colors duration-200 ${on?'bg-blue-600':'bg-zinc-300'}`}>
  <span className={`block h-7 w-7 rounded-full bg-white shadow transition-transform duration-200 ease-out ${on?'translate-x-5':''}`}/>
</button>
```

## 10. States every screen must ship (pass/fail)
- **Loading:** skeleton matching final layout if >300ms; spinner only inside
  the tapped control; never blank screen, never layout shift on arrival
  (reserve image aspect-ratio boxes).
- **Empty:** icon/illustration ≤120px, title 18 semibold, one-line why 14
  muted, one primary action that creates/fixes; first-run empty ≠ filtered
  empty (filtered gets "Clear filters").
- **Error:** what happened + what to do + retry button; preserve user input;
  offline = cached content + banner, not dead screen.
- **Success:** confirm in place (check morph / snackbar), next step offered;
  no dead-end "Done" screens without a route onward.
- **Partial:** some sections loaded, failed section retries alone.

## 11. Flip card motion (proof: janm-ux-flip-card-interaction.jpg)
Fintech card front (balance context, quick actions Top up/Send/Freeze/Details
below, one filled = primary). Flip spec: tap card → rotateY 0→180, 450ms
`cubic-bezier(.22,1,.36,1)`, perspective 1000, backface hidden, scale 1→1.02 at
90° midpoint (frame sequence: 0° front · 90° edge-on, shadow widest · 180°
back with details); shadow blur grows 24→40 mid-flip, settles back; haptic at
start. Interruptible: tap mid-flip reverses from current angle. Reduced
motion: crossfade 150ms. Sensitive numbers masked on front (•••• 7781),
revealed only on back after auth.

## 12. Anti-patterns with proof test
Two accent CTAs · silent disabled button · placeholder-as-label · pure #000 bg ·
color-only state · spinner for a feed · confirm dialog for reversible delete
(use undo snackbar 5s) · infinite scroll with no position memory · modal on
first launch before value · permission ask with no priming screen · text <12px ·
tap target <44 · linear easing · layout shift on load. Each is a rubric 0.

## 13. Mobile end-to-end process (agent workflow)
1 Research: platform HIG/M3 + 3 competitor flows screenshot per screen.
2 Flow map: entry → happy path → every error/empty/offline branch, before pixels.
3 Wireframe grayscale: hierarchy must pass with color removed.
4 Tokens → components (this file) → screens assembled from components only.
5 Prototype motion with §motion schema values; test interruptibility.
6 Handoff: tokens file + component states matrix + redlines (spacing numbers).
7 QA: screenshot at 360×800 and 390×844, dark mode, 200% text, reduced motion,
   screen-reader order; score rubric, ship ≥9/10.

## 14. Paywall (hour 4; rules: SKILL.md hour-3 paywall anatomy)
Anatomy top→bottom, margin 16, groups gap 24, in-group gap 8:
close X 48×48 hit (icon 24) top corner → outcome headline 24–28 semibold,
≤2 lines → ≤4 benefit rows (icon 24 accent, text 16, gap 16, row h≥48) →
plan cards (pad 24, radius 16, gap 16; price 24 semibold tabular,
per-month equivalent 14 muted + billed total both shown, saving % =
arithmetic-true) → trial timeline 3 nodes (Today $0 → Day X−2 reminder →
Day X charged $Y; icon 24 + date 13 muted + line 16) → terms line 13–14
directly above CTA → CTA h52–56 (sanctioned exception to h48), radius 16,
price in label → footer Restore·Terms·Privacy 13 muted, each target ≥44.
States: selected plan = 2px accent border + filled radio 24 + badge
(not color-only), unselected 1px border ink 8% + empty radio; CTA loading
= spinner in-button + "Starting trial…", disabled only while loading;
purchase error = inline banner above CTA + retry, plan selection preserved;
restore success/failure = snackbar with next step. Motion: plan select
border/radio 150ms ease-out, press scale .96 120ms, sheet-presented
paywall = bottom-sheet spec (§6) 300ms cubic-bezier(.22,1,.36,1),
reduced-motion fade. Never: pre-select most-expensive silently, fake
countdown, confirm-shaming decline, terms only in fine print, close <44.
```tsx
// React Native
<Pressable accessibilityRole="radio" accessibilityState={{selected}}
  onPress={select} style={({pressed})=>[{padding:24,borderRadius:16,
  borderWidth:selected?2:1,borderColor:selected?accent:border,
  transform:[{scale:pressed?.96:1}]}]}>
  <Radio filled={selected}/>{/* 24, check/radio = not color-only */}
  <Text style={{fontSize:24,fontWeight:'600'}}>$39.99/year</Text>
  <Text style={{fontSize:14,color:muted}}>$3.33/mo · save 52%</Text>
</Pressable>
<Pressable style={{height:56,borderRadius:16,backgroundColor:accent}}>
  <Text>Start free trial — then $39.99/yr</Text></Pressable>
```
```swift
// SwiftUI
VStack(spacing:24){ benefits; planCards; trialTimeline
  Text("7 days free, then $39.99/year. Cancel anytime.")
    .font(.footnote).foregroundStyle(.secondary)
  Button("Start free trial — then $39.99/yr"){ purchase() }
    .frame(height:56).background(Color.accentColor)
    .clipShape(RoundedRectangle(cornerRadius:16)) }
.padding(.horizontal,16)
```

## 15. KYC stepper (hour 4; rules: SKILL.md hour-3 fintech onboarding)
Anatomy: progress header "Step 2 of 5 · ~2 min left" 13 muted + progress
bar h4 radius pill, fill accent, width animates 300ms ease-out on step
change → question headline 24 semibold (one decision/screen) → why-line
14 muted under headline ("We ask because regulation requires…") →
options as tappable cards h≥56, pad 16–24, radius 16, gap 16, selected =
2px accent + check (branching question first: personal/business) or
single field h56 radius 12 label 13 above → sticky footer: primary h48
"Continue" (verb + consequence), Back ghost ≥44, safe-area pad 16.
States: Continue disabled until valid, reason text 13 muted adjacent
(never silent-disabled); inline error under field on blur, input preserved;
document capture = frame overlay radius 16 + live edge feedback, retake
ghost; verification wait = contract card (what's happening / how long /
what next / "Notify me" ghost), skeleton not spinner if >300ms; rejected
= reason in plain words + exactly which step to redo, other steps keep
their check. Progress + back visible on every step; resume-after-exit
restores step + entered data. Motion: step slide x+24→0 opacity 0→1
250ms cubic-bezier(.22,1,.36,1), reverse on Back, reduced-motion crossfade
150ms; press .96. Anti-patterns: asking all fields on one screen, no
why-line, progress as unlabeled dots only, restarting flow after one
rejected document, biometric offer during signup (after first login only).
```tsx
// React Native
<View style={{paddingHorizontal:16,gap:24}}>
  <Text style={{fontSize:13,color:muted}}>Step {step} of 5 · ~2 min left</Text>
  <View style={{height:4,borderRadius:999,backgroundColor:border}}>
    <View style={{height:4,borderRadius:999,backgroundColor:accent,
      width:`${step/5*100}%`}}/></View>
  <Text style={{fontSize:24,fontWeight:'600'}}>{question}</Text>
  <Text style={{fontSize:14,color:muted}}>{whyLine}</Text>
  {options.map(o=><OptionCard key={o.id} {...o} minHeight={56}/>)}
</View>
```
```kotlin
// Kotlin Compose
Column(Modifier.padding(horizontal=16.dp), verticalArrangement=Arrangement.spacedBy(24.dp)){
  Text("Step $step of 5 · ~2 min left", fontSize=13.sp, color=muted)
  LinearProgressIndicator(progress={step/5f}, modifier=Modifier.height(4.dp)
    .clip(RoundedCornerShape(999.dp)))
  Text(question, fontSize=24.sp, fontWeight=FontWeight.SemiBold)
  Button(onClick=next, enabled=valid, modifier=Modifier.fillMaxWidth().height(48.dp),
    shape=RoundedCornerShape(12.dp)){ Text("Continue") } }
```

## 16. Card input (hour 4; rules: SKILL.md hour-3 card input + §4 fields)
Anatomy: label 13 above, field h56 radius 12 pad-x 16, number 16–18
tabular, grouped 4-4-4-4 (Amex 4-6-5) as typed, brand icon 32×20 right
inside field appears after first 2 digits; expiry MM/YY auto-slash +
CVC row gap 16, each h56; helper 13 muted ("We never store your card").
States: focus 2px accent + 4px halo 150ms; error on blur/submit = danger
border + icon + 13px text under the specific field (Luhn fail, expired
date, CVC length by brand), entered digits never cleared; valid = subtle
check only if it prevents a later error; paste strips spaces/dashes then
re-groups; deleting across a group boundary deletes the digit, not just
the space. Keyboard numeric; web: `autocomplete=cc-number/cc-exp/cc-csc`,
`inputmode=numeric`, `aria-invalid`+`aria-describedby` on error, focus
moves to first invalid field on failed submit. CTA h48 "Pay $42.00",
loading spinner in-button, press .96. Anti-patterns: validating while
typing a pristine field, clearing number on error, placeholder-as-label,
expiry as two fields or a date picker, error only as top banner/toast.
```tsx
// React Native
<TextInput value={grouped} onChangeText={v=>set(digitsOnly(v).slice(0,19))}
  keyboardType="number-pad" autoComplete="cc-number" maxLength={23}
  placeholder="1234 5678 9012 3456" accessibilityLabel="Card number"
  style={{height:56,borderRadius:12,paddingHorizontal:16,fontSize:16,
    borderWidth:error?2:1,borderColor:error?danger:border}}/>
{error && <Text style={{fontSize:13,color:danger}}>⚠ {error}</Text>}
```
```html
<!-- Tailwind / HTML -->
<label class="text-[13px] font-medium" for="cc">Card number</label>
<input id="cc" name="cc-number" autocomplete="cc-number" inputmode="numeric"
  aria-invalid="false" aria-describedby="cc-err" placeholder="1234 5678 9012 3456"
  class="h-14 w-full rounded-xl border px-4 text-base tabular-nums
         focus:outline-none focus:ring-2 focus:ring-blue-600">
<p id="cc-err" class="text-[13px] text-red-600" hidden></p>
```

## 17. Medication list (hour 4; rules: SKILL.md hour-3 health)
Anatomy: day header 18 semibold + date 13 muted, margin 16; time groups
("8:00 AM") label 13 muted, gap 24 between groups / 8 in-group; dose row
card pad 16–24 radius 16: pill icon/avatar 40 radius 12, name 16 semibold,
dose+instruction 14 muted ("1 tablet · with food"), time 14 tabular right;
confirm = one tap target ≥48 ("Taken" filled accent h48 radius 12, or
whole-row swipe), taken state = check + "Taken 8:04 AM" 13 muted +
row de-emphasized (not color-only), undo snackbar 5s. States: upcoming
(default), due-now (accent time + primary confirm), overdue (danger text
+ icon "Overdue by 40 min", still one-tap confirm — never shame copy),
skipped (muted + reason optional), empty day = icon ≤120 + headline 18 +
one CTA "Add medication"; loading = skeleton rows matching row height;
offline = cached list + banner, confirms queue and sync. Abnormal metric
adjacent to list shown as range band + value + unit, never color-only.
Motion: confirm check morph 200ms ease-out + row collapse to taken height
250ms, list stagger 40ms cap 8, press .96, reduced-motion instant state.
Type floor: dose text ≥14, primary reading ≥16; survives 200% text
(row wraps, confirm stays ≥48). Anti-patterns: confirm buried in detail
screen, tiny checkbox <44 as only target, red-only overdue, deleting a
dose with no undo, unitless numbers.
```tsx
// React Native
<View style={{marginHorizontal:16,padding:16,borderRadius:16,gap:8}}>
  <Text style={{fontSize:16,fontWeight:'600'}}>Metformin</Text>
  <Text style={{fontSize:14,color:muted}}>1 tablet · with food · 8:00 AM</Text>
  {taken
    ? <Text style={{fontSize:13,color:muted}}>✓ Taken {takenAt}</Text>
    : <Pressable onPress={confirm} style={({pressed})=>({height:48,
        borderRadius:12,backgroundColor:accent,
        transform:[{scale:pressed?.96:1}]})}>
        <Text style={{color:'#fff'}}>Mark taken</Text></Pressable>}
</View>
```
```dart
// Flutter
Container(margin:const EdgeInsets.symmetric(horizontal:16),
  padding:const EdgeInsets.all(16),
  decoration:BoxDecoration(borderRadius:BorderRadius.circular(16),
    border:Border.all(color:ink.withValues(alpha:.08))),
  child:Column(crossAxisAlignment:CrossAxisAlignment.start,children:[
    Text(name,style:title16), const SizedBox(height:8),
    Text('$dose · $instruction · $time',style:muted14),
    const SizedBox(height:16),
    SizedBox(height:48,width:double.infinity,
      child:FilledButton(onPressed:confirm,
        child:Text(taken?'✓ Taken $takenAt':'Mark taken')))]))
```
