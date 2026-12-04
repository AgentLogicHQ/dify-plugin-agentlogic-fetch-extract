# AgentLogic Fetch + Extract — Dify Tool Plugin

Fetch web pages cleaned to readable markdown, and extract structured
JSON from pages (title, description, heading outline, content text,
links, contact signals, parsed JSON-LD, word count, language), inside
Dify apps and workflows.

The hosted API normally speaks x402 (USDC micropayments on Base),
which a Dify tool cannot pay per call. This plugin authenticates with
an **AgentLogic API key** instead: calls are metered against the key's
monthly quota and bypass the per-call payment.

## Tools

- **Fetch Page as Markdown** (`fetch`): one parameter, the page URL.
  Returns the API's JSON answer plus the cleaned markdown as a text
  message.
- **Extract Page Structure** (`extract`): one parameter, the page
  URL. Returns the structured extraction as JSON.

## Credentials

In the provider settings, enter:

- **AgentLogic API Key** (required): your key, starts with `al1_`.
  Keys are issued per buyer with a monthly call quota.
- **API Base URL** (optional): defaults to
  `https://fetch-extract-api.agentlogic.workers.dev`. Change only for
  a self-hosted deployment.

Credential validation checks the API's free `/health` route; it does
not consume quota. An invalid key is refused with 401 on the first
tool call.

## Notes

- Only public http/https pages can be fetched; the API refuses
  private, loopback and link-local targets.
- The plugin is a thin wrapper under the MIT license; the paid
  endpoints remain AgentLogic's own service, metered by your key.
