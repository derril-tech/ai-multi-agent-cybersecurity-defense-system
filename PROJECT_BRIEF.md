# THE PROJECT BRIEF #

# Project Name #
Multi‑Agent Cybersecurity Defense System


# Product Description / Presentation #


# SentinelMesh AI — Multi‑Agent Cybersecurity Defense System

**Tagline:** *Detect, explain, and respond — across cloud, endpoints, and chains.*

> **Important:** SentinelMesh proposes actions and automations but **never executes destructive responses without human approval**. All responses are logged with rationale, evidence, and rollbacks.

---

## 1) Product Description / Presentation

### Executive Summary

SentinelMesh AI is a **multi‑agent, RAG‑grounded cyber defense platform** that triages alerts, hunts threats, analyzes smart contracts and on‑chain activity, and orchestrates **safe, auditable incident response**. Built with **Next.js 14**, **FastAPI**, **PostgreSQL + pgvector**, and **Redis**, orchestrated via **LangGraph** (with **CrewAI** roles and **LangChain** tools), SentinelMesh fuses **SIEM/SOAR telemetry**, **EDR/NDR**, **cloud**, and **on‑chain signals** to cut **MTTD/MTTR** while providing **explainable detections** mapped to **MITRE ATT\&CK** and **SWC (Smart Contract Weakness) registry**.

**Outcomes**

* MTTD ↓ **40–70%** via agentic triage & correlation.
* MTTR ↓ **30–60%** with auto‑playbooks + approval gates.
* Loss prevention ↑ through real‑time **on‑chain anomaly detection** and pre‑trade simulation.

---

### Core Capabilities

* **Telemetry Fusion**: Ingest SIEM (Sigma), EDR (OSQuery), NDR (Zeek/Suricata), cloud logs (AWS/GCP/Azure), identity (Okta/AAD), and **on‑chain mempool/tx** streams.
* **On‑Chain Defense**: Monitor wallets, contracts, bridges, DEX pairs; detect flash‑loan patterns, rug‑pull signatures, price manipulation, anomalous approvals; **simulate transactions** before execution.
* **Smart Contract Analysis**: Static + symbolic analysis (Slither/Mythril/Echidna), SWC mapping, invariant testing; deploy‑time checks and upgrade safety gates.
* **Agentic Triage & Hunt**: Auto‑enrich IOCs (WHOIS, Passive DNS, VT), correlate with ATT\&CK techniques, graph neighboring events, and prioritize by risk & blast radius.
* **Deception & Forensics**: Spin up honeypots/canary tokens; capture artifacts; timeline & evidence kits for post‑incident reviews.
* **Response Orchestration**: Guard‑railed playbooks for isolate host, rotate keys, revoke approvals, pause contract functions (where supported), block domains/IPs, or **submit on‑chain counter‑tx** (e.g., transfer pause via pausable pattern) — **approval required**.
* **Governance & Explainability**: All findings include evidence, detection logic, confidence, and citations to rules/runbooks.

---

### Multi‑Agent Team (CrewAI roles)

* **Threat Triage Analyst** — ranks alerts, asks clarifying questions, composes evidence packs.
* **Threat Hunter** — pivots across logs/graphs; proposes Sigma/YARA rules; validates with backtests.
* **On‑Chain Watcher** — monitors mempool and on‑chain metrics; simulates tx; flags anomalies.
* **Smart Contract Auditor** — runs static/symbolic tools; maps to SWC; suggests patches and upgrade patterns.
* **Incident Commander** — coordinates playbooks, approvals, comms; builds timeline and post‑mortem.
* **GRC & Compliance Agent** — aligns to ISO 27001, SOC 2, GDPR/PCI, and chain‑specific disclosure norms.
* **Deception Engineer** — manages honeypots/canaries; correlates trips to real assets.
* **Intel Curator** — ingests STIX/TAXII/MISP feeds; maintains TTP knowledge base.

---

### User Journeys

1. **Detect** → Correlated alert surfaced with ATT\&CK/SWC mapping and confidence band.
2. **Enrich** → Agents collect artifacts, on‑chain traces, entity clustering, and exploit paths.
3. **Decide** → Risk‑aware recommendation + **approval gate**; simulate impact; rollback plan generated.
4. **Respond** → Execute approved steps (EDR quarantine, IAM revoke, revoke ERC‑20 approvals, pause proxy) with live status.
5. **Review** → Post‑mortem kit (timeline, evidence, cost/loss averted, lessons); rules updated and tests generated.

