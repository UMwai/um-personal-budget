#!/usr/bin/env python3
"""
Quick Spending Analyzer - See where your money goes
Just drop your bank CSV exports and run this script.

Usage:
    python analyze_spending.py transactions.csv
    python analyze_spending.py *.csv  # Multiple files
"""

import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

# Auto-categorization rules (customize these!)
CATEGORY_RULES = {
    # Groceries
    "grocery": ["whole foods", "trader joe", "safeway", "kroger", "walmart", "costco",
                "target", "aldi", "publix", "heb", "wegmans", "sprouts"],

    # Restaurants & Food
    "dining": ["restaurant", "cafe", "coffee", "starbucks", "mcdonald", "chipotle",
               "uber eats", "doordash", "grubhub", "postmates"],

    # Transportation
    "transport": ["uber", "lyft", "gas", "shell", "chevron", "exxon", "parking",
                  "transit", "bart", "metro", "toll"],

    # Housing
    "housing": ["rent", "mortgage", "hoa", "property"],

    # Utilities
    "utilities": ["electric", "gas", "water", "internet", "comcast", "att", "verizon",
                  "t-mobile", "pg&e", "utility"],

    # Subscriptions
    "subscriptions": ["netflix", "spotify", "hulu", "disney+", "apple", "amazon prime",
                      "youtube", "hbo", "adobe", "dropbox", "icloud"],

    # Shopping
    "shopping": ["amazon", "ebay", "etsy", "best buy", "apple store", "nordstrom"],

    # Health
    "health": ["pharmacy", "cvs", "walgreens", "doctor", "medical", "dental", "hospital",
               "insurance", "gym", "fitness"],

    # Income
    "income": ["payroll", "direct dep", "salary", "deposit", "venmo", "zelle"],

    # Transfers (ignore these)
    "transfer": ["transfer", "xfer", "payment from", "payment to"],
}


def categorize(description: str) -> str:
    """Auto-categorize a transaction based on description."""
    desc_lower = description.lower()
    for category, keywords in CATEGORY_RULES.items():
        for keyword in keywords:
            if keyword in desc_lower:
                return category
    return "other"


def parse_amount(amount_str: str) -> float:
    """Parse amount string to float, handling various formats."""
    # Remove currency symbols, commas, spaces
    cleaned = amount_str.replace("$", "").replace(",", "").replace(" ", "").strip()
    # Handle parentheses for negative (accounting format)
    if cleaned.startswith("(") and cleaned.endswith(")"):
        cleaned = "-" + cleaned[1:-1]
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def load_transactions(filepath: Path) -> list[dict]:
    """Load transactions from CSV. Tries to auto-detect format."""
    transactions = []

    with open(filepath, "r", encoding="utf-8-sig") as f:
        # Try to detect delimiter and headers
        sample = f.read(2048)
        f.seek(0)

        # Detect delimiter
        delimiter = "," if sample.count(",") > sample.count("\t") else "\t"

        reader = csv.DictReader(f, delimiter=delimiter)
        headers = [h.lower().strip() for h in reader.fieldnames or []]

        # Map common header variations
        date_col = next((h for h in headers if "date" in h), None)
        desc_col = next((h for h in headers if any(x in h for x in ["desc", "memo", "merchant", "name"])), None)
        amount_col = next((h for h in headers if "amount" in h), None)
        debit_col = next((h for h in headers if "debit" in h), None)
        credit_col = next((h for h in headers if "credit" in h), None)

        for row in reader:
            # Normalize keys to lowercase
            row = {k.lower().strip(): v for k, v in row.items()}

            # Get description
            desc = row.get(desc_col, "") if desc_col else list(row.values())[1] if len(row) > 1 else ""

            # Get amount (handle single amount or separate debit/credit columns)
            if amount_col and row.get(amount_col):
                amount = parse_amount(row[amount_col])
            elif debit_col or credit_col:
                debit = parse_amount(row.get(debit_col, "0") or "0")
                credit = parse_amount(row.get(credit_col, "0") or "0")
                amount = credit - debit  # Positive = income, negative = expense
            else:
                # Try to find a number in the row
                for v in row.values():
                    try:
                        amount = parse_amount(str(v))
                        if amount != 0:
                            break
                    except:
                        continue
                else:
                    amount = 0

            # Get date
            date_str = row.get(date_col, "") if date_col else list(row.values())[0]

            transactions.append({
                "date": date_str,
                "description": desc,
                "amount": amount,
                "category": categorize(desc),
                "source": filepath.name,
            })

    return transactions


def analyze(transactions: list[dict]) -> None:
    """Analyze and print spending breakdown."""

    # Separate income and expenses
    expenses = defaultdict(float)
    income = defaultdict(float)

    for t in transactions:
        cat = t["category"]
        amt = t["amount"]

        if cat == "transfer":
            continue  # Skip transfers

        if amt < 0:  # Expense
            expenses[cat] += abs(amt)
        else:  # Income
            income[cat] += amt

    total_expenses = sum(expenses.values())
    total_income = sum(income.values())

    # Print results
    print("\n" + "=" * 60)
    print("💰 SPENDING ANALYSIS")
    print("=" * 60)

    print(f"\n📊 Total Transactions: {len(transactions)}")
    print(f"💵 Total Income:   ${total_income:,.2f}")
    print(f"💸 Total Expenses: ${total_expenses:,.2f}")
    print(f"📈 Net:            ${total_income - total_expenses:,.2f}")

    print("\n" + "-" * 60)
    print("WHERE YOUR MONEY GOES (Expenses by Category)")
    print("-" * 60)

    # Sort by amount descending
    sorted_expenses = sorted(expenses.items(), key=lambda x: x[1], reverse=True)

    for category, amount in sorted_expenses:
        pct = (amount / total_expenses * 100) if total_expenses > 0 else 0
        bar = "█" * int(pct / 2)
        print(f"{category:15} ${amount:>10,.2f}  ({pct:5.1f}%)  {bar}")

    if income:
        print("\n" + "-" * 60)
        print("INCOME SOURCES")
        print("-" * 60)
        sorted_income = sorted(income.items(), key=lambda x: x[1], reverse=True)
        for category, amount in sorted_income:
            print(f"{category:15} ${amount:>10,.2f}")

    # Top expenses detail
    print("\n" + "-" * 60)
    print("TOP 20 INDIVIDUAL EXPENSES")
    print("-" * 60)

    expense_txns = [t for t in transactions if t["amount"] < 0 and t["category"] != "transfer"]
    expense_txns.sort(key=lambda x: x["amount"])  # Most negative first

    for t in expense_txns[:20]:
        desc = t["description"][:40]
        print(f"${abs(t['amount']):>10,.2f}  {t['category']:12}  {desc}")

    print("\n" + "=" * 60)


def main():
    if len(sys.argv) < 2:
        print("Usage: python analyze_spending.py <transactions.csv> [more.csv ...]")
        print("\nExport transactions from your bank as CSV and run this script.")
        print("It will auto-categorize and show you where your money goes.")
        sys.exit(1)

    all_transactions = []

    for filepath in sys.argv[1:]:
        path = Path(filepath)
        if path.exists() and path.suffix.lower() == ".csv":
            print(f"Loading {path.name}...")
            txns = load_transactions(path)
            all_transactions.extend(txns)
            print(f"  Found {len(txns)} transactions")
        else:
            print(f"Skipping {filepath} (not found or not CSV)")

    if all_transactions:
        analyze(all_transactions)
    else:
        print("No transactions found!")


if __name__ == "__main__":
    main()
