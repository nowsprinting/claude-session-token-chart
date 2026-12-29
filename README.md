# Claude Session Token Chart

Charts how a Claude Code session and its subagents spent tokens and cost, as a stacked bar chart in the browser.

![](images/token-chart.png)

## Usage

Use the standalone HTML to view a session without installing anything, or the plugin to open the chart from within Claude Code.

### Standalone HTML

Open [nowsprinting.github.io/claude-session-token-chart/](https://nowsprinting.github.io/claude-session-token-chart/) in a browser, or download [index.html](skills/token-chart/assets/index.html) and open it.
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
- Turn on **Show estimated cost (USD)**: the number of tokens multiplied by the model's unit price (USD)

![](images/token-chart-cost.png)

### Bar unit

- Default: a bar ends at each prompt and each time Claude shows text; each subagent has its own bars
- Turn on **Split into requests**: one bar per request, or one bar per iteration when the request has several iterations (e.g., when the advisor runs)

![](images/token-chart-request.png)

In both modes the bars are in chronological order, except that a subagent's bars are grouped at the subagent's start time.

The gray lines under the bars show the span of each subagent (upper line) and each turn (lower line).
Hover over a bar or a line to see its summary.

![](images/summary-lines.png)

## Reading the chart

### Compaction

With **Split into requests** on, a bar that shrinks as a whole in the middle of the main conversation or of one subagent means compaction ran.

![](images/compaction.png)

### Prompt cache expired

With **Split into requests** on, a bar of about the same height as its neighbors whose cache read tokens turn into cache write tokens means the prompt cache expired.

![](images/advisor-and-cache-expired.png)

### Advisor

Base input tokens are usually negligible but grow when the advisor runs, so most visible base input tokens come from the advisor.

## Notes

- The unit price of each model is copied from the official [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) page as of 2026-12-23; update `PRICE` in the HTML when prices change.
- The cost also includes 2x for fast mode and 1.1x for `inference_geo: "us"`, which are not yet verified.
- The chart's colors are inspired by [www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500](https://www.docswell.com/s/UnityJapan/ZR8RM3-2026-11-16-234500).