---

### Integrations (Core)

* **Security Stack**: Splunk/Elastic/Sigma, CrowdStrike/SentinelOne, Zeek/Suricata, OSQuery.
* **Cloud**: AWS GuardDuty/CloudTrail, Azure Defender, GCP SCC.
* **Identity**: Okta/Azure AD, SCIM/LDAP, SSO (SAML/OIDC).
* **On‑Chain**: Alchemy/Infura/QuickNode, Forta/Chainalysis/TRM, Etherscan/Blockscout; EVM + major L2s, with adapters for Solana/Cosmos where available.
* **DevSecOps**: GitHub/GitLab, Snyk/Dependabot, container registries.
* **Collab & ITSM**: Slack/Teams, ServiceNow/Jira, PagerDuty/Opsgenie.
* **Storage**: S3/GCS/Azure, IPFS (optional) for evidence.

---

### Frontend (Next.js 14 + React 18 + TS + Tailwind)

* **Defense Console**: live alert stream with facets (source, ATT\&CK, chain, severity), heatmaps.
* **Case View**: evidence timeline, graph of entities (hosts, addresses, contracts), and action panel.
* **On‑Chain Monitor**: mempool/tx feed, anomaly charts, simulation panel, risk badges.
* **Contract Lab**: upload bytecode/source; audit results (SWC), diffs, suggested fixes, upgrade safety.
* **Playbooks**: library with guardrails, approvals, SLAs; what‑if simulators.
* **Intel Hub**: feeds, IOCs, TTPs; RAG search with citations to rules and past incidents.
* **UX**: WebSockets streaming; command‑K; dark/light; WCAG 2.1 AA; keyboard‑first.

---

### Backend (FastAPI + Python 3.11 + Async SQLAlchemy 2.0)

* **Auth & RBAC**: JWT + SSO (SAML/OIDC); roles (analyst, IR lead, admin, auditor); row‑level security.
* **Services**: ingestion (log, cloud, chain), correlation, rule engine, RAG search, simulation, audit/forensics, playbooks, approvals, notifications, evidence vault.
* **Pipelines**: Redis‑backed workers for parse → normalize → correlate → enrich → simulate → recommend → respond; retries and idempotency keys.
* **Data**: PostgreSQL + **pgvector**; optional **TimescaleDB** for time‑series; evidence in object storage; signed hashes for integrity.
* **Observability**: OpenTelemetry traces; Prometheus metrics; structured logs; cost ledger.

---

### AI Orchestration & Retrieval

* **Framework Choice**: **LangGraph** for deterministic state machines and safe tool‑use with timeouts/retries; **LangChain** for tools/retrievers; **CrewAI** for specialized roles.
* **RAG Corpora**: detection rules (Sigma/YARA), playbooks, ATT\&CK techniques, SWC registry, prior incident write‑ups, vendor docs, cloud service baselines.
* **Guardrails**: cite‑or‑refuse; red‑team prompts hardened; policy filters; numeric sanity (supply caps, decimals), and **approval‑before‑action**.

---

### Data Model (selected)

* **organizations**, **users**(roles, keys)
* **assets**(hosts, clusters, wallets, contracts, repos)
* **chains**(name, rpc, explorer)
* **addresses**(chain\_id, tags, risk\_score)
* **contracts**(address, chain\_id, bytecode, abi, swc\_findings\[])
* **alerts**(source, rule\_id, severity, evidence\_json, att\&ck, chain\_ctx)
* **incidents**(status, priority, timeline\[], sla)
* **playbooks**(steps\[], approvals, guardrails)
* **actions**(type, params, approved\_by, result)
* **indicators**(ioc\_type, value, first\_seen, sightings)
* **ttp\_knowledge**(technique\_id, docs\_vec)
* **jobs**(type, status, progress, logs)
* **audits**(actor, action, resource, purpose, timestamp, signature)

---

### API Surface (sample)

**REST**

* `POST /ingest/{source}` — submit telemetry/logs/Iocs
* `POST /chain/simulate` — simulate EVM tx and risk assess
* `POST /contracts/scan` — run static/symbolic analyzers
* `POST /incidents` / `PATCH /incidents/{id}` — manage life cycle
* `POST /playbooks/{id}/run` — propose actions (approval gated)
* `GET /intel/search?q=...` — RAG with citations

