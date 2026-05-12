"""HelloAgents 使用示例"""
from hello_agents.core.llm import HelloAgentsLLM
from hello_agents.agents.simple_agent import SimpleAgent
from hello_agents.tools.registry import ToolRegistry
from hello_agents.tools.builtin.calculator import Calculator
from hello_agents.tools.builtin.search import SearchTool


def main():
    # 1. 创建 LLM 客户端
    try:
        llm = HelloAgentsLLM()
    except ValueError as e:
        print(f"初始化失败: {e}")
        return

    # 2. 使用 SimpleAgent
    print("\n=== SimpleAgent 示例 ===")
    simple_agent = SimpleAgent(llm)
    response = simple_agent.run("你好，请介绍一下你自己。")
    print(f"回答: {response}")

    # 3. 注册工具
    print("\n=== 工具注册示例 ===")
    registry = ToolRegistry()
    calculator = Calculator()
    search = SearchTool()
    registry.register_tool(calculator.name, calculator.description, calculator)
    registry.register_tool(search.name, search.description, search)
    print(registry.get_available_tools())

    # 4. 使用工具链
    print("\n=== 工具链示例 ===")
    from hello_agents.tools.chain import ToolChain
    chain = ToolChain()
    chain.add_step(lambda x: x * 2)
    chain.add_step(lambda x: x + 10)
    result = chain.execute(5)
    print(f"5 * 2 + 10 = {result}")


if __name__ == "__main__":
    main()
