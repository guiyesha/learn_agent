"""计算工具"""
from ..base import BaseTool


class Calculator(BaseTool):
    """计算器工具"""

    def __init__(self):
        super().__init__(
            name="calculator",
            description="计算数学表达式，支持基本运算符"
        )

    def execute(self, input_data: str) -> str:
        """执行计算"""
        try:
            result = eval(input_data)
            return str(result)
        except Exception as e:
            return f"计算错误: {e}"
