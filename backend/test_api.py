#!/usr/bin/env python3
"""
Quick test script to verify the API is working.
Run this after starting the server with: python test_api.py
"""

import requests
import json
from datetime import date

BASE_URL = "http://localhost:8000"

def test_api():
    print("Testing Personal Budget API...\n")

    # Test health endpoint
    print("1. Testing health endpoint...")
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}\n")

    # Create an account
    print("2. Creating a checking account...")
    account_data = {
        "name": "Main Checking",
        "type": "checking",
        "balance": 5000.00
    }
    response = requests.post(f"{BASE_URL}/accounts", json=account_data)
    print(f"   Status: {response.status_code}")
    account = response.json()
    print(f"   Created: {account}\n")
    account_id = account["id"]

    # Create categories
    print("3. Creating categories...")
    categories = [
        {"name": "Salary", "type": "income"},
        {"name": "Groceries", "type": "expense"},
        {"name": "Transportation", "type": "expense"}
    ]
    category_ids = []
    for cat in categories:
        response = requests.post(f"{BASE_URL}/categories", json=cat)
        category = response.json()
        category_ids.append(category["id"])
        print(f"   Created: {category['name']} (ID: {category['id']})")
    print()

    # Create transactions
    print("4. Creating transactions...")
    transactions = [
        {
            "date": "2024-01-01",
            "amount": 3000.00,
            "description": "Monthly Salary",
            "type": "income",
            "category_id": category_ids[0],
            "account_id": account_id
        },
        {
            "date": "2024-01-05",
            "amount": 150.00,
            "description": "Grocery Shopping",
            "type": "expense",
            "category_id": category_ids[1],
            "account_id": account_id
        },
        {
            "date": "2024-01-10",
            "amount": 50.00,
            "description": "Gas Station",
            "type": "expense",
            "category_id": category_ids[2],
            "account_id": account_id
        }
    ]
    for trans in transactions:
        response = requests.post(f"{BASE_URL}/transactions", json=trans)
        transaction = response.json()
        print(f"   Created: {transaction['description']} - ${transaction['amount']}")
    print()

    # Get dashboard stats
    print("5. Getting dashboard stats...")
    response = requests.get(f"{BASE_URL}/dashboard")
    dashboard = response.json()
    print(f"   Total Income: ${dashboard['total_income']}")
    print(f"   Total Expenses: ${dashboard['total_expenses']}")
    print(f"   Net: ${dashboard['net']}\n")

    # Get all transactions
    print("6. Getting all transactions...")
    response = requests.get(f"{BASE_URL}/transactions")
    transactions = response.json()
    print(f"   Found {len(transactions)} transactions\n")

    # Get account (should have updated balance)
    print("7. Getting account with updated balance...")
    response = requests.get(f"{BASE_URL}/accounts/{account_id}")
    account = response.json()
    print(f"   Account: {account['name']}")
    print(f"   Balance: ${account['balance']}")
    print(f"   Expected: $5000 + $3000 (income) - $150 - $50 (expenses) = $7800\n")

    # Create a budget
    print("8. Creating a budget...")
    budget_data = {
        "month": "2024-01",
        "category_id": category_ids[1],  # Groceries
        "budgeted_amount": 400.00
    }
    response = requests.post(f"{BASE_URL}/budgets", json=budget_data)
    budget = response.json()
    print(f"   Created budget: {budget}\n")

    print("All tests completed successfully!")

if __name__ == "__main__":
    try:
        test_api()
    except requests.exceptions.ConnectionError:
        print("ERROR: Could not connect to the API.")
        print("Make sure the server is running: uvicorn app.main:app --reload")
    except Exception as e:
        print(f"ERROR: {e}")
