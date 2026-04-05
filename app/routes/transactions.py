from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas
from ..services.finance_service import FinanceService
from ..auth import get_current_role
from ..dependencies import get_db
from typing import Optional
from datetime import datetime

router = APIRouter()

@router.post("/transactions", status_code=201)
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    created_transaction = FinanceService.create_transaction(db, transaction)
    return {"success": True, "data": created_transaction, "message": "Transaction created successfully"}

@router.get("/transactions/")
def get_transactions(
    type: Optional[schemas.TransactionType] = None,
    category: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    limit: int = 10,
    offset: int = 0,
    db: Session = Depends(get_db),
    role: str = Depends(get_current_role)
):
    max_limit = 100
    if limit > max_limit:
        limit = max_limit
    if start_date and end_date and start_date > end_date:
        raise HTTPException(status_code=400, detail="start_date must be before or equal to end_date")
    transactions = FinanceService.get_transactions(db, type, category, start_date, end_date, limit, offset)
    return {"success": True, "data": transactions}

@router.get("/transactions/{transaction_id}")
def get_transaction(transaction_id: int, db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    transaction = FinanceService.get_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"success": True, "data": transaction}

@router.put("/transactions/{transaction_id}")
def update_transaction(transaction_id: int, transaction_update: schemas.TransactionUpdate, db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    updated_transaction = FinanceService.update_transaction(db, transaction_id, transaction_update)
    if not updated_transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"success": True, "data": updated_transaction, "message": "Transaction updated successfully"}

@router.delete("/transactions/{transaction_id}")
def delete_transaction(transaction_id: int, db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    success = FinanceService.delete_transaction(db, transaction_id)
    if not success:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return {"success": True, "message": "Transaction deleted successfully"}