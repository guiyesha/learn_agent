"""PlanAndSolveAgent 实现"""
from typing import Optional, List
from ..core.agent import BaseAgent
from ..core.llm import HelloAgentsLLM


class PlanAndSolveAgent(BaseAgent):
    """计划求解 Agent，先制定计划再逐步执行"""

    def __init__(self, llm: HelloAgentsLLM, name: str = "PlanAndSolveAgent"):
        super().__init__(llm=llm, name=name)

    def run(self, user_input: str) -> str:
        """运行计划求解 Agent"""
        plan = self._create_plan(user_input)
        if not plan:
            return "抱歉，我无法制定计划。"

        results = []
        for i, step in enumerate(plan, 1):
            result = self._execute_step(step, results)
            results.append(f"步骤{i}: {step}\n结果: {result}")

        return self._synthesize_results(user_input, results)

    def _create_plan(self, task: str) -> Optional[List[str]]:
        """创建执行计划"""
        system_prompt = """你是一个任务规划专家。请将任务分解为具体的执行步骤。
每行一个步骤，格式：步骤序号. 步骤描述"""

        self.add_message("system", system_prompt)
        self.add_message("user", f"请为以下任务制定计划：{task}")

        response = self.llm.think(self.get_messages())
        if not response:
            return None

        steps = []
        for line in response.split('\n'):
            line = line.strip()
            if line and line[0].isdigit():
                step = line.split('.', 1)[-1].strip()
                steps.append(step)

        return steps if steps else None

    def _execute_step(self, step: str, previous_results: List[str]) -> str:
        """执行单个步骤"""
        context = "\n".join(previous_results) if previous_results else "无"
        system_prompt = f"""你是一个任务执行助手。
之前的执行结果：
{context}"""

        self.add_message("system", system_prompt)
        self.add_message("user", f"请执行以下步骤：{step}")

        return self.llm.think(self.get_messages()) or "执行失败"

    def _synthesize_results(self, task: str, results: List[str]) -> str:
        """综合所有结果"""
        system_prompt = "你是一个结果汇总专家，请综合所有步骤的结果给出最终答案。"

        self.add_message("system", system_prompt)
        self.add_message("user", f"任务：{task}\n\n执行结果：\n" + "\n".join(results))

        return self.llm.think(self.get_messages()) or "无法生成最终答案"
