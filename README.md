# Multi-Agent AI Applications

Orchestrated multi-agent systems built with **[Pydantic AI](https://pydantic.dev/docs/ai/overview/)** and **`pydantic-ai-harness` (`SubAgents`)**, focusing on domain isolation, forwarded security dependencies (`deps`), human-in-the-loop gates, and latency trade-offs.

## Directory Structure

```text
multi_agent_apps/
├── company_helpdesk_router/          # Front-Desk Router delegating across IT & HR specialist sub-agents
└── northstar_tracking_and_claims/    # Interactive B2B orchestrator: Tracking/SLA + Claims/HITL specialists with turn latency timer
```

## Multi-Agent Systems Catalog

| Project | Specialists | Key Architecture & PM Trade-offs |
| :------ | :---------- | :------------------------------- |
| **[`northstar_tracking_and_claims/`](./northstar_tracking_and_claims)** | `tracking_specialist` · `claims_specialist` | Compound cross-domain delegation (shipment lookup + SLA RAG + supervisor-gated refund in one turn), automatic `deps` tenant forwarding, and live `⏱` latency measurement. |
| **[`company_helpdesk_router/`](./company_helpdesk_router)** | `it` · `hr` | Clean separation of IT (VPN, laptops, Okta) and HR (PTO, benefits, expense policy) instructions and context histories behind one front-desk router. |

## Quick Start

```bash
uv sync
export OPENAI_API_KEY="sk-..."
export PYDANTIC_AI_NO_BANNER=1

uv run company_helpdesk_router/agent.py
uv run northstar_tracking_and_claims/agent.py
```

---

## Author

**Sima Banijamali** — Product Leader focused on agentic SaaS and 0 → 1 AI products.

- **LinkedIn:** [linkedin.com/in/simaban](https://www.linkedin.com/in/simaban/)
- **Portfolio:** [simabani.lovable.app](https://simabani.lovable.app/)
- **GitHub:** [@simabani](https://github.com/simabani)
