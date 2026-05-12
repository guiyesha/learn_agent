"""ReActAgent 实现"""
import re
from typing import Optional, Dict, Any
from ..core.agent import BaseAgent
from ..core.llm import HelloAgentsLLM
from ..tools.registry import ToolRegistry


class ReActAgent(BaseAgent):
    """ReAct Agent，交替进行思考和行动"""

    def __init__(
        self,
        llm: HelloAgentsLLM,
        tool_registry: ToolRegistry,
        name: str = "ReActAgent"
    ):
        super().__init__(llm=llm, name=name)
        self.tool_registry = tool_registry

    def run(self, user_input: str, max_iterations: int = 5) -> str:
        """运行 ReAct Agent"""
        system_prompt = self._build_system_prompt()
        self.add_message("system", system_prompt)
        self.add_message("user", user_input)

        for i in range(max_iterations):
            response = self.llm.think(self.get_messages())
            if not response:
                return "抱歉，我无法处理这个请求。"

            thought, action = self._parse_output(response)

            if action:
                tool_name, tool_input = self._parse_action(action)
                if tool_name and tool_name in self.tool_registry.tools:
                    tool_func = self.tool_registry.get_tool(tool_name)
                    tool_result = tool_func(tool_input)
                    self.add_message("assistant", f"Thought: {thought}\nAction: {action}")
                    self.add_message("tool", f"Observation: {tool_result}")
                else:
                    self.add_message("assistant", response)
                    return response
            else:
                self.add_message("assistant", response)
                return response

        return "达到最大迭代次数，停止运行。"

    def _build_system_prompt(self) -> str:
        """构建系统提示词"""
        tools_desc = self.tool_registry.get_available_tools()
        return f"""你是一个智能助手，可以使用以下工具：

{tools}

请按照以下格式思考和行动：
Thought: 我需要做什么
Action: 工具名[输入]

如果不需要使用工具，请直接回答问题。"""

    def _parse_output(self, text: str):
        """解析 LLM 输出"""
        thought_match = re.search(r"Thought:\s*(.*?)(?=\nAction:|$)", text, re.DOTALL)
        action_match = re.search(r"Action:\s*(.*?)$", text, re.DOTALL)
        thought = thought_match.group(1).strip() if thought_match else None
        action = action_match.group(1).strip() if action_match else None
        return thought, action

    def _parse_action(self, action_text: str):
        """解析 Action 字符串"""
        match = re.match(r"(\w+)\[(.*)\]", action_text, re.DOTALL)
        if match:
            return match.group(1), match.group(2)
        return None, None
