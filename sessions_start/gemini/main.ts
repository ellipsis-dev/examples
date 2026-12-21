import { Ellipsis, Harness, InternetAccess } from '@ellipsis-dev/sdk';

const client = new Ellipsis();
const handle = await client.sessions.run({
  harness: { type: Harness.Antigravity, model: 'gemini-flash' },
  prompt: 'Mask email addresses in logs. Show your code and run two tests.',
  permissions: { github: [], ellipsis: [], internet: InternetAccess.None },
  budget: { session: 1 },
  conversation: { interactive: false },
});

console.log(handle.session.url);
for await (const record of handle.stream()) {
  if (record.eventName === 'ellipsis.agent.message') {
    console.log(record.body?.stringValue);
  }
}

const { error } = handle.session;
if (error) throw new Error(error.detail ?? error.reason);
