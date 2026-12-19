# Claude Session Token Chart

Charts how a Claude Code session and its subagents spent tokens and cost, as a stacked bar chart in the browser.

## Usage

### Standalone HTML

Open [https://nowsprinting.github.io/claude-session-token-chart/](https://nowsprinting.github.io/claude-session-token-chart/) in a browser, or download [skills/token-chart/assets/index.html](skills/token-chart/assets/index.html) and open it.
Then drag and drop a session's .jsonl file under `~/.claude/projects/` and the folder of the same name onto the page.

### Claude Code plugin

Install the plugin:

```
/plugin marketplace add nowsprinting/claude-session-token-chart
/plugin install session-token-chart@nowsprinting-claude-session-token-chart
```

Open the chart of the current session in the default browser:

```
/token-chart
```

Open the chart of a specific session or subagent:

```
/token-chart <description of a session or subagent>
```

## Chart specification

### Segment height

- Default: the number of tokens
- Turn on "Show estimated cost (USD)": the number of tokens multiplied by the model's unit price (USD)

### Bar unit

- Default: a bar ends at each user prompt and each time the agent returns `TEXT`; each subagent has its own bars
- Turn on "Split into API requests": one bar per API request, or one bar per iteration when the request has several iterations (e.g., when the advisor runs)

In both modes the bars are in chronological order, except that a subagent's bars are grouped at the subagent's start time.

The gray lines under the bars show the span of each subagent (upper line) and each turn (lower line).
Hover over a bar or a line to see its summary.

## Tips

- `input_tokens` is usually negligible but grows when the advisor runs, so most visible `input_tokens` come from the advisor.
- With "Split into API requests", a bar that shrinks as a whole in the middle of one agent means compaction ran.
- With "Split into API requests", a bar of about the same height whose `cache_read_input_tokens` turns into `cache_creation_input_tokens` in the middle of one agent means the prompt cache was lost.

## Notes

- The unit price of each model is copied from the official [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) page as of 2026-12-17; update `PRICE` in the HTML when prices change.
- The cost also includes 2x for fast mode and 1.1x for `inference_geo: "us"`, which are not yet verified.
- The chart's colors are inspired by [https://www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500](https://www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500).
