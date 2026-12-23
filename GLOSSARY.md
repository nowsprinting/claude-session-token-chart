# Claude Session Token Chart

A stacked bar chart of how a Claude Code session and its subagents spent tokens and cost.

## Language

### Session

**Main conversation**:
The part of a session that is not a subagent.
_Avoid_: Main agent, main thread, main session

**Subagent**:
An assistant the main conversation starts for a task, with its own requests and token usage.
_Avoid_: Sub-agent, agent, sidechain

**Prompt**:
What the user types to start a turn.
_Avoid_: User prompt, user message

**Turn**:
One complete response from Claude, from a prompt until Claude finishes responding, together with the subagents started during it.
A subagent belongs to the turn that started it even when it finishes after the next prompt.
_Avoid_: Using "turn" for one request (the Agent SDK's `maxTurns` sense)

**Request**:
One request to the model and its response, which reports the tokens it used.
_Avoid_: API request, API call, step, response

**Iteration**:
One entry of a request's `usage.iterations`, present when the request ran more than one model, such as the advisor.

**Text**:
What Claude shows the user in a response: its `text` content blocks.
_Avoid_: Reply, answer, assistant message, response text

**Stretch**:
The consecutive requests of the main conversation or of one subagent that end with a request showing text; a prompt also starts a new stretch.
The default unit of a bar.
A thinking block does not end a stretch: a transcript usually stores it empty, so a progress update cannot be told apart from reasoning.
_Avoid_: Segment, step

### Token usage

**Token usage**:
The number of tokens a request reports, counted per token kind.
_Avoid_: Token consumption, spend

**Estimated cost**:
Token usage multiplied by the model's unit price, in USD; an estimate, not the billed amount.
_Avoid_: Cost, price, spend

**Base input tokens**:
Input tokens neither read from nor written to the prompt cache (`input_tokens`).
_Avoid_: Input tokens (ambiguous with the total input)

**Cache read tokens**:
Input tokens retrieved from the prompt cache (`cache_read_input_tokens`).
_Avoid_: Cache hit tokens, cached tokens

**5-minute cache write tokens**:
Input tokens written to the prompt cache with a 5-minute TTL (`cache_creation_input_tokens`, 5m).
_Avoid_: Cache creation tokens

**1-hour cache write tokens**:
Input tokens written to the prompt cache with a 1-hour TTL (`cache_creation_input_tokens`, 1h).
_Avoid_: Cache creation tokens

**Output tokens**:
Tokens the model generated (`output_tokens`).

### Chart

**Bar**:
One stretch, or with **Split into requests** on, one request or one iteration.

**Segment**:
One colored part of a bar, showing one token kind.
_Avoid_: Using "segment" for a whole bar

**Subagent line**:
The upper gray line under the bars, spanning the consecutive bars of one subagent.
_Avoid_: Span

**Turn line**:
The lower gray line under the bars, spanning the consecutive bars of one turn.
_Avoid_: Span

**Summary**:
The details shown when hovering over or focusing a bar, a subagent line, or a turn line.
_Avoid_: Tooltip, tip
