from pydantic_ai import Agent
from pydantic_ai_harness import SubAgent, SubAgents

it_agent = Agent(
    'openai:gpt-4o-mini',
    name='it',
    description='Handles laptops, VPN, Wi-Fi, passwords, and IT tickets.',
    instructions='You are Enterprise IT support. Be concise and practical.',
)

hr_agent = Agent(
    'openai:gpt-4o-mini',
    name='hr',
    description='Handles PTO, payroll, benefits, and travel expense policy.',
    instructions='You are Enterprise HR support. Be warm and accurate.',
)

front_desk = Agent(
    'openai:gpt-4o-mini',
    instructions=(
        'You are the Employee IT & HR HelpDesk front desk. '
        'Delegate the employee question to either the `it` or `hr` specialist, '
        'then reply clearly with their answer.'
    ),
    capabilities=[SubAgents([SubAgent(it_agent), SubAgent(hr_agent)])],
)

result = front_desk.run_sync('My VPN keeps dropping every 10 minutes.')
print(result.output)