**WebSockets**

* `/ws/alerts` live triage; `/ws/incidents/{id}` timeline updates; `/ws/sim/{id}` simulation stream

---

### Security, Privacy & Compliance

* Principle of least privilege; scoped keys; secrets vault; KMS envelope encryption.
* Evidence integrity with hashing/signatures; tamper‑evident audit logs.
* PII minimization and retention policies; region‑based residency.
* Change‑management: two‑person rule for sensitive playbooks (key rotations, contract pausing).

---

### Non‑Functional Requirements

* **Performance**: p95 alert triage < 500ms (cached), on‑chain sim < 2s typical.
* **Scale**: 10k+ concurrent users; 100k EPS ingestion bursts; multi‑region read replicas.
* **Reliability**: 99.9% uptime; graceful degradation to alert view if AI/off‑chain tools fail.

---

### Deployment & Scaling

* **Frontend**: Vercel (ISR, edge cache).
* **Backend**: Render autoscaling; workers for ingest/analysis/sim/response; Redis queues & rate limits.
* **DB**: PostgreSQL + **pgvector** (+ TimescaleDB optional); PITR; backups.

**Env Vars (excerpt)**

```
OPENAI_API_KEY=
ANTHROPIC_API_KEY=
DATABASE_URL=
REDIS_URL=
JWT_SECRET=
OBJECT_STORAGE_BUCKET=
RPC_PROVIDERS= # Alchemy/Infura/QuickNode
SIEM_CONFIG=
CLOUD_CONFIG=
ALLOWED_ORIGINS=
```

---

## Success Metrics

* **MTTD/MTTR** reductions vs baseline; **precision/recall** of detections; false‑positive rate.
* **On‑chain loss prevention** estimates (blocked or mitigated events).
* **Rule quality**: detection‑as‑code unit tests pass rate; drift detector alerts.
* **Process**: % of actions with rationale & rollback; approval SLA adherence.

---

## 2) Framework Choice (LangGraph + CrewAI + LangChain + RAG)

* **LangGraph** → deterministic, inspectable orchestration for safety‑critical responses.
* **CrewAI** → maps to SOC roles (triage, hunt, IR lead, GRC, on‑chain, auditor).
* **LangChain** → mature tool abstractions, retrievers, vector stores (pgvector).
* **RAG** → grounds every recommendation in rules, runbooks, and prior evidence; cite‑or‑refuse policy.

---

## 3) Dev Team Brief

### Goals

Deliver a **production‑ready, safety‑first** cyber defense mesh unifying Web2 and Web3 telemetry with explainable detections and approval‑gated response.

### Deliverables

1. Next.js frontend (Defense Console, Case View, On‑Chain Monitor, Contract Lab, Playbooks, Intel Hub).
2. FastAPI backend (ingest/correlate/RAG/simulate/playbooks/incidents) with WebSockets.
3. Postgres schema with pgvector (+ TimescaleDB optional), Redis queues, hybrid search.
4. LangGraph workflows + CrewAI roles; LangChain tools; guardrails + approval gates.
5. Connectors (SIEM/EDR/NDR/cloud/on‑chain/ITSM) and evidence vault.
6. CI/CD, tests (unit/integration/e2e), OpenAPI docs; Vercel + Render configs.

### Milestones

* **M1 (Weeks 1–2)**: Repos, auth/SSO, ingest pipeline MVP, alert stream.
* **M2 (Weeks 3–4)**: RAG Intel Hub, triage agent, on‑chain watcher, simulation panel.
* **M3 (Weeks 5–6)**: Contract Lab (SWC), playbooks with approvals, ITSM integration.
* **M4 (Weeks 7–8)**: Deception, forensics kits, load/perf hardening, GA.

### Definition of Done

* 100% actions require approvals; rollback paths validated; audit logs immutable.
* WCAG AA; Lighthouse ≥95; tests >90%; OpenAPI published; cost/latency SLOs met.

### Coding Standards

* Ruff/Black/mypy; eslint/prettier; pre‑commit; conventional commits; feature flags & DB migrations.

### Repo Structure

