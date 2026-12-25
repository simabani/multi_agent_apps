# Multi-Agents Company Help Desk

A lightweight multi-agent company help desk built with **[Pydantic AI](https://pydantic.dev/docs/ai/overview/)** and **`pydantic-ai-harness` (`SubAgents`)**.

## Architecture

A **Front-Desk Router** agent receives employee questions and delegates them to specialized sub-agents—each running in its own isolated context and message history:

```text
Employee Question
       │
       ▼
 Front-Desk Agent (Router)
   ├──▶ IT Specialist (`it`)  — Laptops, VPN, Wi-Fi, passwords, IT tickets
   └──▶ HR Specialist (`hr`)  — PTO, payroll, benefits, travel expense policy
```

## Prerequisites

- Python `>= 3.12`
- [`uv`](https://docs.astral.sh/uv/) package manager
- An OpenAI API key (`OPENAI_API_KEY`) — or swap `'openai:gpt-4o-mini'` for any provider supported by Pydantic AI (Anthropic, Google Gemini, etc.)

## Quick Start

1. **Install dependencies:**
   ```bash
   uv sync
   ```

2. **Set your API key:**
   ```bash
   export OPENAI_API_KEY="sk-..."
   ```

3. **Run the multi-agent help desk:**
   ```bash
   uv run agent.py
   ```

---

## Author

**Sima Banijamali** — Product Leader focused on agentic SaaS and 0 → 1 AI products.

- **LinkedIn:** [linkedin.com/in/simaban](https://www.linkedin.com/in/simaban/)
- **Portfolio:** [simabani.lovable.app](https://simabani.lovable.app/)
- **GitHub:** [@simabani](https://github.com/simabani)
