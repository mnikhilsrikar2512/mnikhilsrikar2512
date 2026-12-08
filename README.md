<a href="https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/"><img src="./assets/hero-flythrough.webp" width="100%" alt="Fly-through from my portfolio: Nikhil Srikar, backend and AI engineer. I turn AI ideas into production backends."/></a>

<p align="center">
  <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=2800&pause=700&color=A371F7&center=true&vCenter=true&width=640&lines=RAG+systems+on+local+LLMs;Multi-tenant+FastAPI+backends;Human-in-the-loop+AI+agents" alt="Typing intro"/></a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/nikhil-srikar-engineer"><img src="https://img.shields.io/badge/LinkedIn-Connect-1f6feb?style=for-the-badge&labelColor=121826&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
  <a href="mailto:m.nikhilsrikar@gmail.com"><img src="https://img.shields.io/badge/Email-Say_hi-a371f7?style=for-the-badge&labelColor=121826&logo=gmail&logoColor=white" alt="Email"/></a>
  <img src="https://img.shields.io/badge/Open_to-Backend_%7C_AI_roles-ff7a3d?style=for-the-badge&labelColor=121826" alt="Open to Backend and AI roles"/>
</p>

<p align="center"><a href="https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/"><img src="https://img.shields.io/badge/%E2%96%B6_Watch_my_portfolio-the_movie_version-a371f7?style=for-the-badge&labelColor=1f6feb" alt="Open my animated portfolio"/></a></p>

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

## The short version

An AI demo takes an afternoon. AI that a business can **trust in production** is harder: it has to answer from the right data, respond fast, stay safe, and keep people in control.

That gap is where I work. Here is how I close it, one problem at a time.

---

## 1 · Make AI answer from *your* data

> **Problem:** LLMs make things up when they don't know your documents.
> **My answer:** retrieval-augmented generation (RAG) on local models, so answers are grounded and no data leaves the building.

<p align="center"><img src="assets/anim-rag.svg" width="100%" alt="Animated RAG pipeline: question, embed, FAISS search, local LLM, answer"/></p>

