<a href="https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/"><img src="./assets/hero-film.webp" width="100%" alt="Nikhil Srikar, Backend and AI Systems Engineer. Clip from my portfolio, where a production system is built part by part as you scroll."/></a>

<h3 align="center">Backend &amp; AI Systems Engineer · Python · FastAPI · RAG · AI Agents</h3>

<p align="center">
  <a href="https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/"><img src="https://img.shields.io/badge/Portfolio-3D_case_study-f0883e?style=flat-square&labelColor=0d1117" alt="Portfolio"/></a>
  <a href="https://www.linkedin.com/in/nikhil-srikar-engineer"><img src="https://img.shields.io/badge/LinkedIn-nikhil--srikar--engineer-0a66c2?style=flat-square&labelColor=0d1117&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:m.nikhilsrikar@gmail.com"><img src="https://img.shields.io/badge/Email-m.nikhilsrikar%40gmail.com-8957e5?style=flat-square&labelColor=0d1117&logo=gmail&logoColor=white" alt="Email"/></a>
  <img src="https://img.shields.io/badge/Status-Open_to_work-2ea043?style=flat-square&labelColor=0d1117" alt="Open to work"/>
</p>

I design and build backend systems that put AI into production safely: multi-tenant FastAPI services, secure REST APIs, and LLM features (RAG, semantic caching, guardrails, human-approved agents) that stay fast and predictable under real load. I currently build four SaaS products at Visionyle Solutions, and I hold an MS in Information Technology from the University of Cincinnati.

<p align="center"><img src="assets/anim-stats.svg" width="100%" alt="12 public projects, 680+ automated tests, 290+ API endpoints, ~20 ms cached LLM response"/></p>

## At a glance

