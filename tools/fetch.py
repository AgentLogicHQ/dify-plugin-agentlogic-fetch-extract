from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._call import call_api


class FetchTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        url = tool_parameters.get("url", "")
        result = call_api(self.runtime.credentials, "/fetch", url)
        yield self.create_json_message(result)
        if result.get("markdown"):
            yield self.create_text_message(result["markdown"])
