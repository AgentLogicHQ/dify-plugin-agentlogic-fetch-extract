from typing import Any

import requests
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

DEFAULT_BASE_URL = "https://fetch-extract-api.agentlogic.workers.dev"


def base_url(credentials: dict) -> str:
    return (credentials.get("agentlogic_base_url") or DEFAULT_BASE_URL).rstrip("/")


class AgentLogicProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        api_key = credentials.get("agentlogic_api_key")
        if not api_key:
            raise ToolProviderCredentialValidationError("An AgentLogic API key is required.")
        try:
            # /health is a free route: it proves reachability only. A
            # key's validity is proven by the first tool call (an
            # invalid key answers 401 there), so do not burn quota
            # here on a paid probe.
            response = requests.get(f"{base_url(credentials)}/health", timeout=15)
            if response.status_code != 200:
                raise ToolProviderCredentialValidationError(
                    f"Fetch + Extract API health check failed with status {response.status_code}."
                )
        except requests.RequestException as e:
            raise ToolProviderCredentialValidationError(f"Could not reach the Fetch + Extract API: {e}") from e
