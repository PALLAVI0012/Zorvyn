from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from .. import models, schemas
from typing import Optional, List, Dict, Any
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class FinanceService:
    @staticmethod
    def create_transaction(db: Session, transaction: schemas.TransactionCreate) -> models.Transaction:
        db_transaction = models.Transaction(**transaction.model_dump())
        db.add(db_transaction)
        db.commit()
        db.refresh(db_transaction)
        logger.info(f"Created transaction {db_transaction.id}")
        return db_transaction

    @staticmethod
    def get_transactions(
        db: Session,
        type: Optional[schemas.TransactionType] = None,
        category: Optional[str] = None,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None,
        limit: int = 10,
        offset: int = 0
    ) -> List[models.Transaction]:
        query = db.query(models.Transaction)
        if type:
            query = query.filter(models.Transaction.type == type)
        if category:
            query = query.filter(func.lower(models.Transaction.category) == func.lower(category))
        if start_date:
            query = query.filter(models.Transaction.date >= start_date)
        if end_date:
            query = query.filter(models.Transaction.date <= end_date)
        return query.offset(offset).limit(limit).all()

    @staticmethod
    def get_transaction(db: Session, transaction_id: int) -> Optional[models.Transaction]:
        transaction = db.query(models.Transaction).filter(models.Transaction.id == transaction_id).first()
        if not transaction:
            logger.warning(f"Transaction {transaction_id} not found")
        return transaction

    @staticmethod
    def update_transaction(db: Session, transaction_id: int, update_data: schemas.TransactionUpdate) -> Optional[models.Transaction]:
        transaction = FinanceService.get_transaction(db, transaction_id)
        if not transaction:
            logger.warning(f"Attempted to update non-existing transaction {transaction_id}")
            return None
        update_dict = update_data.model_dump(exclude_unset=True)
        for key, value in update_dict.items():
            setattr(transaction, key, value)
        db.commit()
        db.refresh(transaction)
        logger.info(f"Updated transaction {transaction_id}")
        return transaction

    @staticmethod
    def delete_transaction(db: Session, transaction_id: int) -> bool:
        transaction = FinanceService.get_transaction(db, transaction_id)
        if not transaction:
            logger.warning(f"Attempted to delete non-existing transaction {transaction_id}")
            return False
        db.delete(transaction)
        db.commit()
        logger.info(f"Deleted transaction {transaction_id}")
        return True

    @staticmethod
    def get_total_income(db: Session) -> float:
        result = db.query(func.sum(models.Transaction.amount)).filter(models.Transaction.type == schemas.TransactionType.income).scalar()
        return result or 0.0

    @staticmethod
    def get_total_expenses(db: Session) -> float:
        result = db.query(func.sum(models.Transaction.amount)).filter(models.Transaction.type == schemas.TransactionType.expense).scalar()
        return result or 0.0

    @staticmethod
    def get_balance(db: Session) -> float:
        return FinanceService.get_total_income(db) - FinanceService.get_total_expenses(db)

    @staticmethod
    def get_category_breakdown(db: Session) -> List[Dict[str, Any]]:
        result = db.query(
            models.Transaction.category,
            models.Transaction.type,
            func.sum(models.Transaction.amount).label('total')
        ).group_by(models.Transaction.category, models.Transaction.type).all()
        breakdown = {}
        for row in result:
            cat = row.category
            typ = row.type.value
            if cat not in breakdown:
                breakdown[cat] = {"income": 0.0, "expense": 0.0}
            breakdown[cat][typ] = row.total
        return [
            {
                "category": cat,
                "income": data["income"],
                "expense": data["expense"],
                "balance": data["income"] - data["expense"]
            }
            for cat, data in sorted(breakdown.items())
        ]

    @staticmethod
    def get_monthly_summary(db: Session) -> List[Dict[str, Any]]:
        result = db.query(
            extract('year', models.Transaction.date).label('year'),
            extract('month', models.Transaction.date).label('month'),
            models.Transaction.type,
            func.sum(models.Transaction.amount).label('total')
        ).group_by(
            extract('year', models.Transaction.date),
            extract('month', models.Transaction.date),
            models.Transaction.type
        ).order_by('year', 'month').all()
        monthly = {}
        for row in result:
            key = (int(row.year), int(row.month))
            typ = row.type.value
            if key not in monthly:
                monthly[key] = {"year": key[0], "month": key[1], "income": 0.0, "expense": 0.0}
            monthly[key][typ] = row.total
        summary = list(monthly.values())
        for item in summary:
            item["balance"] = item["income"] - item["expense"]
        return summary