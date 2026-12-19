---
name: token-chart
description: Opens a chart of how a Claude Code session or subagent spent its tokens and cost, in the browser. Use when the user wants to see a session's or subagent's token usage.
argument-hint: "[session or subagent]"
---

The argument says which session or subagent to chart, in the user's own words: `$ARGUMENTS`.
When it is empty, the target is the current session, `${CLAUDE_SESSION_ID}`.

## Find the target

Resolve the argument to one `.jsonl` under `${CLAUDE_CONFIG_DIR:-~/.claude}/projects/`, in whatever way the argument calls for.
The layout there:

- A session is `<project>/<session id>.jsonl`, where `<project>` is the session's working directory with every non-alphanumeric character replaced by `-`.
- A session's subagents are under `<project>/<session id>/subagents/`, workflow ones under `subagents/workflows/<run id>/`.
- A subagent is `agent-<agent id>.jsonl`, beside `agent-<agent id>.meta.json`, whose `description` is the task it was given.

When more than one file fits the argument, ask the user which one.

## Open the chart

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/skills/token-chart/scripts/embed.py" "<session id or .jsonl path>"
```

The script embeds the `.jsonl`, its `.meta.json` and its folder of subagents into a copy of the chart, and prints the copy's path.

Open that path in the default browser with the platform's command: `open` on macOS, `start ""` on Windows, `xdg-open` on Linux.
Done when the browser opens it: reply with which session or subagent it charted, and the path.
