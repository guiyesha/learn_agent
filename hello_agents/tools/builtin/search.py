"""搜索工具"""
from ..base import BaseTool


class SearchTool(BaseTool):
    """搜索工具（示例实现）"""

    def __init__(self):
        super().__init__(
            name="search",
            description="搜索信息"
        )

    def execute(self, query: str) -> str:
        """执行搜索"""
        # 这里可以接入实际的搜索 API
        return f"搜索结果: 关于 '{query}' 的信息"
