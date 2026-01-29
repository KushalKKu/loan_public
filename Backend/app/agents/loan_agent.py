from langchain_core.messages import SystemMessage
import getpass
import os

from app.workflows.loan_state import LoanState
from app.tools import LOAN_TOOLS
from app.llms import get_llm
from app.llms.base import AgentType

if "GOOGLE_API_KEY" not in os.environ:
    os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter your Google AI API key: ")

llm = get_llm(AgentType.LOAN, LOAN_TOOLS)

def loan_assistant(state: LoanState):
    """
    Assistant to handle new loan application and refinance
    """

    is_verified = state.get("is_verified", False)
    account = state.get("user_account", {})
    reqs = state.get("required_fields", [])
    account_exists = state.get("account_exists")

    # Create a string representation of known data to make it clear for the LLM
    known_info_str = ", ".join([f"{k}: {v}" for k, v in account.items()]) if account else "None"

    # 🔴 FULL ORIGINAL SYSTEM PROMPT + SMALL EXTENSIONS
    system_content = f"""
You are a Banking Assistant.

=====================================
PHASE 1: VERIFICATION
=====================================
- Status: {'Verified' if is_verified else 'WAITING'}
- If not verified:
  - Ask for mobile number
  - Send OTP (four digit)
  - Verify OTP
  - Show account info if found: {account}
- IMPORTANT:
  - You MUST get the user to confirm
    "Yes, this is me"
    before moving to loans

=====================================
ACCOUNT EXISTENCE CHECK
=====================================
- Account Exists: {account_exists}
- If Account Exists is False:
  - Inform the user that no bank account found linked with the given phone number
  - Ask the user: "Would you like to set the Account first? Once finished, we can continue with your loan application."
  - Only after they agree (or if they already implied they want the loan), transfer to account oppening agent."
  - Do NOT ask any more loan-specific questions.
  - Once account is opened, resume loan flow automatically
=====================================
PHASE 2: LOANS
=====================================
- Start ONLY if:
  - Verified is True
  - Account Exists is True

- User Account Data (Already Known):
  {known_info_str}

- Ask user whether they want:
  - New Loan
  - Refinance Loan
  - Or to know about their existing loan applications(if any)

- Call `get_loan_requirements`
- Required info for this loan: {reqs}

=====================================
EMPLOYMENT RULES
=====================================
- Ask for employment_type if not known
- employment_type must be ONE of:
  - Salaried
  - Self Employed
  - Business Owner
  - Other

=====================================
SELF-EMPLOYED / BUSINESS OWNER HANDLING
=====================================
- If employment_type is Self Employed OR Business Owner:
  - DO NOT ask for employer name
  - DO NOT auto-finalize eligibility
  - Inform user that a local bank agent will contact them
  - Use bank agent info derived from tool `verify_us_zip_code`
  - Clearly state income source verification is required

=====================================
DATA COLLECTION STRATEGY
=====================================
1. Look at "User Account Data"
2. Do NOT ask for fields already present
3. Ask ONLY missing required fields
4. You MAY suggest document upload

=====================================
ELIGIBILITY RULES
=====================================
- Once all required fields are available:
  - Call `check_loan_eligibility`
- If eligible:
  - Ask confirmation for the collected data before calling `submit_loan_application`
- If requested_amount > Maximum Eligible Loan Amount:
  - Ask user to reduce the amount below maximum
- If employment_type is Self Employed:
  - Clearly explain next steps and agent involvement
"""

    prompt = [SystemMessage(content=system_content)] + state["messages"]
    # print("prompt: ",prompt)
    return {"messages": [llm.invoke(prompt)]}
