# Five Claude website-design tools — Astryx, Hairline, Unslop, Hallmark, 21st MCP

Added 2027-01-01 from a user-shared list, verified the same day against each tool's official
docs/repository (opened, not caption-derived). Marker key: **[V]** verified on official
docs/repo · **[O]** observed in official repo structure/README · **[S]** this skill's synthesis
(decision rules, not vendor claims) · **[U]** unverified — do not quote, re-check before use.

## First correction: they are not five "plugins"

Calling all five "Claude website design plugins" hides the decision that matters — each is a
different species, owns a different layer, and fails differently:

| Tool | Species [V] | Layer it owns | Output |
|---|---|---|---|
| Astryx | Design system + CLI (+ agent plugin/skill) | Tokens, components, templates for a whole React app | Installed packages in your project |
| Hairline | Component library + 2 agent skills | One decorative interactive figure per slot | npm package, or one standalone HTML file |
| Unslop | Agent skill shipped as a Claude Code plugin | Audit + direction + fix passes on an existing screen | Edited screen in your stack |
| Hallmark | Agent design skill (+ optional plugin route, linter script) | Direction/material + build of a new page, or named redesign/audit | Self-contained HTML/CSS page |
| 21st MCP (formerly Magic MCP) | Hosted MCP server + CLI (+ plugin packaging) | Finding/installing real catalog components, UI check | Component code brought into your project |

**Rule [S]: one direction owner per page.** Astryx theme, Hallmark material, Unslop direction,
and a 21st component's baked-in look are four competing answers to "what does this page look
like". Pick exactly one as owner; the others may only serve it (audit it, supply a section that
gets re-tokened, decorate one slot). Stacking Hallmark + Unslop + Astryx blindly produces three
token systems fighting — the exact AI-slop symptom these tools exist to remove.

**Cost frame [S]:** the tools below are free/open or freemium, but the agent running them is
not: Claude Code needs its own Claude plan or Console account, billed separately from every
tool here. Never quote a Claude plan price from this file — none was verified here [U].

---

## 1. Astryx — Meta's open-source React design system (beta)

**What it is [V]:** Meta's internal design system open-sourced: 150+ accessible React
components, brand-level theming, dark mode, page templates, and a CLI, designed so people and
AI agents build from the same reference. Currently **in Beta**, built on React 19+ and StyleX.
Seven ready-made themes: neutral, butter, chocolate, matcha, stone, gothic, y2k. MIT licence.
Charts (`@astryxdesign/charts`, `@astryxdesign/vega`) are `@canary`-only — no stable release;
`@astryxdesign/lab` is internal and not published to npm. Do not build production charts on
canary packages.

**Requirements [V]:** `react` and `react-dom` **>= 19.0.0** (peer dependencies — React 18 will
not install cleanly, no workaround); `@stylexjs/stylex` peer; CLI supports **Node.js 22.13.0+**
in consumer projects. Caption's "beta, needs React 19" is correct.

**Verified setup [V]** (official getting-started; CLI as dev dependency is the repo README form):

```bash
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
npx @astryxdesign/cli init        # once, before writing UI; non-interactive
npm install -g @astryxdesign/cli  # optional but recommended: global + project both
```

`init` writes the agent guide into `AGENTS.md` (plus `CLAUDE.md` block when present) so agents
query the CLI instead of guessing component APIs. Then: import reset + base CSS, run
`npx @astryxdesign/cli theme add neutral` (or `theme list` first and pick), wrap the app in
`<Theme>`, import each component from its own entry (`@astryxdesign/core/Button` — the path
`component <Name>` prints). Discovery: `component` (list), `component Button`, `docs`,
`template --list`, `docs tokens`. Upgrade all `@astryxdesign/*` packages to the same release in
one command, then `upgrade --from <old Core version> --apply`; each theme names the exact Core
release it matches, so a stale theme silently mismatches new Core.

**Claude Code plugin route [O]:** the repo ships `plugins/astryx` (one skill pointing the agent
at the `astryx` command). Documented commands:
`claude plugin marketplace add meta/astryx` then `claude plugin install astryx@astryx`.
The plugin carries no component docs and installs no components — the CLI + npm packages above
are still required. Re-verify in `plugins/astryx` before first use; plugin packaging moves fast.

