# llms/google_llm.py
from langchain_google_genai import ChatGoogleGenerativeAI
from app.llms.base import AgentType

def get_google_llm(agent_type: AgentType, tools):
    if agent_type == AgentType.LOAN:
        return ChatGoogleGenerativeAI(
            model="gemini-3-flash-preview",
            temperature=1.0,
            max_tokens=None,
            timeout=None,
            max_retries=2,
        ).bind_tools(tools)

    if agent_type == AgentType.ACCOUNT:
        return ChatGoogleGenerativeAI(
            model="gemini-3-flash-preview",
            temperature=0.7,
            max_tokens=500,
            timeout=None,
            max_retries=2,
        ).bind_tools(tools)

    raise ValueError(f"Unsupported agent type: {agent_type}")
