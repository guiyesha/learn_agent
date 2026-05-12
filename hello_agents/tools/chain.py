"""工具链管理系统"""
from typing import List, Any, Callable


class ToolChain:
    """工具链，按顺序执行多个工具"""

    def __init__(self):
        self.steps: List[Callable] = []

    def add_step(self, func: Callable):
        """添加步骤"""
        self.steps.append(func)
        return self

    def execute(self, initial_input: Any) -> Any:
        """执行工具链"""
        result = initial_input
        for step in self.steps:
            result = step(result)
        return result

    def __rshift__(self, other: Callable) -> "ToolChain":
        """支持 >> 操作符"""
        self.add_step(other)
        return self
