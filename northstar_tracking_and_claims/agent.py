from dataclasses import dataclass, field
import time
from pydantic_ai import Agent, RunContext
from pydantic_ai_harness import SubAgent, SubAgents


class NorthstarDB:
    def __init__(self):
        self.shipments = {
            'SHP-4821': {
                'tenant_id': 'medsupply',
                'status': 'Delayed 6h at Frankfurt hub — cold-chain intact at 4°C',
                'value': 1200.0,
            },
            'SHP-4899': {
                'tenant_id': 'medsupply',
                'status': 'Delivered — 1 outer carton dented',
                'value': 80.0,
            },
        }
        self.sla_docs = [
            {'id': 'SLA-01', 'text': 'Cold-chain delays over 4 hours earn a 15% freight credit if 2°C–8°C held.'},
            {'id': 'REF-01', 'text': 'Carton damage refunds <= $50 are instant; > $50 require supervisor approval.'},
        ]


@dataclass
class TenantSession:
    tenant_id: str
    company_name: str
    db: NorthstarDB = field(default_factory=NorthstarDB)


# --- Specialist 1: Tracking & SLA Team ---
tracking_agent = Agent(
    'openai:gpt-4o-mini',
    deps_type=TenantSession,
    name='tracking_specialist',
    description='Looks up live shipment status and answers SLA delay policy questions with doc citations.',
    instructions=(
        'You are Northstar Tracking & SLA Specialist. '
        'Use `get_shipment_status` and `search_sla_docs`. Always cite doc IDs like [SLA-01].'
    ),
)


@tracking_agent.tool
def get_shipment_status(ctx: RunContext[TenantSession], shipment_id: str) -> str:
    """Look up shipment status for the authenticated tenant."""
    sid = shipment_id.strip().upper()
    print(f'    ↳ [tracking_specialist tool] get_shipment_status({sid!r})')
    rec = ctx.deps.db.shipments.get(sid)
    if not rec or rec['tenant_id'] != ctx.deps.tenant_id:
        return f'Not found for {ctx.deps.company_name}.'
    return f"{rec['status']} (Value: ${rec['value']:.2f})"


@tracking_agent.tool
def search_sla_docs(ctx: RunContext[TenantSession], query: str) -> list[dict]:
    """Search SLA & policy docs by words in query."""
    words = [w.strip('?.,!') for w in query.lower().split() if len(w) >= 3]
    print(f'    ↳ [tracking_specialist tool] search_sla_docs({query!r})')
    return [d for d in ctx.deps.db.sla_docs if any(w in d['text'].lower() for w in words)]


# --- Specialist 2: Claims & Refunds Team ---
claims_agent = Agent(
    'openai:gpt-4o-mini',
    deps_type=TenantSession,
    name='claims_specialist',
    description='Handles damage claims, freight credit payouts, and processes refunds.',
    instructions=(
        'You are Northstar Claims & Refunds Specialist. '
        'Use `issue_refund` when asked for a refund and report the exact approval outcome.'
    ),
)


@claims_agent.tool
def issue_refund(ctx: RunContext[TenantSession], shipment_id: str, amount: float, reason: str) -> str:
    """Issue a refund (auto-approved <= $50; asks human supervisor > $50)."""
    sid = shipment_id.strip().upper()
    print(f'    ↳ [claims_specialist tool] issue_refund({sid!r}, ${amount:.2f})')
    rec = ctx.deps.db.shipments.get(sid)
    if not rec or rec['tenant_id'] != ctx.deps.tenant_id:
        return f'Rejected: {sid} not owned by {ctx.deps.company_name}.'
    if amount <= 50.0:
        return f'AUTO_APPROVED: ${amount:.2f} credited for {sid}.'
    ans = input(f'      🚨 [Supervisor Gate] Approve ${amount:.2f} refund on {sid} ({reason})? (y/n): ').strip().lower()
    return f'HUMAN_APPROVED: ${amount:.2f} credited.' if ans == 'y' else 'HUMAN_DENIED: Escalated to manual review.'


# --- Front-Desk Router ---
front_desk = Agent(
    'openai:gpt-4o-mini',
    deps_type=TenantSession,
    instructions=(
        'You are the Northstar Logistics Front Desk for B2B support. '
        'Delegate tracking/SLA questions to `tracking_specialist` and refund/claim actions to `claims_specialist`. '
        'If a customer asks a compound question spanning BOTH tracking and refunds, call BOTH specialists before replying!'
    ),
    capabilities=[
        SubAgents([SubAgent(tracking_agent), SubAgent(claims_agent)])
    ],
)

session = TenantSession(tenant_id='medsupply', company_name='MedSupply Co.')
print('=== Northstar Logistics — Lab 3: Multi-Agent Router (Tracking + Claims) ===')
print('Logged in as: MedSupply Co. (SHP-4821, SHP-4899). Type "quit" to exit.\n')

history = []
while True:
    msg = input('\nCustomer (MedSupply): ').strip()
    if not msg:
        continue
    if msg.lower() == 'quit':
        break

    t0 = time.perf_counter()
    result = front_desk.run_sync(msg, deps=session, message_history=history)
    elapsed = time.perf_counter() - t0
    history = result.all_messages()

    print(f'\n  Front Desk (⏱ {elapsed:.1f}s): {result.output}')
