from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from app import crud, models, schemas
from app.database import engine, get_db
from app.mcp_server import mcp

# Create PostgreSQL tables
models.Base.metadata.create_all(bind=engine)

# Create MCP ASGI app
mcp_app = mcp.http_app(path="/")

# Pass mcp_app.lifespan to FastAPI so MCP initializes cleanly
app = FastAPI(title="Expense Manager API + MCP", lifespan=mcp_app.lifespan)

# --- Standard REST Endpoints ---

@app.post("/expenses", response_model=schemas.ExpenseOut)
def create_expense(data: schemas.ExpenseCreate, db: Session = Depends(get_db)):
    return crud.create_expense(db, data)

@app.get("/expenses", response_model=list[schemas.ExpenseOut])
def read_expenses(category: str | None = None, db: Session = Depends(get_db)):
    return crud.get_expenses(db, category)

@app.patch("/expenses/{expense_id}", response_model=schemas.ExpenseOut)
def update_expense(expense_id: int, data: schemas.ExpenseUpdate, db: Session = Depends(get_db)):
    updated = crud.update_expense(db, expense_id, data)
    if not updated:
        raise HTTPException(status_code=404, detail="Expense not found")
    return updated

@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    if not crud.delete_expense(db, expense_id):
        raise HTTPException(status_code=404, detail="Expense not found")
    return {"deleted": True}

# --- Mount MCP Server ---
app.mount("/mcp", mcp_app)