```
/apps
  /web (Next.js 14)
  /api (FastAPI)
/packages
  /ui (tailwind components)
  /workflows (LangGraph graphs)
  /agents (CrewAI roles)
  /retrievers (LangChain tools)
  /connectors (SIEM, EDR, cloud, chain, ITSM)
  /lib (shared types/clients)
/infra (IaC, deploy configs)
/tests (backend, frontend, e2e)
```

---

## Critical Prompts for Claude (Multi‑Agent Cybersecurity Defense)

**Prompt 1 — Project Setup & Architecture**

> "Create the complete project structure and architecture for **SentinelMesh AI**. Set up Next.js 14 + TypeScript + Tailwind, FastAPI with async SQLAlchemy + JWT/SSO/MFA, PostgreSQL with **pgvector** (+ optional TimescaleDB), Redis, and deploy configs for Vercel (frontend) and Render (backend). Include CI workflows, env templates, and scaffolding for **LangGraph** workflows with **CrewAI** roles and **LangChain** tools, plus connector stubs (SIEM/EDR/NDR/cloud/on‑chain/ITSM)."

**Prompt 2 — Core Backend Implementation**

> "Implement the FastAPI backend: assets/alerts/incidents/playbooks/actions/contracts/addresses/chains/indicators/ttp\_knowledge/audits models and endpoints; ingest/correlate pipelines; embeddings into pgvector; hybrid retrieval (BM25 + dense); JWT + RBAC + RLS; WebSockets for streaming; logging/OTel; immutable audit trails; integrations for SIEM, cloud, and on‑chain providers."

**Prompt 3 — Frontend Components & UI**

> "Build the Next.js UI: Defense Console (live alerts), Case View (timeline + graph), On‑Chain Monitor (mempool/tx + sim), Contract Lab (SWC findings), Playbooks (approvals/guardrails), and Intel Hub (RAG with citations). Ensure dark/light themes and WCAG 2.1 AA."

**Prompt 4 — AI Integration & Features**

> "Wire **LangGraph** flows (detect → enrich → decide → respond → review) with **CrewAI** agents (Triage, Hunter, On‑Chain Watcher, Auditor, Commander, GRC, Deception). Use **LangChain** retrievers over rules/runbooks/ATT\&CK/SWC; enforce cite‑or‑refuse, numeric sanity checks, and **approval‑before‑action**. Add detection‑as‑code tests and post‑mortem generation."

**Prompt 5 — Deployment & Optimization**

> "Prepare for production: Vercel + Render configs, pgvector/Timescale tuning, Redis rate limits/queues, Playwright e2e tests, load/perf tests, OpenAPI docs, monitoring/alerts (Prometheus/Grafana), backups/PITR, a11y/perf audits, and SLO dashboards (MTTD, MTTR, precision/recall, false positive rate)."

---

## Roadmap (90 Days)

* **Day 30**: Ingest + live alerts, basic triage, on‑chain feed.
* **Day 60**: Contract Lab GA, simulation, approval‑gated playbooks, ITSM integration.
* **Day 90**: Deception/forensics kits, intel curation, enterprise SSO/SAML, multi‑region scale.

---

## One‑Slide Pitch

**What**: A multi‑agent, safety‑first SOC platform that defends **cloud, endpoints, and blockchains**.
**Why it wins**: Deterministic orchestration + explainable detections + on‑chain response with strict approvals.
**Who**: Exchanges, DeFi protocols, web3 wallets, L2s, and security‑mature enterprises.
**CTA**: *“See it, prove it, stop it — safely.”*





FOLLOW THIS 8 STEP PLAN TO PREPARE THE INFRASTRUCTURE
-----------------------------------------------------

# 🚀 Claude Fullstack Repo Prep – Optimized 8 Step Plan

  
The goal: build an extensive frontend + backend scaffold so Claude Code only has to finish ~20% of the work.  
Each step must be **completed ** before advancing  (this is important).
IMPORTANT: YOU ARE BUILDING ONLY THE INFRASTRUCTURE OF THE APPLICATION NOT THE APPLICATION ITSELF !!!. FOLLOW THE STEPS IN NUMERICAL ORDER !!! starting from step 1.
You are doing the groundwork for the application, including setting up the folder structure, configuration files, and any necessary boilerplate code.
IMPORTANT: the checklist in each step has to be checked off 100% before moving to the next step. And always provide comments to your code blocks so that even a non-tech person can understand what you have done.

---

