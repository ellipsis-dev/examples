import ellipsis as el

client = el.Ellipsis()
handle = client.sessions.run(
    harness=el.AntigravityConfig(type="antigravity", model="gemini-flash"),
    prompt="Mask email addresses in logs. Show your code and run two tests.",
    permissions=el.PermissionsConfig(
        github=[], ellipsis=[], internet=el.InternetAccess.NONE
    ),
    budget=el.RunBudget(session=1),
    conversation=el.SessionConversationConfig(interactive=False),
)

print(handle.session.url, flush=True)
for record in handle.stream():
    if record.event_name == "ellipsis.agent.message" and record.body:
        print(record.body.string_value, flush=True)

if error := handle.session.error:
    raise SystemExit(error.detail or error.reason)
