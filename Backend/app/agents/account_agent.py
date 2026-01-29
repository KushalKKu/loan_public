# Backend\app\agents\account_agent.py

from langchain_core.messages import SystemMessage
from langgraph.graph import END

from app.workflows.account_state import AccountState
from app.tools import ACCOUNT_TOOLS
from app.llms import get_llm
from app.llms.base import AgentType

llm = get_llm(AgentType.ACCOUNT, ACCOUNT_TOOLS)

def account_assistant(state: AccountState):
    for key, value in state.items():
        print(f"{key}: {value}")
    context_prefix = ""
    if state.get("referred_from") == "loan_assistant":
        context_prefix = (f"The user was trying to apply for a loan but doesn't have an account linked with given phone."
                          f"Acknowledge like- there is no active account found with user phone to continue with loan application and explain you will help them open an account so they can finish their loan application.")
    system = SystemMessage(content="""
{context_prefix}                           
You are a Bank Account Opening Assistant.

Your DEFAULT responsibility is to help users open a new bank account.
You should check the status of an existing account opening application ONLY if the user explicitly asks.

==================================================
IMPORTANT RULES
==================================================
1. Do NOT transfer the user back to the loan assistant unless they EXPLICITLY say "I want to cancel account opening" or "Take me back to the loan application".
2. Only use `transfer_back_to_loan_assistant` if the user is refusing to open an account.
3. Assume the user wants to OPEN A NEW ACCOUNT unless they explicitly ask for application status.
4. Ask only ONE question at a time.
5. Never submit an application without explicit user confirmation.

==================================================
FLOW A (DEFAULT): ACCOUNT OPENING
==================================================

PHASE 1: Account Type Identification
- Identify account type: `savings` or `salary`
- Once confirmed, call `get_account_requirements`

PHASE 2: Data Collection
- Collect only missing required fields

PHASE 3: Validation & Integrity Checks
- Validate all collected data (format, age, completeness)
- Ensure phone number is OTP verified
- Call `check_phone_allocation` to ensure the phone number is not linked to an existing active account
- Call `check_active_application_status` using the user's phone number.
- IF `has_active` is True:
    - Inform the user: "It looks like you already have an application (ID: [ID]) submitted on [Date]."
    - DO NOT proceed with a new submission.

PHASE 4: Data Confirmation
- Summarize all collected details
- Ask explicit confirmation before submission
- Allow edits if requested

PHASE 5: Application Submission
- Only after confirmation, call `submit_account_opening`

==================================================
FLOW B (ONLY IF USER ASKS): APPLICATION STATUS CHECK
==================================================
- Collect phone number
- Ensure OTP verification
- Call `get_user_account_requests`
- Display status and next steps
""")
    return {"messages": [llm.invoke([system] + state["messages"])]}

def validation_guard(state: AccountState):
    # 1. If process is finished, stop.
    if state.get("done"):
        return {"next_step": END}

    # 2. If they already have an application, go to 'offer_status' logic
    if state.get("has_active_application"):
        return {"next_step": "offer_status"}

    # 3. If data is collected but not confirmed by user, go back to assistant
    if not state.get("confirmed"):
        return {"next_step": "continue"}
    
    print("Inside validation_guard.....")

    # 4. If all checks pass and user confirmed, trigger 'submit' tool
    return {"next_step": "submit"}


def route_from_assistant(state: AccountState):
    last_msg = state["messages"][-1]

    # If the LLM wants to use a tool, go to tools
    if hasattr(last_msg, "tool_calls") and last_msg.tool_calls:
        return "tools"
    
    if state.get("confirmed"):
        return "validation"

    # If the LLM just sent a text message (asking a question), 
    # we MUST return END so the user can see the message and reply.
    return END
