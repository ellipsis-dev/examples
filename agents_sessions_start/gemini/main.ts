import * as el from '@ellipsis-dev/sdk';

const client = new el.Ellipsis();
const { agent } = await client.agents.create({
  ellipsis: {
    kind: el.AgentKind.Agent,
    name: `reset-tests-${crypto.randomUUID().slice(0, 8)}`,
  },
  session: {
    harness: { type: el.Harness.Antigravity, model: 'gemini-flash' },
    prompt: 'Suggest three test cases for a 15-minute password reset link.',
    permissions: { github: [], ellipsis: [], internet: el.InternetAccess.None },
    budget: { session: 1 },
    conversation: { interactive: false },
  },
});
console.log(agent.id, agent.url);

const { session } = await client.agents.start(agent.id);
console.log(session.url);
