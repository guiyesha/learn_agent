"""工具基类"""
from abc import ABC, abstractmethod
from typing import Any


class BaseTool(ABC):
    """工具基类，所有工具必须继承此类"""

    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description

    @abstractmethod
    def execute(self, input_data: Any) -> Any:
        """执行工具"""
        pass

    def __call__(self, input_data: Any) -> Any:
        """允许工具像函数一样被调用"""
        return self.execute(input_data)
