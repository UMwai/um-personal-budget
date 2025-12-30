from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session
from typing import List
import csv
import io
from datetime import datetime
from app import models
from app.database import get_db

router = APIRouter(prefix="/import", tags=["import"])

@router.post("/csv")
async def import_csv(
    file: UploadFile = File(...),
    account_id: int = None,
    db: Session = Depends(get_db)
):
    """
    Import transactions from CSV.
    Expected CSV format: date,amount,description,category,type
    Date format: YYYY-MM-DD
    Type: income/expense/transfer
    """
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="File must be a CSV")

    if not account_id:
        raise HTTPException(status_code=400, detail="account_id is required")

    # Verify account exists
    account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    contents = await file.read()
    csv_reader = csv.DictReader(io.StringIO(contents.decode('utf-8')))

    imported_count = 0
    errors = []

    for row_num, row in enumerate(csv_reader, start=2):
        try:
            # Parse date
            trans_date = datetime.strptime(row['date'], '%Y-%m-%d').date()

            # Parse amount
            amount = float(row['amount'])

            # Get or create category
            category = None
            if row.get('category'):
                category = db.query(models.Category).filter(
                    models.Category.name == row['category']
                ).first()
                if not category:
                    # Create new category
                    category_type = models.CategoryType.EXPENSE
                    if row.get('type', '').lower() == 'income':
                        category_type = models.CategoryType.INCOME

                    category = models.Category(
                        name=row['category'],
                        type=category_type
                    )
                    db.add(category)
                    db.flush()

            # Parse transaction type
            trans_type = models.TransactionType.EXPENSE
            if row.get('type', '').lower() == 'income':
                trans_type = models.TransactionType.INCOME
            elif row.get('type', '').lower() == 'transfer':
                trans_type = models.TransactionType.TRANSFER

            # Create transaction
            transaction = models.Transaction(
                date=trans_date,
                amount=amount,
                description=row.get('description', ''),
                type=trans_type,
                category_id=category.id if category else None,
                account_id=account_id
            )
            db.add(transaction)

            # Update account balance
            if trans_type == models.TransactionType.INCOME:
                account.balance += amount
            elif trans_type == models.TransactionType.EXPENSE:
                account.balance -= amount

            imported_count += 1

        except Exception as e:
            errors.append(f"Row {row_num}: {str(e)}")

    db.commit()

    return {
        "imported": imported_count,
        "errors": errors
    }