## STEP 1 — Build the Rich Infrastructure
Create a **deep scaffold** for both frontend and backend so Claude code can recognize the architecture immediately.

- Build a **frontend app shell** with routing, placeholder pages, components, and styling setup.  
- Build a **backend app shell** with API structure, health endpoint, and config in place.  
- Include `REPO_MAP.md`, `API_SPEC.md`, and a draft `CLAUDE.md` in the `docs/` folder.  (create the docs folder if it does not  already exist)
- Add **TODO markers and folder-level `_INSTRUCTIONS.md`** files so Claude knows exactly where to add logic.

**Deliverables**
- Frontend app shell with routing, placeholder pages, components, and styling setup  
- Backend app shell with API structure, health endpoint, and config  
- `docs/REPO_MAP.md`, `docs/API_SPEC.md` (stub), and draft `docs/CLAUDE.md`  
- TODO markers + folder-level `_INSTRUCTIONS.md` files  

**Checklist**
- [ ] Frontend scaffold built  
- [ ] Backend scaffold built 
- [ ] Docs folder created with drafts (`REPO_MAP.md`, `API_SPEC.md`, `CLAUDE.md`)  
- [ ] TODO markers and `_INSTRUCTIONS.md` stubs in place  

---

## STEP 2 — Enrich the Scaffold
If the repo looks shallow, enrich it so Claude needs fewer leaps of imagination.  

Add:
- Sample frontend routes and components (`/`, `/about`, `/dashboard`)  
- Domain model stubs and types/interfaces  
- Mock data + fixtures for UI flows  
- README files with quick run instructions for both frontend and backend  
- Instructions embedded in folders (e.g. `CLAUDE_TASK: …`)

**Deliverables**
- Sample routes and pages (`/`, `/about`, `/dashboard`)  
- Domain model stubs and type definitions  
- Mock data and fixtures for UI flows  
- README files for frontend and backend with run instructions  
- Folder-level instructions (`_INSTRUCTIONS.md`)  

**Checklist**
- [ ] At least 2–3 sample routes/pages exist  
- [ ] Domain types/interfaces stubbed out  
- [ ] Mock data + fixtures included  
- [ ] README_FRONTEND.md and README_BACKEND.md added  
- [ ] Each folder has `_INSTRUCTIONS.md` where relevant 

---

## STEP 3 — Audit for Alignment
Check that the scaffold actually matches the product brief, tech specs, and UX /UI goals.
Add additional UI/UX elements (if needed) to make the application visually appealing (and update the design requirements after that)

- Do navigation and pages reflect the product’s main flows?  
- Do API endpoints match the UI needs?  
- Is the chosen tech stack consistent (no unused or conflicting libraries)?  
- Is the UX direction reflected (design tokens, layout, component stubs)?

**Deliverables**
- Alignment review across Product ↔ UI/UX ↔ Tech  
- Identify any missing flows, mismatched libraries, or conflicting instructions  

**Checklist**
- [ ] Navigation structure matches product journeys  
- [ ] Components/pages map to required features  
- [ ] API endpoints cover MVP needs  
- [ ] No contradictory or unused technologies  

---

## STEP 4 — Document the Architecture
Now make the docs **Claude-ready**:

- **REPO_MAP.md**: Full repo breakdown with roles of each folder  
- **API_SPEC.md**: Endpoints, payloads, error handling  
- **CLAUDE.md**: Editing rules, coding conventions, AI collaboration guidelines  

These three files are the **context backbone** Claude will use to understand the repo.

**Deliverables**
- `REPO_MAP.md`: full repo breakdown with folder purposes  
- `API_SPEC.md`: endpoints, models, error conventions  
- `CLAUDE.md`: collaboration rules, editing boundaries  

**Checklist**
- [ ] REPO_MAP.md fully describes structure  
- [ ] API_SPEC.md covers all MVP endpoints and schemas  
- [ ] CLAUDE.md includes project overview, editing rules, examples  

---

## STEP 5 — Improve the Prompt
Enhance the prompt (in `docs/PROMPT_DECLARATION.md`) with details Claude needs:

- FE/BE boundaries and data contracts  
- UX guidelines (states, accessibility, interaction patterns)  
- Performance budgets (bundle size, API latency)  
- Security constraints (auth, rate limits, PII handling)  
- Testing expectations (unit, integration, end-to-end)

