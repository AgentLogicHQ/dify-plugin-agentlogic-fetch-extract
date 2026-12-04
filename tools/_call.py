"""Shared call helper for the AgentLogic Fetch + Extract tools.

The hosted API normally speaks x402 per-call payment, which a Dify
tool cannot perform; calls here carry the provider's AgentLogic API
key instead and are metered against the key's monthly quota (the
API's key-gated path)."""

import requests

from provider.agentlogic import base_url


def call_api(credentials: dict, route: str, url: str) -> dict:
    api_key = credentials.get("agentlogic_api_key")
    response = requests.get(
        f"{base_url(credentials)}{route}",
        params={"url": url},
        headers={"X-API-Key": api_key or ""},
        timeout=60,
    )
    if response.status_code == 401:
        raise ValueError("The AgentLogic API key was refused (invalid, revoked or expired).")
    if response.status_code == 429:
        raise ValueError("The AgentLogic API key has reached its monthly quota.")
    response.raise_for_status()
    return response.json()
