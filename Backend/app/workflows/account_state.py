# Backend\app\workflows\account_state.py
 
from typing import Optional, TypedDict, Annotated, Dict, Any, List
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class AccountState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]

    intent: Optional[str]  # open_account | check_status
    account_type: Optional[str]
    collected_data: Dict[str, Any]
    phone: Optional[str]

    otp_verified: bool
    confirmed: bool
    has_active_application: bool

    # 🔑 routing hint
    next_step: Optional[str]
    done: bool

    referred_from: Optional[str]
