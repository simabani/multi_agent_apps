# Northstar Logistics — Multi-Agent Tracking & Claims Orchestrator

An interactive multi-agent B2B logistics assistant built with **Pydantic AI** and **`pydantic-ai-harness` (`SubAgents`)**, demonstrating:

- **Front-Desk Router (`front_desk`):** Triages single-domain and compound cross-domain customer turns across specialists.
- **Forwarded Backend Context (`deps`):** `TenantSession` (`tenant_id`, `company_name`, `db`) is forwarded automatically in Python from the parent run to child sub-agents while keeping each specialist's chat history isolated.
- **`tracking_specialist`:** Live shipment status (`get_shipment_status`) + cited SLA policy RAG (`search_sla_docs`).
- **`claims_specialist`:** Tier-2 instant credits (`<= $50`) and Tier-3 Human-in-the-Loop supervisor approval prompts (`> $50`).
- **Live Turn Timer (`⏱`):** Measures multi-agent hop latency directly in the CLI to evaluate the single-agent vs. multi-agent trade-off.

## Quick Run

```bash
uv sync
export OPENAI_API_KEY="sk-..."
export PYDANTIC_AI_NO_BANNER=1
uv run multi_agent_apps/northstar_tracking_and_claims/agent.py
# or from inside the repo root:
uv run northstar_tracking_and_claims/agent.py
```

---

## Author

**Sima Banijamali** — Product Leader focused on agentic SaaS and 0 → 1 AI products.

- **LinkedIn:** [linkedin.com/in/simaban](https://www.linkedin.com/in/simaban/)
- **Portfolio:** [simabani.lovable.app](https://simabani.lovable.app/)
- **GitHub:** [@simabani](https://github.com/simabani)