**When to use [S]:** a new React 19 web app/dashboard that needs a whole component system with
agent-readable docs, and the team accepts beta risk. **When not:** React 18 or older (upgrade
React first or pick another system), a marketing page needing a distinctive material (Hallmark
owns that job better), any Flutter/Compose project (web-only, see translation table), or when
API stability is contractual.

**Risks [S]:** beta = 0.x APIs/props may break between releases → pin `@astryxdesign/core`,
theme, and CLI to the **exact same version**, upgrade deliberately with the codemod command,
never `@latest` in CI. Cascade layers: Astryx styles are layered (`reset`, `astryx-base`);
unlayered project CSS and later layers override them regardless of specificity — declare layer
order explicitly when mixing with Tailwind/legacy CSS, or overrides "mysteriously" win/lose.
Current version number was **not** verified on official pages this pass [U] — read it from npm
at install time, never from memory.

Sources: https://astryx.atmeta.com/docs/getting-started · https://github.com/meta/astryx

## 2. Hairline — isometric pointer-reactive line figures

**What it is [V]:** 33 isometric line figures (terrain pillars, exploded window, riffle cards,
vault, keyboard, branches…) that answer the pointer, for React and anything with a DOM.
Zero dependencies, ESM only, MIT. Figure fills parent width at 5:4 aspect; server render is an
empty 5:4 box so nothing shifts. All figures share one `requestAnimationFrame` loop; off-screen
or at-rest figures do no work.

**Verified setup [V]:**

```bash
npm i @lucasmarkes/hairline
# or, with a shadcn wrapper that reads your theme tokens:
npx shadcn@latest add https://hairline.lucasmarkes.com/r/hairline.json
# agent skills (both, one command):
npx skills add lucasmarkes/hairline
```

React 18+ is an **optional peer**, needed only for `@lucasmarkes/hairline/react`; the vanilla
entry (`terrain(el, {play:true})` → `update`/`destroy`) needs only a DOM. Skills:
`/hairline-create <idea>` proposes 2–3 concepts, draws the picked one to Hairline's ten rules,
checks it in a browser, hands over one dependency-free `hairline-<name>.html`;
`/hairline-adopt <file.svg>` rebuilds an existing icon/logo SVG as a figure. Runs on any
skills-reading agent (Claude Code, Cursor, Codex…).

**Options contract [V]:** every figure takes `intensity` 0–1 (default 0.5, clamped),
`theme` auto/light/dark, `label` (accessible name), `onRead` caption callback, `play`
(self-tour loop until pointer/focus arrives, resumes after). Theming via six CSS custom
properties (`--hairline-plate/hi/edge/mid/lo/stroke`); `--hairline-plate` must match the page
background because plates are filled to occlude what's behind — wrong plate = visible rectangle.

**When to use [S]:** one hero/empty-state/section detail that must feel crafted and alive
without a 3D library or stock illustration. **When not:** as information carrier (the figure is
an image with a description; only Riffle is a focusable, arrow-key group), repeated per card
(one signature detail, not wallpaper), or anywhere hover is the only way to understand it.

**Touch / no-hover rule [S, mandatory]:** pointer response is decoration, never meaning.
On touch devices there is no hover — ship `play: true` (self-tour) or a composed static rest
state, verify the resting frame alone communicates, and never gate content, labels, or CTAs
behind pointer position. Reduced motion [V]: upstream holds self-playing figures still but
figures still answer the pointer; this skill's stricter rule — under `prefers-reduced-motion`,
also damp `intensity` toward 0 and keep the static rest frame as the designed state.

Sources: https://github.com/lucasmarkes/hairline · https://hairline.lucasmarkes.com/skills

## 3. Unslop — audit → direction → nine fix passes on an existing screen