**Deliverables**
- FE/BE boundaries and contracts  
- UX guidelines (states, accessibility, patterns)  
- Performance budgets (bundle size, latency targets)  
- Security constraints (auth, PII, rate limits)  
- Testing expectations  

**Checklist**
- [ ] Prompt includes FE/BE division of responsibility  
- [ ] UX principles and design tokens specified  
- [ ] Performance/security/testing requirements added  
- [ ] Prompt is concrete and actionable for Claude  

---

## STEP 6 — Expert Audit of the Prompt
Now do a **meticulous audit** of the one-page prompt declaration.

- Add Frontend Architecture, Backend Architecture, Design requirements, Core Integrations, Success Criteria, Implementation Guidelines and Security & Compliance categories from this Project Brief to the prompt declaration.
- Remove inconsistencies, duplicates, or unused technologies  
- Ensure Tech Stack → Product → Scaffold alignment (no mismatches)  
- Add UI/UX details that make the product visually appealing and usable  
- Double-check frontend and backend folders are ready  
- Confirm editing boundaries are clear (what Claude can/can’t touch)  
- Make the declaration **battle-tested and handoff-ready**

**Deliverables**
- Remove inconsistencies/duplicates  
- Ensure stack ↔ product ↔ scaffold alignment  
- Add UI/UX and accessibility details  
- Clarify file boundaries (editable vs do-not-touch)  
- Confirm prompt uses Claude-friendly syntax  

**Checklist**
- [ ] No unused or contradictory tech remains  
- [ ] UI/UX directives are product-specific and sufficient  
- [ ] Editing boundaries explicitly defined  
- [ ] Prompt syntax uses clear, imperative instructions  

---

## STEP 7 — Bird’s-Eye Repo Review
Do a quick top-level scan for missing pieces:

- All folders contain either code or `_INSTRUCTIONS.md`  
- `.env.example` files exist for both frontend and backend  
- CI/CD config is present and not trivially broken  
- Run scripts (`npm run dev`, `uvicorn …`) work end-to-end  
- No orphan TODOs without clear ownership

**Deliverables**
- Verify all core files exist  
- Confirm environment, CI, and scripts work end-to-end  

**Checklist**
- [ ] Every folder has code or `_INSTRUCTIONS.md`  
- [ ] `.env.example` present for both frontend and backend  
- [ ] CI pipeline triggers and passes basic checks  
- [ ] Dev script (`scripts/dev.sh`) runs both FE and BE  

---

## STEP 8 — Finalize CLAUDE.md
This is where Claude gets its **onboarding pack**. Make sure `CLAUDE.md` includes:

- **Project Overview**: one-paragraph purpose, stack, goals, target users  
- **Folder & File Structure**: what’s editable vs do-not-touch  
- **Coding Conventions**: style guides, naming rules, commenting expectations  
- **AI Collaboration Rules**: response format, edit rules, ambiguity handling  
- **Editing Rules**: full-file vs patches, locked files  
- **Dependencies & Setup**: frameworks, services, env vars  
- **Workflow & Tools**: how to run locally, FE/BE boundary, deployment notes  
- **Contextual Knowledge**: product quirks, domain rules, business logic caveats  
- **Examples**: good vs bad AI answer

**Deliverables**
- Project overview (purpose, stack, goals, users)  
- Folder & file structure with editable vs do-not-touch  
- Coding conventions (style, naming, commenting)  
- AI collaboration rules (response style, edit rules, ambiguity handling)  
- Dependencies and setup instructions  
- Workflow, deployment notes, contextual knowledge  
- Good vs bad answer examples  
- Fill out all the missing information in the CLAUDE.md file

**Checklist**
- [ ] Project overview section filled in  
- [ ] File boundaries clearly defined  
- [ ] Coding/style conventions included  
- [ ] AI collaboration & editing rules written  
- [ ] Dependencies & env notes covered  
- [ ] Workflow & deployment info added  
- [ ] Contextual knowledge documented  
- [ ] Good vs bad examples included  
- [ ] CLAUDE.md file does not miss any important information

---

# ✅ Outcome
When this 8-step plan is followed:
- The repo is a **rich, opinionated scaffold** (80% done).  
- Docs give Claude **clear boundaries + context**.  
- The one-page prompt is **battle-tested** and aligned.  
- Claude Code can safely and efficiently generate the missing 20%.  












