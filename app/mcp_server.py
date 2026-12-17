from fastmcp import FastMCP
from app.database import SessionLocal
from app import crud, schemas

mcp = FastMCP("Expense Manager MCP")

@mcp.tool()
def add_expense(title: str, amount: float, category: str = "General") -> dict:
    """Add a new expense record to the database."""
    with SessionLocal() as db:
        exp = crud.create_expense(
            db, schemas.ExpenseCreate(title=title, amount=amount, category=category)
        )
        return {"id": exp.id, "title": exp.title, "amount": exp.amount, "category": exp.category}

@mcp.tool()
def list_expenses(category: str | None = None) -> list[dict]:
    """List all expenses, optionally filtered by category (e.g., Food, Travel, Bills)."""
    with SessionLocal() as db:
        items = crud.get_expenses(db, category=category)
        return [
            {"id": e.id, "title": e.title, "amount": e.amount, "category": e.category}
            for e in items
        ]

@mcp.tool()
def edit_expense(
    expense_id: int,
    title: str | None = None,
    amount: float | None = None,
    category: str | None = None,
) -> dict:
    """Update an existing expense by its ID."""
    with SessionLocal() as db:
        updated = crud.update_expense(
            db, expense_id, schemas.ExpenseUpdate(title=title, amount=amount, category=category)
        )
        if not updated:
            return {"error": f"Expense with id {expense_id} not found"}
        return {"id": updated.id, "title": updated.title, "amount": updated.amount, "category": updated.category}

@mcp.tool()
def remove_expense(expense_id: int) -> dict:
    """Delete an expense by its ID."""
    with SessionLocal() as db:
        deleted = crud.delete_expense(db, expense_id)
        if not deleted:
            return {"error": f"Expense with id {expense_id} not found"}
        return {"status": "deleted", "id": expense_id}