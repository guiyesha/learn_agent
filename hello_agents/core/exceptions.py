"""异常体系"""


class HelloAgentsError(Exception):
    """基础异常类"""
    pass


class LLMError(HelloAgentsError):
    """LLM 调用异常"""
    pass


class ToolError(HelloAgentsError):
    """工具执行异常"""
    pass


class ConfigError(HelloAgentsError):
    """配置异常"""
    pass


class AgentError(HelloAgentsError):
    """Agent 运行异常"""
    pass
