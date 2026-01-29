# Backend\app\tools\account.py

from langchain_core.tools import tool
from typing import Dict, List

from app.mock.data import MOCK_USER_DB
from app.db.models import get_active_account_app, get_application_by_user, save_application

@tool
def transfer_back_to_loan_assistant(reason: str):
    """
    Call this tool if the user wants to cancel account opening, 
    or they mention they already have a bank account, 
    or they want to go back to the loan application process.
    """
    return f"Transferring back to Loan Assistant. Reason: {reason}"

@tool
def submit_account_opening(phone: str, details: dict) -> dict:
    """
    Submits a new bank account opening request.
    Args:
        phone: Phone number of the applicant.
        details: Dictionary containing required user information.
    Returns:
        A dictionary containing details of account creation application.
    """

    try:
        ref_id = save_application(phone=phone, details=details)
        return f"Account opening application submitted successfully. REF: sub_ac{ref_id:07d}"
    except Exception as e:
        return f"DATABASE ERROR: {str(e)}"
    
@tool
def get_user_account_requests(phone: str) -> dict:
    """
    Fetches all account opening applications details submitted by the user based on phone.

    Args:
        phone (str): Unique identifier of the user whose account opening applications
                       need to be retrieved.

    Returns:
        dict:
            status (str): "success" if application are found,
                          "not_found" if no application exist,
                          "error" if a database error occurs.
            application (list, optional): List of application records. Each record contains:
                - application_id (int): Unique application identifier
                - details (str): Applicant details
                - status (str): Current application status
                - submission_date (str): Timestamp of submission
    """
    try:
        applications = get_application_by_user(phone)

        if not applications:
            return {
                "status": "not_found",
                "message": "No account opening applications found for this user."
            }

        return {
            "status": "success",
            "loans": applications
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
    
@tool
def get_account_requirements(account_type: str) -> List[str]:
    """Returns required fields for a 'savings' or 'salary' account opening applications."""
    base_fields = [
        "full_name",
        "date_of_birth",
        "employment_type",
        "zip_code",
        "email",
        "phone"
    ]

    if "salary" in account_type.lower():
        return base_fields + ["employer_name"]

    return base_fields

@tool
def check_phone_allocation(phone: str) -> Dict:
    """
    Checks whether the given phone number is already linked to an existing active bank account.

    Args:
        phone (str): Phone number of the user.

    Returns:
        dict:
            status (str)
            customer (dict, optional)
    """

    user = MOCK_USER_DB.get(phone)

    if user:
        return {
            "status": "allocated",
            "customer": user
        }

    return {
        "status": "not_allocated"
    }

@tool
def check_active_application_status(phone: str) -> dict:
    """
    Checks if the phone number has any currently active account opening applications. 
    """
    try:
        active_apps = get_active_account_app(phone)

        if not active_apps:
            return {
                "has_active": False,
                "message": "No active applications found. Safe to proceed."
            }

        return {
            "has_active": True,
            "message": "An active application is already in progress.",
            "existing_application": active_apps[0]
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}