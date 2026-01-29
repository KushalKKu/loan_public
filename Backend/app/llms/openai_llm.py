# llms/openai_llm.py
from langchain_openai import ChatOpenAI
from app.llms.base import AgentType
from app.core.config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL

def get_openai_llm(agent_type: AgentType, tools):
    if agent_type == AgentType.LOAN:
        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL,
        ).bind_tools(tools)

    if agent_type == AgentType.ACCOUNT:
        return ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.7,
            max_tokens=500,
            api_key=OPENROUTER_API_KEY,
            base_url=OPENROUTER_BASE_URL,
        ).bind_tools(tools)

    raise ValueError(f"Unsupported agent type: {agent_type}")
