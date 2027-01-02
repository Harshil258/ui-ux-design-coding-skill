# App engineering concepts 12 (deep-read 2027-01-02, paraphrased+corrected)

Applies: MyMuslimLife (Flutter prayer/habit, ads+cheap Premium, zero budget),
ARFIX (loyalty points = money-like), Selleranalyticshub (Razorpay incoming).

## 1 Button spam: throttle ≠ exactly-once
Leading throttle 2s, 50 taps→1; token bucket 5 refill 1/s 429+Retry-After,
shared counter across servers, user-ID primary IP looser (NAT). Correction:
consequential action disable until outcome known (not 2s), progress, re-enable
only definitive failure; server rate limit; idempotency key + DB unique.
Client-only bypassed via API. Test 50 UI taps + 50 API same key → 1.
Apps: rewarded-ad/Premium/restore, habit set-state per prayer/date not
increment; ARFIX earn/redeem/coupon ledger uniqueness; Razorpay reuse order.

## 2 Double payment: timeout ambiguity
Can't tell not-received vs charged-response-lost. One intent→one server order
→one UUID key reused retries, new purchase new key; unique insert before work,
save result, duplicate returns saved; same key different amount reject;
retention > max retry (Stripe ≥24h cited). Webhooks at-least-once: signature,
dedupe event/payment ID, out-of-order tolerate, entitlement once. Amount
server DB only. Timeout UI "checking, do not pay again" poll authoritative.
Nightly reconciliation report, no blind auto-refund. Correction: sample
in-progress state can stick/concurrent-duplicate — need polling/expiry/
reconcile/transactional transitions. Don't assume Razorpay generic idempotency
header; anchor order/payment IDs + status fetch. Grant Premium once per Play
token / AdMob SSV transaction; ARFIX append-only ledger unique refs.

## 3 Tap→answer
DNS/TLS/API/auth/rate/cache/db/status 2xx/3xx/401/403/404/429/5xx. Client
untrusted; secrets server-only; repeatable reversible deploy; correct codes
client can act on. Correction: Firebase/Supabase direct can be safe with
rules/RLS — rule is every path enforces authz. HTTPS ≠ trustworthy amounts.
Prayer/static on-device; entitlement/points server-verified.

## 4 Viral scaling: bottleneck + cache
1k rps, server 100/s, db 300 q/s → >3 servers useless uncached. Repeated
reads cache 9/10. TTL (60s example) + invalidate both; stampede single-flight/
stale-briefly; cache death degrade protect db; LRU. TTL = how long wrong
before harm: likes minutes, score seconds, balance never for decisions.
Fix order measure→query/index/fields→cache scoped→CDN static→servers.
Load test staging, p95/errors/db compare, shed extras keep core.
Correction: cache fixes reads not writes/hot row/webhook bursts; replica lag
unsuitable payment/points read-your-write. Cache Quran/prayer timetable
location+date+method, reward catalogue; never entitlement/balance authority.

## 5 Seat race: check-then-write gap
Both read 1 left (5ms gap, 1k/s ≈5 in gap) both succeed. Atomic conditional
decrement check affected rows; unique constraint final guard; row lock multi-
step, consistent lock order short txn retry deadlock; optimistic version rare
clash. Test 100 concurrent last item exactly 1, never negative. No external
payment call holding lock; hold before payment, refund/release failure.
Correction: isolation matters, serializable can prevent at retry cost; atomic
counter ≠ every invariant. ARFIX conditional debit balance≥amount + ledger
same txn; trial/reward/referral unique user+benefit; webhook pending→paid conditional.

## 6 Debounce search
Wait quiet 300ms latest only, cancel timer each keystroke; biryani 7 letters
100ms typing→1 request, 400ms gaps fire between; min 2 chars, ~10 results,
Enter bypass. Debounce last vs throttle first (scroll throttle). Doesn't fix
out-of-order: cancel + generation token ignore stale (Flutter timer cancel
insufficient). Trim/dedupe/IME, typing/loading/empty/error states; server
rate limit/index/cache popular. Local Quran search faster; remote mosque/
location debounce; ARFIX customer search stale result must never credit wrong
person. 300ms starting point not law.

