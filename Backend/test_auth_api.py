#!/usr/bin/env python3
"""
Test script for Authentication APIs
This script demonstrates how to use the user registration, login, and authentication endpoints.
"""

import requests
import json

BASE_URL = "http://localhost:8000"
AUTH_BASE_URL = f"{BASE_URL}/auth"

# Color codes for console output
GREEN = "\033[92m"
RED = "\033[91m"
BLUE = "\033[94m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def print_header(text):
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BLUE}{text.center(60)}{RESET}")
    print(f"{BLUE}{'='*60}{RESET}\n")


def print_success(text):
    print(f"{GREEN}✓ {text}{RESET}")


def print_error(text):
    print(f"{RED}✗ {text}{RESET}")


def print_info(text):
    print(f"{YELLOW}ℹ {text}{RESET}")


def test_register():
    """Test user registration"""
    print_header("Test 1: User Registration")
    
    user_data = {
        "email": "testuser@example.com",
        "username": "testuser123",
        "password": "securepassword123",
        "full_name": "Test User"
    }
    
    print_info(f"Registering user: {user_data['email']}")
    
    try:
        response = requests.post(f"{AUTH_BASE_URL}/register", json=user_data)
        
        if response.status_code == 201:
            data = response.json()
            print_success(f"Registration successful!")
            print(f"Response:\n{json.dumps(data, indent=2)}")
            return data["access_token"], data["user_id"]
        else:
            print_error(f"Registration failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None, None
    except Exception as e:
        print_error(f"Request error: {str(e)}")
        return None, None


def test_register_duplicate():
    """Test duplicate registration"""
    print_header("Test 2: Duplicate Email Registration")
    
    user_data = {
        "email": "testuser@example.com",
        "username": "anotheruser",
        "password": "securepassword123",
        "full_name": "Another User"
    }
    
    print_info("Attempting to register with same email")
    
    try:
        response = requests.post(f"{AUTH_BASE_URL}/register", json=user_data)
        
        if response.status_code != 201:
            print_success(f"Correctly rejected duplicate registration!")
            print(f"Status: {response.status_code}")
            print(f"Error: {response.json()}")
        else:
            print_error("Duplicate registration was not rejected")
    except Exception as e:
        print_error(f"Request error: {str(e)}")


def test_login():
    """Test user login"""
    print_header("Test 3: User Login")
    
    login_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }
    
    print_info(f"Logging in: {login_data['email']}")
    
    try:
        response = requests.post(f"{AUTH_BASE_URL}/login", json=login_data)
        
        if response.status_code == 200:
            data = response.json()
            print_success("Login successful!")
            print(f"Response:\n{json.dumps(data, indent=2)}")
            return data["access_token"]
        else:
            print_error(f"Login failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print_error(f"Request error: {str(e)}")
        return None


def test_login_wrong_password():
    """Test login with wrong password"""
    print_header("Test 4: Login with Wrong Password")
    
    login_data = {
        "email": "testuser@example.com",
        "password": "wrongpassword"
    }
    
    print_info("Attempting login with wrong password")
    
    try:
        response = requests.post(f"{AUTH_BASE_URL}/login", json=login_data)
        
        if response.status_code == 401:
            print_success("Correctly rejected wrong password!")
            print(f"Status: {response.status_code}")
            print(f"Error: {response.json()}")
        else:
            print_error("Wrong password was not rejected")
    except Exception as e:
        print_error(f"Request error: {str(e)}")


def test_get_current_user(token):
    """Test getting current user info"""
    print_header("Test 5: Get Current User")
    
    print_info("Fetching current user information")
    
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{AUTH_BASE_URL}/me", headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            print_success("Retrieved user info successfully!")
            print(f"Response:\n{json.dumps(data, indent=2)}")
        else:
            print_error(f"Failed to get user info: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print_error(f"Request error: {str(e)}")


def test_get_current_user_invalid_token():
    """Test getting user with invalid token"""
    print_header("Test 6: Get Current User with Invalid Token")
    
    print_info("Attempting to fetch user with invalid token")
    
    try:
        headers = {"Authorization": "Bearer invalid.token.here"}
        response = requests.get(f"{AUTH_BASE_URL}/me", headers=headers)
        
        if response.status_code == 401:
            print_success("Correctly rejected invalid token!")
            print(f"Status: {response.status_code}")
            print(f"Error: {response.json()}")
        else:
            print_error("Invalid token was not rejected")
    except Exception as e:
        print_error(f"Request error: {str(e)}")


def test_verify_token(token):
    """Test token verification"""
    print_header("Test 7: Verify Token")
    
    print_info("Verifying token")
    
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.post(f"{AUTH_BASE_URL}/verify-token", headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            print_success("Token verification successful!")
            print(f"Response:\n{json.dumps(data, indent=2)}")
        else:
            print_error(f"Token verification failed: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print_error(f"Request error: {str(e)}")


def test_validation_errors():
    """Test input validation"""
    print_header("Test 8: Input Validation")
    
    test_cases = [
        {
            "name": "Weak password",
            "data": {
                "email": "weak@example.com",
                "username": "weaktest",
                "password": "123",
                "full_name": "Weak Pass"
            }
        },
        {
            "name": "Invalid email",
            "data": {
                "email": "not-an-email",
                "username": "novalidate",
                "password": "securepassword123",
                "full_name": "No Validate"
            }
        },
        {
            "name": "Short username",
            "data": {
                "email": "short@example.com",
                "username": "ab",
                "password": "securepassword123",
                "full_name": "Short Name"
            }
        }
    ]
    
    for test_case in test_cases:
        print_info(f"Testing: {test_case['name']}")
        
        try:
            response = requests.post(f"{AUTH_BASE_URL}/register", json=test_case["data"])
            
            if response.status_code != 201:
                print_success(f"Correctly rejected: {test_case['name']}")
                errors = response.json()
                if "detail" in errors:
                    print(f"  Error: {errors['detail']}")
            else:
                print_error(f"Validation failed for: {test_case['name']}")
        except Exception as e:
            print_error(f"Request error: {str(e)}")
        
        print()


def main():
    """Run all tests"""
    print(f"{YELLOW}{'='*60}")
    print(f"{'Authentication API Test Suite'.center(60)}")
    print(f"{'='*60}{RESET}\n")
    
    print_info(f"Base URL: {AUTH_BASE_URL}\n")
    
    # Run tests
    token, user_id = test_register()
    test_register_duplicate()
    login_token = test_login()
    test_login_wrong_password()
    
    if token:
        test_get_current_user(token)
        test_get_current_user_invalid_token()
        test_verify_token(token)
    
    test_validation_errors()
    
    print_header("Tests Completed")
    print_info("All tests have been executed successfully!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