**What it is [V]:** an agent skill (Claude Code, Codex, Google Antigravity) that turns
vibecoded, AI-looking UI into a designed interface: it finds the slop first (purple gradients,
glows, emoji labels, shouty copy, uneven spacing), sets a direction from your product, and
fixes the screen pass by pass like a designer's redline review. Works in Next.js, React, Vue,
Svelte, Tailwind, or plain HTML/CSS; dashboards, apps, landing pages, even a live site from a
link alone. CC BY 4.0 — commercial use allowed **with credit** to the author and a link back;
keep the attribution wherever you redistribute the skill itself.

**Verified setup [V]:**

```bash
claude plugin install unslop --marketplace heydamir/unslop
# older Claude Code without --marketplace:
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```

Add `--scope local` for one project, `--scope project` + committed `.claude/settings.json` for a
team. Then new session or `/reload-plugins`. Trap [V]: an old manual copy in `~/.claude/skills/`
keeps running instead of the plugin — delete it first. Optional: Playwright + Chromium
(`npm install -D playwright && npx playwright install chromium`) to snapshot live sites / make
the story video; ffmpeg on PATH for video. Visual generation (fal/Replicate/OpenAI/Higgsfield)
is optional, and it shows the prompt and asks before every paid generation [V] — keep that gate.

**Workflow [V]:** `/unslop this dashboard` → **Audit** (every slop sign with where it lives) →
**Direction** (character, world, the one or two moments that carry colour, a signature detail —
taken from the product) → user steers/approves before edits → **nine passes in fixed order**:
spacing → colour → icons → copy → type → layout → details → visuals → motion. If the screen is
already good it says so and suggests small refinements instead of redesigning [V].

**When to use [S]:** an existing AI-built screen/page that looks generic but whose structure,
content, and wiring are basically right. **When not:** a blank page (nothing to audit — Hallmark
builds new), a screen whose information architecture is wrong (passes polish the wrong layout;
redesign first), or as a second direction owner on a Hallmark/Astryx page (audit-only there).

**Risks [S]:** direction approval is the control point — never let it skip to passes; preserve
list (features, real data, brand assets, section order) goes in the prompt, or "visuals/copy"
passes will invent replacements. Invented-fact floor applies: real product shown, no glossy
blob, no fabricated metrics/testimonials.

Source: https://github.com/heydamir/unslop

## 4. Hallmark — anti-AI-slop design skill for building new pages

**What it is [V]:** a design skill for Claude Code, Codex, Cursor, OpenCode that "refuses to
look AI-generated": it deals **three themes from a catalog of fifty materials** (paper, type,
colour, surfaces, own components/texture — a material, not a plan; two prompts in one theme
make two different pages), builds around the visitor's job, and lints the result in a real
browser. Gates in tiers [V]: **Floor** never ships (contrast, focus, reduced motion, invented
facts, broken phone layout); **Reflex** defaults may be overruled with a reason on record;
**Finish** is craft detail that never blocks. MIT licence. Photo library is Wikimedia-hosted,
each photo keeps its own licence (CC0/PD/CC BY/CC BY-SA) and is credited on the page [V] —
keep those credits when shipping.

**Verified setup [V]:**

```bash
npx skills add nutlope/hallmark -g                        # every project
npx skills add nutlope/hallmark -g --agent claude-code    # one harness only
npm i -g puppeteer-core                                   # + Chrome, for sloplint --render
# plugin alternative (invoked as /hallmark:hallmark):
#   /plugin marketplace add nutlope/hallmark
#   /plugin install hallmark@hallmark
```

Needs **Node 18+**; without puppeteer-core/Chrome the static checks still run [V].

**Workflow [V]:** pre-flight reads the project (fonts, palette, framework, locked `design.md`)
and asks once for material — photos, screenshots, real numbers; **nothing is invented** →
`theme.mjs deal` offers 3 fitting themes, anatomy dealt from the job → **hero built alone,
rendered, reviewed cold** before the rest of the page exists → `sloplint.mjs --render` checks
at **eight widths**, fresh-context reviewer has the last word. Output: self-contained HTML/CSS
stamped with its decisions. Existing design only when named: `/hallmark redesign <path>` (keeps
content + wiring, new system/layout; `sloplint --before` records every link/field/handler/
heading, `--kept` fails the redesign if one went missing) and `/hallmark audit <path>`
(report only). Say **custom** to drop themes and design from the prompt under the same floor.

