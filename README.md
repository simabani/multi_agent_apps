# [![Multi-Agent AI Applications](./docs/banner.svg)](./docs/banner.svg)

Orchestrated multi-agent teams built with **Pydantic AI** and **`pydantic-ai-harness` (`SubAgents`)**—showing how a front-desk router delegates across focused domain specialists without leaking context or losing backend tenant permissions.

**100% runnable and open source.** Clone it, time the hops, adapt it.

[🚀 Run one now](#-run-one-now) · [📂 Browse all agent teams](#-browse-all-agent-teams) · [⚖️ Single vs. Multi-Agent trade-offs](#️-single-vs-multi-agent-trade-offs)

---

## 🚀 Run one now

Launch the **Northstar Tracking & Claims Multi-Agent Team** (with a live `⏱` turn timer):

```bash
git clone https://github.com/simabani/multi_agent_apps.git
cd multi_agent_apps
uv sync
export OPENAI_API_KEY="sk-..."
export PYDANTIC_AI_NO_BANNER=1
uv run northstar_tracking_and_claims/agent.py
```

Then give it a **compound cross-domain request** that spans *both* teams in a single turn:
> *"What is our SLA credit on SHP-4821's 6-hour delay, and can you go ahead and issue that $180 credit now?"*

Watch the Front Desk call `tracking_specialist` first, then `claims_specialist` (triggering the supervisor approval gate), and synthesize both answers.

---

## 📂 Browse all agent teams

- [🌐 **Northstar Tracking & Claims Team**](./northstar_tracking_and_claims) — Coordinates a `tracking_specialist` (live shipment lookup + cited SLA RAG) and a `claims_specialist` (refund execution + `$50+` supervisor gate) while forwarding authenticated tenant `deps` in Python and timing every turn.
- [🏢 **Company IT & HR HelpDesk Router**](./company_helpdesk_router) — Routes employee requests between an `it` specialist (VPN, laptops, Okta, Wi-Fi) and an `hr` specialist (PTO, payroll, benefits, travel policy), keeping each specialist's message history isolated and lean.

---

## ⚖️ Single vs. Multi-Agent trade-offs

- **What gets better:** Focused toolsets per specialist (~5–10 tools instead of 30+), cleaner team ownership, and zero intermediate tool clutter in the parent router's context window.
- **What costs more:** Every delegated turn adds extra LLM hops (Router → Specialist → Router), increasing latency and token spend—which is why `northstar_tracking_and_claims` prints `⏱` elapsed time on every reply.

---

## 👩‍💻 Built by Sima Banijamali

Staff AI Product Manager building governed enterprise AI agents and 0 → 1 AI products.

[LinkedIn](https://www.linkedin.com/in/simaban/) · [Portfolio & Talks](https://simabani.lovable.app/) · [1:1 PM Mentoring](https://topmate.io/simab) · [GitHub @simabani](https://github.com/simabani)