| | |
|---|---|
| **Roles** | Backend Engineer (Python) · AI / LLM Engineer |
| **Core stack** | Python, FastAPI, REST APIs, SQLAlchemy, SQL Server, Redis, Docker, CI/CD (GitHub Actions), AWS |
| **AI** | LLMs, RAG, LangChain, embeddings, FAISS vector search, semantic caching, AI agents, guardrails |
| **Experience** | 1 year building four production SaaS products · MS in IT, University of Cincinnati (GPA 3.79) |
| **Location** | India · open to relocation and remote |
| **Resume** | [Ask me on LinkedIn](https://www.linkedin.com/in/nikhil-srikar-engineer) or [email](mailto:m.nikhilsrikar@gmail.com) |

## Experience

**Junior Developer · Visionyle Solutions, India** &nbsp;·&nbsp; *Jan 2026 – Present*

Backend services and REST APIs for four in-house SaaS products used by business clients. The code is private, so the products are described by what they do.

- **Workforce management platform:** backend services and APIs that run a team's day-to-day operations.
- **Project planning hub:** APIs and data models for planning and tracking projects.
- **WhatsApp Business messaging:** create, manage and send approved message templates so clients can automate customer communication.
- **Billing system:** invoice generation, payment tracking and financial reporting.
- Own features end to end, from API design and database schema to tests and deployment, using spec-first development, AI coding agents and review of every change.

**Graduate Project Lead, Data &amp; AI Systems · University of Cincinnati, USA** &nbsp;·&nbsp; *Jan 2024 – Mar 2024*

- Led a project to forecast workforce needs, building predictive models with Python, SQL and machine learning that improved prediction accuracy by 30%.

## Featured projects

Each project is summarised as the problem it solves, what I built, and the measurable result.

<table>
<tr>
<td width="50%" valign="top">
<h3>Multi-tenant recruitment platform</h3>
<b>Problem:</b> hiring teams juggle requisitions, interviews and offers across separate tools, and won't let AI act unchecked.<br/>
<b>Built:</b> a multi-tenant FastAPI platform covering the whole pipeline, with per-action RBAC, MFA and human-approved AI agents (resume screener, daily brief, inbox triage).<br/>
<b>Result:</b> 46K lines, 190+ endpoints, 590+ tests in CI, p95 alerts at &lt;400 ms reads.<br/><br/>
<sub>FastAPI · SQL Server · RBAC · MFA · AI agents · Docker</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/Rebot"><img src="assets/rebot-architecture.svg" alt="Rebot architecture"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/Rebot">Rebot</a></h3>
<b>Problem:</b> one chatbot serving many companies must never leak data or go off-script.<br/>
<b>Built:</b> a 12-domain classifier with guardrails, website RAG and a tool/webhook runtime, with every answer scoped by role-aware JWT policies. A local LLM can pick which account facts answer a question, but never writes the reply.<br/>
<b>Result:</b> replies built only from the signed-in user's own data, templates when the model is off, 58 tests and versioned OpenAPI snapshots in CI.<br/><br/>
<sub>FastAPI · Ollama · RAG · PyJWT · SQL Server · Docker</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/text-improver"><img src="assets/text-improver-pipeline.svg" alt="AI Text Improver pipeline"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/text-improver">AI Text Improver</a></h3>
<b>Problem:</b> rough workplace messages need polish, but pasting them into a cloud AI shares them, and local models are slow.<br/>
<b>Built:</b> a rewriting API on a local LLM that discards any rewrite that changes a number, learns from feedback, and recognises a repeated message despite typing differences.<br/>
<b>Result:</b> a repeated message drops from 10–25 s to 2 ms on an 8 GB laptop, with 49 tests in CI.<br/><br/>
<sub>FastAPI · Ollama · Redis · LanguageTool</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/FinanceTracker"><img src="assets/finly-landing.png" alt="Finly"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/FinanceTracker">Finly</a></h3>
<b>Problem:</b> people track money across spreadsheets and apps with no single view.<br/>
<b>Built:</b> a full-stack finance workspace with user and admin dashboards, budgets, JWT auth, rate limiting and CSV/PDF reports.<br/>
<b>Result:</b> 65 API endpoints, running locally with one Docker Compose command.<br/><br/>
<sub>FastAPI · SQLAlchemy · SQL Server · Docker · JavaScript</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/AI_Copilot_api"><img src="assets/ai-copilot.png" alt="AI Copilot"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/AI_Copilot_api">AI Copilot</a></h3>
<b>Problem:</b> cloud writing assistants send your drafts to someone else's servers.<br/>
<b>Built:</b> a writing copilot running Phi-3-mini (4-bit) on Apple Silicon through MLX, which drafts, rewrites, shortens, proofreads and explains in the tone you choose.<br/>
<b>Result:</b> a private copilot with a web editor that runs fully on a laptop.<br/><br/>
<sub>FastAPI · MLX-LM · Phi-3 · JavaScript</sub>
</td>
<td width="50%" valign="top">
<a href="https://mnikhilsrikar2512.github.io/singapore-entry-roadmap/"><img src="assets/singapore-roadmap.png" alt="Singapore Entry Roadmap"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/singapore-entry-roadmap">Singapore Entry Roadmap</a></h3>
<b>Problem:</b> setting up a Singapore subsidiary means dozens of steps, costs and deadlines.<br/>
<b>Built:</b> an interactive playbook with a 7-phase roadmap, progress tracker, year-1 cost estimator (SGD and INR) and compliance calendar.<br/>
<b>Result:</b> 54 checklist items in one <a href="https://mnikhilsrikar2512.github.io/singapore-entry-roadmap/">live page</a> that saves progress in the browser.<br/><br/>
<sub>HTML · JavaScript · GitHub Pages</sub>
</td>
</tr>
</table>

## Open-source builds

| Project | Problem | Built | Result |
|---|---|---|---|
| [Wiki RAG](https://github.com/mnikhilsrikar2512/wiki-rag-app) | LLMs guess when they lack facts | Search over any Wikipedia articles you name, then an answer from a local LLM | Cites its articles, and says so when it has no answer |
| [Educational RAG](https://github.com/mnikhilsrikar2512/Educational_RAG) | Students can't query their course PDFs | Offline Q&A over AI, algorithms, CS and Python PDFs | Runs 100% locally with Ollama |
| [RAG Bot](https://github.com/mnikhilsrikar2512/RAG_bot) | Small teams answer the same questions from their documents again and again | Document chatbot with private customer logins, usage plans, a chat page for websites and a Docker setup with HTTPS | Names its sources, and finds answers to questions in English, Hindi, Telugu and Tamil |
| [FoodApp chatbot](https://github.com/mnikhilsrikar2512/Food_app_chatbot) | Diners ask the same menu and hours questions | Rule-based chat API that reads the live menu and understands requests like "veg starters under 200" | Instant answers with add-to-order buttons, with no AI cost per message |
| [Employee Leave API](https://github.com/mnikhilsrikar2512/employee-leave-api) | Leave requests get lost in email | REST API with employee and manager logins, yearly balances and one-time approvals | Blocks overspent allowances and overlapping dates, even for simultaneous requests, tested on SQL Server |

## How I build AI for production

| Challenge | Approach | Where it's proven |
|---|---|---|
| LLMs invent answers about your data | Retrieval-augmented generation on local models, so answers are grounded and data stays in-house | Educational RAG, Wiki RAG, RAG Bot |
| Every LLM call costs time and money | A cache that ignores typing differences but never guesses that two messages mean the same | AI Text Improver (10–25 s → 2 ms cached) |
| One assistant serving many companies | Per-message classification, policy guardrails and tenant-scoped retrieval | Rebot (12-domain classifier, 58 tests) |
| Businesses won't let AI act alone | Agents draft, people approve, every run is audited | Multi-tenant recruitment platform (590+ tests) |
| Shipping fast without breaking things | I own the spec, AI agents implement, I review every diff, CI proves it | All of the above |

<details>
<summary><b>See the architectures, animated</b></summary>
<br/>
<p align="center"><img src="assets/anim-rag.svg" width="100%" alt="RAG pipeline: question, embed, FAISS search, local LLM, answer"/></p>
<p align="center"><img src="assets/anim-cache.svg" width="100%" alt="Layered LLM pipeline where cache hits answer in about 20 ms"/></p>
<p align="center"><img src="assets/anim-guardrails.svg" width="100%" alt="Multi-tenant chatbot flow: classifier, guardrails, tenant-scoped RAG, answer"/></p>
<p align="center"><img src="assets/anim-agent.svg" width="100%" alt="Human-in-the-loop agent: agent drafts, human approves, audit log"/></p>
<p align="center"><img src="assets/anim-workflow.svg" width="100%" alt="Workflow: spec, AI agents build, human review, CI, ship"/></p>
</details>

## Tech stack

| Area | Tools |
|---|---|
| **Languages** | Python, SQL, JavaScript |
| **Backend** | FastAPI, SQLAlchemy, Pydantic, REST APIs, JWT, MFA, RBAC, multi-tenancy, rate limiting |
| **Data** | SQL Server, Redis, FAISS (vector search) |
| **AI / LLM** | RAG, LangChain, Sentence-Transformers, Ollama, MLX, Hugging Face, semantic caching, guardrails, AI agents |
| **DevOps &amp; quality** | Docker, Docker Compose, GitHub Actions (CI/CD), pytest, OpenAPI contract tests, Nginx, Caddy, AWS, Linux |
| **AI-assisted development** | Claude Code, OpenAI Codex |

<p align="center"><img src="https://skillicons.dev/icons?i=python,fastapi,js,redis,docker,githubactions,nginx,aws,git,linux&perline=10" alt="Tech stack icons"/></p>

## Education

- **MS, Information Technology** · University of Cincinnati, USA · 2023 – 2024 · GPA 3.79 / 4
- **BTech, Computer Science** · GITAM, India · 2018 – 2022 · 7.5 / 10

## Contact

Open to **Backend Engineer (Python)** and **AI / LLM Engineer** roles in India, by relocation, or remote.
Reach me on [LinkedIn](https://www.linkedin.com/in/nikhil-srikar-engineer) or at [m.nikhilsrikar@gmail.com](mailto:m.nikhilsrikar@gmail.com), or take the [3D portfolio tour](https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/).
