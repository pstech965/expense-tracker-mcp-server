from sqlalchemy.orm import Session
from app.models import Expense
from app.schemas import ExpenseCreate, ExpenseUpdate

def create_expense(db: Session, data: ExpenseCreate) -> Expense:
    expense = Expense(**data.model_dump())
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

def get_expenses(db: Session, category: str | None = None) -> list[Expense]:
    query = db.query(Expense)
    if category:
        query = query.filter(Expense.category.ilike(category))
    return query.order_by(Expense.id.desc()).all()

def update_expense(db: Session, expense_id: int, data: ExpenseUpdate) -> Expense | None:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        return None
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(expense, key, value)
    db.commit()
    db.refresh(expense)
    return expense

def delete_expense(db: Session, expense_id: int) -> bool:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        return False
    db.delete(expense)
    db.commit()
    return True