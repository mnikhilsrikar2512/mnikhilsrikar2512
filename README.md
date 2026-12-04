<a href="https://mnikhilsrikar2512.github.io/mnikhilsrikar2512/"><img src="./assets/readme-banner.webp" width="100%" alt="Nikhil Srikar: I turn AI ideas into production backends. Nikhil and his fox sidekick Byte wave hello."/></a>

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

<img align="right" width="135" src="./assets/sprites/duo_04.webp" alt="Nikhil and Byte sprinting"/>

> **Problem:** every LLM call costs time and money.
> **My answer:** a layered pipeline of caches, rules and a vector router, so most requests never reach the model.

<p align="center"><img src="assets/anim-cache.svg" width="100%" alt="Animated layered LLM pipeline where cache hits answer in about 20 ms"/></p>

**Built it in:** [AI Text Improver](https://github.com/mnikhilsrikar2512/ai-text-improver-api). Cached responses drop from **~1 s to ~20 ms**.

## 3 · Make it safe for many customers

<img align="right" width="135" src="./assets/sprites/duo_05.webp" alt="Nikhil typing on a glowing laptop while Byte watches"/>

> **Problem:** one chatbot serving many companies must never leak data or go off-script.
> **My answer:** classify every message, check it against policy, then answer only from that tenant's data.

<p align="center"><img src="assets/anim-guardrails.svg" width="100%" alt="Animated multi-tenant chatbot flow: classifier, guardrails, tenant-scoped RAG, answer"/></p>

**Built it in:** [Rebot](https://github.com/mnikhilsrikar2512/Rebot), with a 12-domain classifier, guardrails, a p95 < 700 ms target and 45 tests.

## 4 · Keep humans in control

<img align="right" width="135" src="./assets/sprites/duo_03.webp" alt="Nikhil holding a glowing shield while Byte stands guard"/>

> **Problem:** businesses won't let AI act on its own.
> **My answer:** agents draft, people approve, and every run is audited.

<p align="center"><img src="assets/anim-agent.svg" width="100%" alt="Animated human-in-the-loop agent: agent drafts, human approves, audit log"/></p>

**Built it in:** [RecruitOps](https://github.com/mnikhilsrikar2512/recruitops), which has resume-screening, daily-brief and inbox-triage agents inside a multi-tenant platform with **590+ tests** and **190+ API endpoints**.

## 5 · Ship it fast, without cutting corners

> I build with AI coding agents (Claude Code, OpenAI Codex), but I own the spec, review every diff, and let CI prove it works.

<p align="center"><img src="assets/anim-workflow.svg" width="100%" alt="Animated workflow: spec, AI agents build, human review, CI, ship"/></p>

---

## The proof: projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/recruitops"><img src="assets/recruitops-landing.jpg" alt="RecruitOps"/></a>
<h3>RecruitOps</h3>
Multi-tenant recruiting platform with human-approved AI agents.<br/><br/>
<img src="https://img.shields.io/badge/590%2B-tests-3fb950?style=flat-square"/> <img src="https://img.shields.io/badge/190%2B-API_endpoints-58a6ff?style=flat-square"/> <img src="https://img.shields.io/badge/p95-%3C400ms-d29922?style=flat-square"/><br/>
<sub>FastAPI · SQL Server · RBAC · MFA · AI agents · Docker</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/Rebot"><img src="assets/rebot-architecture.svg" alt="Rebot architecture"/></a>
<h3>Rebot</h3>
Tenant-aware chatbot API with guardrails, RAG and a tool runtime.<br/><br/>
<img src="https://img.shields.io/badge/45-tests-3fb950?style=flat-square"/> <img src="https://img.shields.io/badge/p95-%3C700ms-d29922?style=flat-square"/><br/>
<sub>FastAPI · RAG · PyJWT · SQL Server · Docker</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/ai-text-improver-api"><img src="assets/text-improver-pipeline.svg" alt="AI Text Improver pipeline"/></a>
<h3>AI Text Improver</h3>
Local-LLM writing API where caches answer most requests. Its <a href="https://github.com/mnikhilsrikar2512/text-improver">HR-safe variant</a> learns from feedback.<br/><br/>
<img src="https://img.shields.io/badge/latency-~1s_%E2%86%92_~20ms-3fb950?style=flat-square"/> <img src="https://img.shields.io/badge/43-tests-58a6ff?style=flat-square"/><br/>
<sub>FastAPI · Ollama · Redis · FAISS</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/FinanceTracker"><img src="assets/finly-landing.png" alt="Finly"/></a>
<img align="right" width="110" src="./assets/sprites/duo_06.webp" alt="Nikhil reading a glowing blueprint while Byte points at it"/>
<h3>Finly</h3>
Full-stack finance workspace with dashboards, budgets and reports.<br/><br/>
<img src="https://img.shields.io/badge/65-API_endpoints-58a6ff?style=flat-square"/><br/>
<sub>FastAPI · SQLAlchemy · SQL Server · Docker · JavaScript</sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/mnikhilsrikar2512/AI_Copilot_api"><img src="assets/ai-copilot.png" alt="AI Copilot"/></a>
<h3>AI Copilot</h3>
Writing copilot running Phi-3 on Apple Silicon.<br/><br/>
<sub>FastAPI · MLX-LM · Phi-3</sub>
</td>
<td width="50%" valign="top"></td>
</tr>
</table>

<details>
<summary><b>More projects</b></summary>
<br/>

| Project | What it does | Stack |
|---|---|---|
| [FoodApp chatbot](https://github.com/mnikhilsrikar2512/Food_app_chatbot) | Restaurant assistant with scraping and fuzzy intent matching | FastAPI · NLP |
| [Employee Leave API](https://github.com/mnikhilsrikar2512/employee-leave-api) | Leave workflows, approvals and balances | FastAPI · SQL Server · Docker |

</details>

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