## 7 Live tracking polling vs push
1s poll 30min=1800 req; 100k orders=100k rps unchanged. Small app 10–15s
poll fine. WS bidirectional, SSE server→client, long poll. Snapshot then
deltas, suppress unchanged, heartbeat ~30s, reconnect backoff+jitter,
fallback slow poll 15s + last-updated, pub/sub multi-server, authorize each
subscription. Correction: push not guaranteed mobile/OS/NAT; FCM/APNs =
doorbell fetch payload, not data channel; interpolate don't extrapolate.
Prayer local no socket; community poll 30–60s visible only; ARFIX refresh
resume/after txn, socket only proven live queue.

## 8 Auth vs authz IDOR
Login ≠ permission. Query id+owner/tenant, deny default, central policy/RLS,
field allowlists, identity from token never body userId/merchantId/role/price/
points. UUID not authz. Test A/B/admin read/update/delete/export. 404 when
existence leaks, 403 clearer known resource. Correction owner-only insufficient
shared/staff/support/state/time; RLS nullified by service key leak.
ARFIX merchant isolation staff<owner; MyMuslimLife logs/journal/premium scoped.

## 9 Nearest geo: filter-then-refine
Cells shortlist then real distance/ETA/availability. 50k cabs 1k searches/s
=50M calc/s brute. H3 res7 5.2km², res8 0.74, res9 0.11; home+6=7 cells,
rings 7/19/37; 300m/10min barrier vs 900m/3min road; hotspot 2000/cell;
stale expire ~1min. Correction 7 cells don't guarantee nearest — expand until
best < unexplored possible or accept approximate; H3 pentagons/distortion;
small scale PostGIS/Redis GEO/bbox+haversine simpler. Mosque/partner stores:
bbox+distance+open/offers, coarse location, don't retain precise; atomic claim assignment.

## 10 Offline queue ACK idempotency
Local store UUID → server durable save→ACK→queue offline→receiver save→ACK→
server delete. Lost ACK retry, ID dedupe. Ticks: clock device, 1 server,
2 receiver saved, blue read receipt (absence≠unread). Sequence 7,8,9 gap.
TTL/dead-letter/poison/monitor; push=doorbell. Correction exactly-once
delivery impossible, exactly-once effect via inbox/outbox+unique; per-user
queue logical table ok; multi-device/E2E complicate. MyMuslimLife local-first
prayer/dhikr/habit UUID append-only events, saved/syncing/synced calm UI;
ARFIX offline earn pending queue, offline redeem risky reservation/server check.

## 11 Plan B fallback
Core vs optional; timeout dependency, bounded retry backoff+jitter, cached/
simpler/hidden degrade, circuit breaker. 50 rps reviews wait 10s needs ~500
workers vs normal 0.1s; timeout from p99 (99/100 <300ms → above) + total
deadline, 5x rule not universal. Retry transient+idempotent only; stale label
"updated 2min ago" not automatically safe; fallback independent + tested +
alert on use. Payment timeout query original order before second gateway.
Worship core offline, ads/community fail quietly never block; premium grace
short verified only; ARFIX offers cache, redemption pending/checking no auto second.

## 12 Seat hold expiry
Temporary reservation server expiry 10min example, 12 seats 5 pay 2–9min 7
abandon; atomic claim not-paid AND expiry≤now, Redis SET NX EX 600 example;
lazy expiry on claim, cleanup housekeeping; release failure/cancel; one bounded
payment-started extension; per account/device/instrument limits anti-bot 500
holds; late payment honour if free else auto-refund; honest "all held may return".
Correction Redis+DB dual-write inconsistency, DB unique final; fencing/version
old holder can't overwrite new; TTL from high percentile completion not average.
Limited class/counsellor/OTP/trial server-time lazy expiry; ARFIX limited
reward/points reservation release expiry, never charged-no-reward-no-explanation.

## Priority
Selleranalyticshub: one order/intent, status fetch, signed deduped webhook,
pending→paid conditional, reconciliation. ARFIX: tenant authz, ledger,
atomic debit, pending states, reservations. MyMuslimLife: offline outbox,
server entitlement, authz tests, graceful offline. All: client disable/
debounce = UX only; server limits/constraints/atomic/idempotency = correctness.
