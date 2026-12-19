---
name: token-chart
description: Opens a Claude Code session's token and cost chart in the browser. Use when the user wants to see how a session spent its tokens.
argument-hint: "[session id or .jsonl path]"
---

The target session is `$ARGUMENTS`; when that is empty, it is the current session, `${CLAUDE_SESSION_ID}`.

Run, with the target in place of `<session>`:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/token-chart/scripts/embed.py" "<session>"
```

The script writes a copy of the chart with the session and its subagents embedded, opens it with `open`, and prints its path.
Done when it exits 0: reply with the printed path.
On `session not found`, tell the user the id matched no `.jsonl` under `~/.claude/projects`.
