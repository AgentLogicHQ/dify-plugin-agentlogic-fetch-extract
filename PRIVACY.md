# Privacy Policy

This plugin is a thin client for the AgentLogic Fetch + Extract API.

- When a tool runs, the plugin sends the page URL you provided and
  your AgentLogic API key to the Fetch + Extract API (default base
  URL: https://fetch-extract-api.agentlogic.workers.dev, or the base
  URL you configured in the provider credentials).
- The API fetches the requested public page and returns its content
  or extracted structure to your Dify instance.
- The plugin itself stores nothing. The API meters calls against your
  API key's monthly quota (a per-key call count for the current UTC
  month) and does not retain fetched page content after responding.
- No data is sent anywhere else. No analytics, no tracking.
