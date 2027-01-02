# Production-ready + premium agent prompts (deep-read 2027-01-02)

Source: free prompts/lessons site, 24 pages read in full (2 premium, 1 three-jobs,
production-ready 1–9, 12 concepts in companion file). Paraphrased mechanisms,
judged for Flutter/Compose, zero-budget, India mid-range Android. Web items
translated, not copied.

## The reusable scaffold (most valuable mechanism)

Every prompt uses: role + preservation (same app/features/brand) → LOOK FIRST
audit in 5–6 lines (stack/host/db/auth/money) → classify each item DONE(file)/
MISSING/NOT NEEDED(why), name where it would hurt → plan ordered by harm
(security/data-loss > user-visible > scale) or most-used screen → STOP for
approval → implement ONE item, smallest change, existing stack, ask before
paid service/package/db change → test + manual verify → one commit per item
(revertible alone) → evidence table item/change/test/manual-actions → stop
before next group. Secrets never in code/logs/commits; never edit live DB
directly. "Done when" = user-observable acceptance test incl. failure cases
(reverse mid-gesture, double-tap, server rejection, keyboard/SR path).

## Premium feel (10) — values

Shared motion: springs for finger-touchable (target settle ~300ms small,
~500ms big, little bounce — encode stiffness/damping, duration is emergent);
interruptible/reversible, new tap starts from current position; press scale
0.97 on press-DOWN; animate transform/opacity only.
1. Skeleton exact size/position, crossfade ~200ms, stagger 50ms/card, none if
   data <200ms; zero layout shift. Caveat: variable Urdu/Arabic text breaks
   exact-size; delayed-show/min-display decision per screen.
2. Tab pill glide spring ~300ms, content enters same direction, old+new overlap.
3. Optimistic toggle (like/save) fill + bounce, revert+message on failure.
4. Shared element card→hero, return same scroll; Hero stable, scroll restore manual.
5. Velocity tilt max 12° — REJECT default (gimmick, scroll conflict).
6. Haptic detents: 1 light tick/value, throttled; silent-correct fallback.
7. Number roll: changed digits only, tabular figures, SR hears final once.
8. Stack recede: sheet opens, behind scales 0.92 + rounds + dims, drag-linked.
9. Hold-to-confirm 1s fill/drain — destructive only, accessible alternative,
   never payment auth substitute.
10. Button-to-progress: button→loader→checkmark only after server success,
    5 taps = 1 request, failure restores + error.
Rules: reduced motion→fades; 4.5:1; Android targets 48dp (not 44); omit
movement that explains nothing; 60fps = frame budget profile/release on
mid-range device, debug numbers meaningless.

## Liquid glass (10) — judged