**Built it in:** [Educational RAG](https://github.com/mnikhilsrikar2512/Educational_RAG) · [Wiki RAG](https://github.com/mnikhilsrikar2512/wiki-rag-app) · [RAG Bot](https://github.com/mnikhilsrikar2512/RAG_bot) · website RAG inside [Rebot](https://github.com/mnikhilsrikar2512/Rebot)

## 2 · Make it fast and cheap


> **Problem:** every LLM call costs time and money.
> **My answer:** a layered pipeline of caches, rules and a vector router, so most requests never reach the model.

<p align="center"><img src="assets/anim-cache.svg" width="100%" alt="Animated layered LLM pipeline where cache hits answer in about 20 ms"/></p>

**Built it in:** [AI Text Improver](https://github.com/mnikhilsrikar2512/ai-text-improver-api). Cached responses drop from **~1 s to ~20 ms**.

## 3 · Make it safe for many customers


> **Problem:** one chatbot serving many companies must never leak data or go off-script.
> **My answer:** classify every message, check it against policy, then answer only from that tenant's data.

<p align="center"><img src="assets/anim-guardrails.svg" width="100%" alt="Animated multi-tenant chatbot flow: classifier, guardrails, tenant-scoped RAG, answer"/></p>

**Built it in:** [Rebot](https://github.com/mnikhilsrikar2512/Rebot), with a 12-domain classifier, guardrails, a p95 < 700 ms target and 45 tests.

## 4 · Keep humans in control


> **Problem:** businesses won't let AI act on its own.
> **My answer:** agents draft, people approve, and every run is audited.

<p align="center"><img src="assets/anim-agent.svg" width="100%" alt="Animated human-in-the-loop agent: agent drafts, human approves, audit log"/></p>

**Built it in:** [RecruitOps](https://github.com/mnikhilsrikar2512/recruitops), which has resume-screening, daily-brief and inbox-triage agents inside a multi-tenant platform with **590+ tests** and **190+ API endpoints**.

## 5 · Ship it fast, without cutting corners

> I build with AI coding agents (Claude Code, OpenAI Codex), but I own the spec, review every diff, and let CI prove it works.

<p align="center"><img src="assets/anim-workflow.svg" width="100%" alt="Animated workflow: spec, AI agents build, human review, CI, ship"/></p>

---

## The proof: projects

Each project below answers one question: what problem it solves, what I built, and what came out of it.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/recruitops"><img src="assets/recruitops-landing.jpg" alt="RecruitOps"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/recruitops">RecruitOps</a></h3>
<b>Problem:</b> hiring teams juggle requisitions, interviews and offers across separate tools, and won't let AI act unchecked.<br/>
<b>Built:</b> a multi-tenant FastAPI platform covering the whole pipeline, with per-action RBAC, MFA and human-approved AI agents (resume screener, daily brief, inbox triage).<br/>
<b>Result:</b> 46K lines, 190+ endpoints, 590+ tests in CI, p95 alerts at &lt;400 ms reads.<br/><br/>
<sub>FastAPI · SQL Server · RBAC · MFA · AI agents · Docker</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/Rebot"><img src="assets/rebot-architecture.svg" alt="Rebot architecture"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/Rebot">Rebot</a></h3>
<b>Problem:</b> one chatbot serving many companies must never leak data or go off-script.<br/>
<b>Built:</b> a 12-domain classifier with guardrails, website RAG and a tool/webhook runtime, with every answer scoped by role-aware JWT policies.<br/>
<b>Result:</b> tenant-safe answers against a p95 &lt; 700 ms target, 45 tests and versioned OpenAPI snapshots in CI.<br/><br/>
<sub>FastAPI · RAG · PyJWT · SQL Server · Docker</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/ai-text-improver-api"><img src="assets/text-improver-pipeline.svg" alt="AI Text Improver pipeline"/></a>
<h3><a href="https://github.com/mnikhilsrikar2512/ai-text-improver-api">AI Text Improver</a></h3>
<b>Problem:</b> every LLM call costs time and money.<br/>
<b>Built:</b> a layered pipeline (exact cache, rules, semantic cache, FAISS intent router, then a local LLM). Its <a href="https://github.com/mnikhilsrikar2512/text-improver">HR-safe variant</a> adds guardrails and learns from feedback.<br/>
<b>Result:</b> cached responses drop from ~1 s to ~20 ms, with 43 tests.<br/><br/>
<sub>FastAPI · Ollama · Redis · FAISS</sub>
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
<b>Built:</b> a writing copilot running Phi-3-mini (4-bit) on Apple Silicon through MLX, which detects whether you want a draft, an explanation or a rewrite.<br/>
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

### Smaller builds

| Project | Problem | Built | Result |
|---|---|---|---|
| [Wiki RAG](https://github.com/mnikhilsrikar2512/wiki-rag-app) | LLMs guess when they lack facts | Chunk → embed → FAISS search → LLM over Wikipedia | Answers grounded in retrieved articles |
| [Educational RAG](https://github.com/mnikhilsrikar2512/Educational_RAG) | Students can't query their course PDFs | Offline Q&A over AI, algorithms, CS and Python PDFs | Runs 100% locally with Ollama |
| [RAG Bot](https://github.com/mnikhilsrikar2512/RAG_bot) | Answers drift from the source document | Chatbot with semantic search over a PDF knowledge base | Context-aware answers from your own PDFs |
| [FoodApp chatbot](https://github.com/mnikhilsrikar2512/Food_app_chatbot) | Diners ask the same menu and hours questions | Scrapes and caches restaurant info, fuzzy intent matching | Instant answers on menu, location, hours, contact |
| [Employee Leave API](https://github.com/mnikhilsrikar2512/employee-leave-api) | Leave requests get lost in email | REST API for apply, approve or reject, balances and history | Business-rule validated leave workflow |

### At work: four SaaS products (private)

At Visionyle Solutions I build backend services and REST APIs for four in-house products used by business clients. The code is private, so here is what they do:

- **Workforce management platform:** backend services and APIs for running a team day to day.
- **Project planning hub:** APIs and data models for planning and tracking projects.
- **WhatsApp Business messaging tool:** create, manage and send approved message templates, so clients can automate customer messaging.
- **Billing system:** invoice generation, payment tracking and financial reports.

I own features end to end, from API design and schema to tests and deployment.

---

## Where I've been

<p align="center"><img src="assets/anim-journey.svg" width="100%" alt="Timeline: BTech at GITAM, MS at University of Cincinnati, Project Lead in Data and AI, Junior Developer building 4 SaaS products"/></p>

## Tools I use

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,fastapi,js,redis,docker,githubactions,nginx,aws,git,linux&perline=10" alt="Tech stack icons"/>
</p>
<p align="center">
  <img src="https://img.shields.io/badge/SQL_Server-CC2927?style=flat-square&logo=microsoftsqlserver&logoColor=white"/>
  <img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white"/>
  <img src="https://img.shields.io/badge/FAISS-0467DF?style=flat-square&logo=meta&logoColor=white"/>
  <img src="https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white"/>
  <img src="https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black"/>
  <img src="https://img.shields.io/badge/MLX-000000?style=flat-square&logo=apple&logoColor=white"/>
  <img src="https://img.shields.io/badge/Claude_Code-D97757?style=flat-square&logo=anthropic&logoColor=white"/>
  <img src="https://img.shields.io/badge/OpenAI_Codex-412991?style=flat-square&logo=openai&logoColor=white"/>
</p>

## Let's build something

I'm open to **Backend Engineer (Python) and AI/LLM Engineer roles**, in India, through relocation or remotely. If you need AI that works in production, not just in a demo, [let's talk](https://www.linkedin.com/in/nikhil-srikar-engineer).

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:a371f7,50:1f6feb,100:0d1117&height=110&section=footer" width="100%" alt=""/>
