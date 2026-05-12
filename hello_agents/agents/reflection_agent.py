"""ReflectionAgent 实现"""
from typing import Optional
from ..core.agent import BaseAgent
from ..core.llm import HelloAgentsLLM


class ReflectionAgent(BaseAgent):
    """反思 Agent，会对自己的回答进行反思和改进"""

    def __init__(self, llm: HelloAgentsLLM, name: str = "ReflectionAgent"):
        super().__init__(llm=llm, name=name)

    def run(self, user_input: str, reflections: int = 2) -> str:
        """运行反思 Agent"""
        system_prompt = """你是一个智能助手。请先回答问题，然后反思自己的答案是否准确完整。
格式：
Answer: 你的回答
Reflection: 你的反思"""

        self.add_message("system", system_prompt)
        self.add_message("user", user_input)

        response = self.llm.think(self.get_messages())
        if not response:
            return "抱歉，我无法回答这个问题。"

        for i in range(reflections):
            self.add_message("assistant", response)
            self.add_message("user", "请根据你的反思改进回答。")
            response = self.llm.think(self.get_messages())
            if not response:
                break

        self.add_message("assistant", response)
        return response
