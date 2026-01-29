# llms/__init__.py
from app.llms.base import AgentType
from app.core.config import DEFAULT_LLM_PROVIDER
from app.llms.google_llm import get_google_llm
from app.llms.openai_llm import get_openai_llm

def get_llm(agent_type: AgentType, tools):
    if DEFAULT_LLM_PROVIDER == "google":
        return get_google_llm(agent_type, tools)

    if DEFAULT_LLM_PROVIDER == "openai":
        return get_openai_llm(agent_type, tools)

    raise ValueError(f"Unsupported LLM provider: {DEFAULT_LLM_PROVIDER}")
