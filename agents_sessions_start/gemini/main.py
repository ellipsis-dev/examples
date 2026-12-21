from uuid import uuid4

import ellipsis as el

client = el.Ellipsis()
config = el.AgentConfig(
    ellipsis=el.AgentIdentity(name=f"reset-tests-{uuid4().hex[:8]}"),
    session=el.SessionConfig(
        harness=el.AntigravityConfig(type="antigravity", model="gemini-flash"),
        prompt="Suggest three test cases for a 15-minute password reset link.",
        permissions=el.PermissionsConfig(
            github=[], ellipsis=[], internet=el.InternetAccess.NONE
        ),
        budget=el.BudgetConfig(session=1),
        conversation=el.SessionConversationConfig(interactive=False),
    ),
)

agent = client.agents.create(config).agent
print(agent.id, agent.url)

session = client.agents.start(agent.id).session
print(session.url)