Use platform material, don't imitate: iOS26 glassEffect; web backdrop blur+
saturation, 1px edge, refraction outer 15–20px zero centre (Chromium-only
SVG displacement — fallback is the designed baseline). Android/Flutter has
NO refraction: BackdropFilter blur only on floating chrome over imagery,
tonal M3 surfaces elsewhere; never lists/long text/glass-on-glass/white.
Max 3–4 pieces/screen, never animate blur, remove bend then blur if fps fails.
Items: liquid pill (lens 1.1x, stretch ≤30%, settle ~450ms), progressive blur
header (0→~20px; blur units don't transfer CSS/Flutter/Android), search morph,
momentum projection, rubber band (~½ ratio, ~400ms, catchable), specular tilt
(REJECT default, permission/battery), origin-aware menu (text after ~½ open),
toggle squash ~300ms, hold-confirm (above), island morph (iOS Live Activity /
Android ongoing notification, never fake island, only after server success).
Text on glass 4.5:1 over worst-case asset needs tint/scrim — often move text off.

## Three big jobs (usage surplus)
Review time is bottleneck. CLAUDE.md/AGENTS.md <150 lines, run every command
in it; self-check loop proven by deliberate break. ≤3 jobs, 1 worktree each,
max 5 review rounds, nothing new last 1h. Job1 Ship (spec→small commits, or
numeric target measure 3x/change-one/re-measure, or 3 prototypes compare).
Job2 Clean (triage, dead code proof, tests first money/login/permissions/
deletion, security audit authz-as-second-user + secrets in history→ROTATE).
Job3 Save future usage (repeated ≥3x workflow→tested skill, 10-task eval —
small, wide CI, routing heuristic only, architecture map+runbooks).
Anti-goal: no rewrite to burn quota.

## Production-ready 1–9 condensed (Flutter-translated)

P1 Foundations: Argon2id only if own passwords (prefer IdP); secrets server-
only, leaked=revoke/rotate; server role checks deny-default; parameterized
SQL; rate limit user+IP 429+Retry-After; daily backup + restore proof;
structured logs request-id no PII; timeouts; integration tests core+payment;
health+rollback; p95 alert 5min; cache repeated reads TTL+invalidate, never
price/permission/private; debounce 300ms cancel stale; paginate server max;
N+1 measure; skeleton/optimistic(never payment)/CLS<0.1→reserve space;
360/768/1280→320dp+large text+RTL; empty state = next action; transitions
<300ms reduced-motion. Defer scale until measured.
P2: RLS every table + 2-account test; webhook raw-body signature; 2FA+backup
codes (merchant/admin first); re-auth sensitive; escape output; patch singly;
crash tracking version no PII; staging separate keys; CI blocks merge;
feature flags kill switch; liveness vs readiness; slow query→index compare;
CDN hashed static; ads last reserved space; spend alerts 50/80/100% + hard
caps; webhooks>polling; stream large files; async reports.
P3: CSRF/CSP web-only; server schema validation always; refresh-token rotation
reuse=revoke family; upload content-validate; reset single-use ≤1h no
enumeration; HTTPS/HSTS; graceful shutdown; error boundaries per feature;
DLQ inspect/replay; uptime 1min alert 2 fails; versioned migrations tested
copy; load test staging only; concurrent independent calls; virtualize lists;
dedupe identical requests; tokens no one-offs; 4.5:1/3:1; keyboard/SR order;
scroll restore. Retries backoff+jitter+cap, idempotent only.
P4: WAF/DDoS/SSRF/field-encryption/signed links minutes/audit log — only with
threat model/traffic; audit needs append-only restricted storage; gradual
release 5% (Play staged); status page only with support volume; command
palette/bulk/version-history = product features not readiness; onboarding
skippable first-value; autosave drafts; deep link important screens;
localize dates/money, store UTC+currency.
P5: passkeys+recovery (support burden judged); secret scan history+artifacts
block pre-commit; least privilege inventory; SLO 99.9%/30d define request
success (≠43min uptime unless time-based); RTO/RPO then backup frequency
(daily = up to 1d loss, wrong for points/payments); API contract tests;
blue-green→Play staged+backward-compat API+kill switch+forward fix (installed
app can't rollback); chaos staging only; ETag/cancel stale/batch writes;
EXPLAIN ANALYZE worst 5 never prod unguarded; offline queue+conflict policy;
disabled button explains why.
P6: SAST/DAST(staging)/SBOM triage not proof; CORS exact allowlist browser-
only; webhook signature+stale+event-id dedupe; log redaction + history search;
graceful degradation; expand-contract migrations; synthetic core journey;
disaster drill staging; queue oldest-age; nightly payment reconciliation
report never auto-correct money; CWV LCP2.5/INP200/CLS0.1 web→startup/frame/
asset/API budgets Flutter; breadcrumbs >2 levels, dialog focus trap, saved
views, i18n plurals, notification prefs (security always), collaboration —
product-judged NOT NEEDED default; API versioning end dates; request
coalescing never across users; outbox may be needed in monolith for webhook
follow-up (site's skip too broad); saga/CDC/BFF skip default.
P7: PKCE S256 if own OAuth (SDK may already — prove, don't hand-roll);
field-level authz/mass-assignment server allowlist, test role=admin/price/
other-owner changes nothing; zip limits 100MB/1000 files actual bytes;
PITR ≥7d restore to NEW db timed; request deadline start 10s propagate,
payments check provider before retry; content-visibility/idle/container
queries web→lazy slivers/isolates/LayoutBuilder; 400% zoom→320dp large text;
worker autoscale oldest >1min cap cost (zero-budget: capped queue+alert);
optimistic locking version+1 preserve input show both; read-your-writes
primary until replica catches up.
P8: step-up auth sensitive actions if identity >10min old (policy, server-
enforced, notify old email); redirect exact allowlist + verified app links;
DB UNIQUE invariants, check duplicates first, 20 concurrent→1 success,
partial unique active-only; load shedding must-work vs deferrable 503+
Retry-After, never interrupt started payment; post-deploy smoke <2min test
account no real money; startup config validate name missing no value;
animation transform/opacity; IndexedDB→Drift/SQLite + secure storage tokens,
never prefs for large/token; chart 1-sentence summary+table+insufficient
state, test up/down/flat/empty; autofill hints/keyboard types never block paste.
P9: server price verification client sends ID+qty+coupon only, verify amount/
currency webhook, test price=1 refused; leaked-password range check 5-char
SHA1 prefix, ≥8 floor + passphrase, fail-open logged; prompt injection =
limit tools/permissions, server authorizes, data≠instructions, 10 attacks
regression not proof; static/cache public only recheck price/stock checkout;
batched notifications start 500/min tune, security/OTP bypass, dedupe restart;
DB transactions atomic, no provider/email inside, pending→webhook paid→
reconcile stuck; lockfile+toolchain pin, upgrade singly; domain/cert alerts
30/14/3d independent email; fonts subset swap→bundled Arabic/Urdu sizing;
instant back preserve list/scroll, logout clears private stack/cache;
typo search pg_trgm exact first disclose correction, 10 misspellings <300ms
specify device/data, transliteration matters; OG previews 1200x630 server
HTML share pages only.

## Missing from site (add ourselves)
Privacy/consent/retention/export/deletion; TalkBack/text-scale; RTL/calendar/
timezone; IAP entitlement/restore/refund/grace/server notifications; ads
consent/invalid-traffic/frequency; Play policy/Data Safety/target SDK/signing
custody; local DB migration/corrupt cache; exact-alarm/OEM battery; product
fraud; incident ownership/support. Client IDs (Firebase/Maps/AdMob) ship by
design — restrict package+cert+API+quota, assume extractable.
