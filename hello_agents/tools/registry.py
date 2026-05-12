"""工具注册机制"""
from typing import Dict, Any, Callable


class ToolRegistry:
    """工具注册表，管理所有可用工具"""

    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}

    def register_tool(self, name: str, description: str, func: Callable):
        """注册工具"""
        if name in self.tools:
            print(f"警告: 工具 '{name}' 已存在，将被覆盖。")
        self.tools[name] = {"description": description, "func": func}
        print(f"工具 '{name}' 已注册。")

    def get_tool(self, name: str) -> Callable:
        """获取工具函数"""
        return self.tools.get(name, {}).get("func")

    def get_available_tools(self) -> str:
        """获取所有可用工具的描述"""
        return "\n".join([
            f"- {name}: {info['description']}"
            for name, info in self.tools.items()
        ])
