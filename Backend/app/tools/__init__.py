# Backend\app\tools\__init__.py
 
from app.tools.account import check_active_application_status, get_account_requirements, get_user_account_requests, submit_account_opening, transfer_back_to_loan_assistant, check_phone_allocation
from app.tools.zip import get_agent_info, verify_us_zip_code
from app.tools.otp import send_otp, verify_otp_and_fetch_account
from app.tools.loan import get_loan_requirements, check_loan_eligibility, submit_loan_application, get_user_loan_requests

LOAN_TOOLS = [
    send_otp,
    verify_otp_and_fetch_account,
    get_loan_requirements,
    check_loan_eligibility,
    submit_loan_application,
    get_agent_info,
    verify_us_zip_code,
    get_user_loan_requests
]

ACCOUNT_TOOLS = [
    send_otp,
    verify_otp_and_fetch_account,
    submit_account_opening, 
    transfer_back_to_loan_assistant,
    get_account_requirements,
    check_phone_allocation,
    check_active_application_status
]