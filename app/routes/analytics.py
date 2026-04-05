from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..services.finance_service import FinanceService
from ..auth import get_current_role
from ..dependencies import get_db

router = APIRouter()

@router.get("/summary")
def get_summary(db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role not in ["analyst", "admin"]:
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    income = FinanceService.get_total_income(db)
    expenses = FinanceService.get_total_expenses(db)
    balance = FinanceService.get_balance(db)
    return {"success": True, "data": {"total_income": income, "total_expenses": expenses, "balance": balance}}

@router.get("/summary/category")
def get_category_breakdown(db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role not in ["analyst", "admin"]:
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    breakdown = FinanceService.get_category_breakdown(db)
    return {"success": True, "data": breakdown}

@router.get("/summary/monthly")
def get_monthly_summary(db: Session = Depends(get_db), role: str = Depends(get_current_role)):
    if role not in ["analyst", "admin"]:
        raise HTTPException(status_code=403, detail="You do not have permission to perform this action")
    summary = FinanceService.get_monthly_summary(db)
    return {"success": True, "data": summary}