# llms/base.py
from enum import Enum

class AgentType(str, Enum):
    LOAN = "loan"
    ACCOUNT = "account"