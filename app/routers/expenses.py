from fastapi import APIRouter, HTTPException, status
from typing import List
from datetime import datetime

from app.schemas.expense import ExpenseCreate, ExpenseUpdate, ExpenseResponse

router = APIRouter(prefix="/expenses", tags=["expenses"])

# In-memory storage (replace with database in production)
expenses_db: dict[int, dict] = {}
next_id = 1


@router.post("", response_model=ExpenseResponse, status_code=status.HTTP_201_CREATED)
async def create_expense(expense: ExpenseCreate):
    """Create a new expense"""
    global next_id

    expense_data = expense.model_dump()
    expense_data["id"] = next_id
    expense_data["created_at"] = datetime.now()
    expense_data["updated_at"] = None

    expenses_db[next_id] = expense_data
    next_id += 1

    return expense_data


@router.get("", response_model=List[ExpenseResponse])
async def get_expenses():
    """Get all expenses"""
    return list(expenses_db.values())


@router.get("/{expense_id}", response_model=ExpenseResponse)
async def get_expense(expense_id: int):
    """Get a specific expense by ID"""
    expense = expenses_db.get(expense_id)
    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found"
        )
    return expense


@router.put("/{expense_id}", response_model=ExpenseResponse)
async def update_expense(expense_id: int, expense_update: ExpenseUpdate):
    """Update an existing expense"""
    expense = expenses_db.get(expense_id)
    if not expense:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found"
        )

    update_data = expense_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        expense[key] = value
    expense["updated_at"] = datetime.now()

    return expense


@router.delete("/{expense_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expense(expense_id: int):
    """Delete an expense"""
    if expense_id not in expenses_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Expense with id {expense_id} not found"
        )

    del expenses_db[expense_id]