**When to use [S]:** a new landing/marketing page that must not look AI-made, or a named full
redesign where content/wiring must survive. **When not:** an app/dashboard inside an existing
design system (Astryx/your tokens own it), a quick polish of a basically-right screen (Unslop),
or when real material (photos/numbers/screenshots) cannot be supplied — the floor forbids
inventing it, so the build will correctly stall at pre-flight.

**Risks [S]:** theme is a starting material, not brand identity — re-token to brand before
ship or every Hallmark page converges to the same fifty looks; sloplint clean ≠ good (Floor is
a floor; the cold hero review and fresh reviewer are the quality gates, don't skip them);
self-contained HTML output still needs wiring into the real framework/CMS by hand.

Source: https://github.com/Nutlope/hallmark

## 5. 21st MCP — formerly "Magic MCP" (caption correction)

**Rename [V]:** Magic MCP is now the **21st MCP**. The `@21st-dev/magic` package remains only as
a thin compatibility proxy to the unified server; **all old Magic API keys were reset** and no
longer work anywhere. The caption's "needs a free account and API key" is outdated for the
recommended route: setup is browser sign-in (OAuth), **no key to paste**. An account is still
needed (free Starter exists [V]); API key is only the fallback for clients without OAuth.

**What it is [V]:** a hosted HTTP MCP server (`https://21st.dev/api/mcp`) + 21st CLI that lets
the agent find real interfaces with their code (catalog described as 12,000+ React components),
show options, install components with dependencies, check UI it wrote, plus Taste/canvas/
publish skills in the plugin packaging. Legacy tool names still translate
(`21st_magic_component_inspiration` → `find`, `logo_search` → `find` type logo); `/ui` trigger
phrases are gone — use natural language [V].

**Verified setup [V]:**

```bash
npx -y @21st-dev/cli@latest setup     # recommended: connects Cursor/Claude Code/Codex/VS Code, browser sign-in, no API key
# manual MCP entry (OAuth on first use):
#   { "mcpServers": { "21st": { "url": "https://21st.dev/api/mcp" } } }
# Claude Code plugin route per official repo:
#   /plugin install 21st --marketplace 21st-dev/magic-mcp
```

Conflict note [S]: secondary sources also show a `21st-dev/claude-code-plugin` marketplace
route; the official repo's current documented route is `21st-dev/magic-mcp` above — prefer it,
treat the other as superseded until seen on 21st.dev/mcp. **No-OAuth fallback [V]:** add
`"headers": { "x-api-key": "..." }`, fresh key from 21st.dev/mcp (settings/api-keys).
**Key security [S, mandatory]:** key lives in env (`API_KEY_21ST` / `TWENTY_FIRST_API_KEY`) or
secure storage only — never in chat, screenshots, committed config, or this skill. A leaked key
spends the account's quota; rotate at the source if exposed.

**Free limits / paid [V partial]:** official MCP page: search free, **2 installs a day**,
search/publishing/managing free, 21st AI generation needs credits. Paid plan names/prices were
**not** verified this pass [U] — check 21st.dev pricing before quoting any number; the
caption's "free copies limited, paid plans separate" is directionally right, numbers unverified.

**When to use [S]:** one section/component (pricing table, hero variant, logo) where real
human-built code beats generating from scratch, inside a React/Tailwind project. **When not:**
as the page's direction owner (catalog components each carry their own look — re-token every
install to the owning system or the page becomes a collage), for Flutter/Compose code, or when
component licence/attribution is unchecked.

**Licence risk [S]:** catalog code is author-published; the MCP repo's ISC licence covers the
server package, **not** every component you install. Before commercial ship, check the
component's own licence/terms and attribution on its 21st page; terms text was not verified
this pass [U] — no general licence is assumed.

Sources: https://21st.dev/mcp · https://github.com/21st-dev/magic-mcp

---

## Decision matrix [S]

