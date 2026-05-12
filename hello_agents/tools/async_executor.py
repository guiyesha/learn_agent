"""异步工具执行器"""
import asyncio
from typing import List, Any, Callable, Coroutine


class AsyncExecutor:
    """异步执行器，并行执行多个工具"""

    def __init__(self):
        self.tasks: List[Coroutine] = []

    def add_task(self, coro: Coroutine):
        """添加异步任务"""
        self.tasks.append(coro)

    async def execute_all(self) -> List[Any]:
        """并行执行所有任务"""
        if not self.tasks:
            return []
        return await asyncio.gather(*self.tasks)

    def run_all(self) -> List[Any]:
        """运行所有任务（同步接口）"""
        return asyncio.run(self.execute_all())