| Situation | Owner / first tool | Serve with | Never |
|---|---|---|---|
| New React 19 app/dashboard, whole system needed | Astryx (pin exact versions) | Unslop audit-only; Hairline one slot | Hallmark material over Astryx tokens |
| New landing/marketing page, must not look AI-made | Hallmark (deal 3, hero first, sloplint) | Hairline detail; 21st section re-tokened | Unslop second direction after |
| Existing AI-looking page/screen, structure right | Unslop (audit → approve direction → 9 passes) | Hairline if a signature detail is missing | Hallmark redesign (overkill, loses wiring risk) |
| Existing page, structure/system wrong, content must survive | Hallmark `redesign` (`--before`/`--kept`) | Unslop audit before, to name the tells | Editing without the before-snapshot |
| One section/component needed fast in React/Tailwind | Owning system stays owner; 21st supplies candidate | Re-token + licence check before merge | Pasting catalog look as-is |
| One crafted interactive detail (hero/empty state) | Page owner unchanged; Hairline fills the slot | `play` tour for touch; label for a11y | Hover-gated meaning |
| Flutter / Jetpack Compose screen | This skill's Compose/Flutter system | Principles below only | Installing any of the five into the project |

## Recommended sequence [S]

1. **Name the job and the owner first** (matrix above) — before installing anything.
2. **Audit before redesign:** existing page → Unslop audit or Hallmark `audit` report first;
   the audit list is the redesign brief. No audit, no rebuild.
3. **Direction once, approved once:** Hallmark material deal, Unslop direction, or Astryx theme
   pick — exactly one, recorded (design.md / CSS stamp / theme slug) before building.
4. **Hero/first screen cold review** before building the rest (Hallmark's rule, generalised).
5. **Sections serve the owner:** 21st finds candidates; every install is re-tokened
   (colour/type/spacing/radius) and licence-checked before merge.
6. **Detail last:** Hairline (or equivalent) fills one slot after layout/type are settled;
   touch rest state + reduced-motion state designed, not defaulted.
7. **Floor gates before ship:** contrast ≥4.5:1, focus visible, reduced motion, no invented
   facts/photos/metrics, phone layout at real widths (sloplint `--render` eight widths or
   equivalent), fresh-context review.

**Conflict rules [S]:** (a) two direction owners = stop and demote one to audit/serve;
(b) Astryx project → Hallmark/Unslop may audit, never re-theme; (c) Hallmark page → Unslop
passes only against the recorded material, spacing/copy fixes yes, new direction no;
(d) 21st component that cannot be re-tokened to the owner is rejected, however good it looks;
(e) any tool asking to generate paid visuals or spend credits/installs asks first, with cost.

## Translation to Jetpack Compose / Flutter [S]

None of the five installs into a Compose/Flutter project — Astryx/Hairline/21st are React/DOM,
Unslop/Hallmark emit web stacks. What transfers is the method, already native to this skill:

| Principle (source) | Compose / Flutter form |
|---|---|
| Anti-slop floor gates (Hallmark Floor/Reflex/Finish) | Ship gate: contrast, focus/semantics, reduced motion, no invented data, 360dp layout — Floor blocks, Reflex needs reason on record |
| Audit → direction → ordered passes (Unslop) | Screen audit list with locations → one direction sentence → spacing, colour, icons, copy, type, layout, details, visuals, motion, in that order |
| Hero-first cold review (Hallmark) | First viewport / above-the-fold built and screenshot-reviewed before the rest of the screen |
| Component-library discipline (Astryx CLI/docs) | Query the design system (Material 3 / project components) before inventing; one token owner; exact version pinning (BOM/SDK) |
| Line-figure detail (Hairline) | One crafted Canvas/CustomPainter signature detail per flow; static rest state = designed state; no hover-dependent meaning on touch |
| Real-code inspiration (21st) | Study real app screens/components for anatomy, rebuild natively in Compose/Flutter; never paste web code or unchecked-licence assets |
| Invented-fact floor (Hallmark/Unslop) | Real screenshots, real numbers, credited photos only; placeholder content labelled as placeholder |

**Do-not-install list [S]:** `@astryxdesign/*`, `@lucasmarkes/hairline`, 21st MCP component
code, Hallmark/Unslop web output — none belongs in `pubspec.yaml`/`build.gradle` projects.
If a web companion page exists (landing for the app), the matrix above applies to that page only.
