"""Day 02 | Python Fundamentals and FastAPI Development
Author: Manish Madhukar Patil
Date: 29 December 2026
Project: Personal Expense Tracker API

A beginner-level REST API with CRUD, validation, filtering and summaries.
Requires Python 3.10+ and Pydantic 2. Data is stored in memory and resets
on restart. This is a single-process learning project, not a production API.
"""

# 1. Virtual environment (Windows PowerShell)
# A virtual environment isolates dependencies for each Python project.
# python -m venv venv
# .\venv\Scripts\Activate.ps1
# python -c "import sys; print(sys.executable)"
# deactivate  # Run when finished working.

# 2. Package management
# pip installs and manages Python packages; PyPI is a package repository.
# python -m pip install fastapi uvicorn
# python -m pip list
# python -m pip show fastapi
# python -m pip check
# python -m pip freeze > requirements.txt
# python -m pip install -r requirements.txt
# python -m pip uninstall <package-name>
# Do not commit the venv or __pycache__ directories.

# 3. Modules, packages and imports
# Module: a Python file containing reusable code.
# Package: a way to organize related modules.
# Library: a collection of reusable functionality.
# Framework: a structure for developing applications.
# Modules may be standard library, user-defined or third-party.
import json
import math
import math as m
import os
from datetime import datetime
from itertools import count
from math import ceil, floor, sqrt

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, ConfigDict, Field


def demonstrate_modules():
    """Demonstrate common imports and standard library modules."""
    print(math.sqrt(25))
    print(math.factorial(5))
    print(sqrt(100))
    print(ceil(10.5))
    print(floor(10.5))
    print(m.pi)
    print("Current Date and Time:", datetime.now())
    print("Current Directory:", os.getcwd())
    student = {"name": "Manish", "age": 20, "course": "Python"}
    print("JSON Data:", json.dumps(student))
    print("Welcome to Python Backend Development")


# 4. FastAPI and Uvicorn
# REST APIs expose resources through HTTP methods and JSON responses.
# FastAPI defines endpoints; Uvicorn runs the ASGI application.
# Start from Day-02 with the virtual environment activated:
# python -m uvicorn Task_02_FastAPI_Basics_Manish_Patil:app --reload
# Swagger UI: http://127.0.0.1:8000/docs
# ReDoc: http://127.0.0.1:8000/redoc
app = FastAPI(
    title="Personal Expense Tracker API",
    description="Manage daily expenses, filter records and analyze spending. "
                "Data is stored temporarily in memory.",
    version="1.0.0",
)

expenses = [
    {"id": 1, "title": "Lunch", "amount": 150, "category": "Food"},
    {"id": 2, "title": "Bus Ticket", "amount": 50, "category": "Travel"},
    {"id": 3, "title": "Groceries", "amount": 500, "category": "Food"},
    {"id": 4, "title": "Mobile Recharge", "amount": 299, "category": "Other"},
]
# A counter avoids reusing deleted IDs during the same server session.
next_expense_id = count(5)


# 5. Path and query parameters
# Path parameters identify a resource: /expenses/1.
# Query parameters filter results: /expenses?category=Food.
# Type hints allow FastAPI to validate incoming values automatically.
@app.get("/", tags=["General"])
def home():
    """Check whether the application is running."""
    return {"message": "Welcome to Personal Expense Tracker", "status": "Running"}


@app.get("/expenses", tags=["Expenses"])
def get_expenses(
    category: str | None = None,
    min_amount: float | None = Query(default=None, ge=0, allow_inf_nan=False),
    max_amount: float | None = Query(default=None, ge=0, allow_inf_nan=False),
):
    """Retrieve expenses with optional category and amount filters."""
    if min_amount is not None and max_amount is not None and min_amount > max_amount:
        raise HTTPException(status_code=400, detail="min_amount cannot exceed max_amount")
    result = expenses.copy()
    if category is not None:
        result = [item for item in result
                  if item["category"].strip().casefold() == category.strip().casefold()]
    if min_amount is not None:
        result = [item for item in result if item["amount"] >= min_amount]
    if max_amount is not None:
        result = [item for item in result if item["amount"] <= max_amount]
    return result


@app.get("/expenses/{expense_id}", tags=["Expenses"])
def get_expense(expense_id: int):
    """Retrieve a single expense by ID."""
    for item in expenses:
        if item["id"] == expense_id:
            return item
    raise HTTPException(status_code=404, detail="Expense not found")


# 6. Pydantic models and request body
# BaseModel defines the expected data structure. Field applies constraints.
# model_dump() converts a validated model to a Python dictionary.
class Expense(BaseModel):
    """Request model for creating and updating expenses."""
    model_config = ConfigDict(str_strip_whitespace=True)
    title: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, allow_inf_nan=False)
    category: str = Field(min_length=1, max_length=50)
    description: str | None = None


@app.post("/expenses/validate", tags=["Validation"])
def validate_expense(expense: Expense):
    """Validate expense data without storing it."""
    return {"message": "Expense validated successfully", "data": expense.model_dump()}


# 7. CRUD operations: Create (POST), Read (GET), Update (PUT), Delete (DELETE).
# PUT replaces the resource; PATCH would update selected fields only.
@app.post("/expenses", status_code=status.HTTP_201_CREATED, tags=["Expenses"])
def create_expense(expense: Expense):
    """Create and store a new expense."""
    new_expense = {"id": next(next_expense_id), **expense.model_dump()}
    expenses.append(new_expense)
    return {"message": "Expense created successfully", "data": new_expense}


@app.put("/expenses/{expense_id}", tags=["Expenses"])
def update_expense(expense_id: int, expense: Expense):
    """Replace an existing expense while preserving its ID."""
    for index, item in enumerate(expenses):
        if item["id"] == expense_id:
            updated_expense = {"id": expense_id, **expense.model_dump()}
            expenses[index] = updated_expense
            return {"message": "Expense updated successfully", "data": updated_expense}
    raise HTTPException(status_code=404, detail="Expense not found")


@app.delete("/expenses/{expense_id}", tags=["Expenses"])
def delete_expense(expense_id: int):
    """Remove an expense by ID."""
    for index, item in enumerate(expenses):
        if item["id"] == expense_id:
            deleted_expense = expenses.pop(index)
            return {"message": "Expense deleted successfully", "data": deleted_expense}
    raise HTTPException(status_code=404, detail="Expense not found")


# 8. Exception handling and HTTP status codes
# HTTPException stops the current endpoint and returns an HTTP error.
# 200: OK; 201: Created; 400: Bad Request; 404: Not Found;
# 422: Validation Error; 500: Internal Server Error.
# FastAPI automatically handles invalid request types and Pydantic errors.

# 9. Business logic: total expense calculation
@app.get("/summary", tags=["Reports"])
def get_summary():
    """Calculate the current expense count and total amount."""
    total_amount = round(sum(item["amount"] for item in expenses), 2)
    return {"total_expenses": len(expenses), "total_amount": total_amount, "currency": "INR"}


# 10. Business logic: category-wise aggregation
@app.get("/summary/categories", tags=["Reports"])
def get_category_summary():
    """Group expense amounts by category."""
    category_summary = {}
    for item in expenses:
        category = item["category"].strip().title()
        amount = item["amount"]
        if category in category_summary:
            category_summary[category] += amount
        else:
            category_summary[category] = amount
    return {"category_summary": {key: round(value, 2) for key, value in category_summary.items()},
            "currency": "INR"}


# 11. API testing (Swagger UI)
# Restart the server before testing to restore the original four records.
# Example valid body: {"title":"Dinner","amount":250,"category":"Food"}
# GET / -> 200; GET /expenses -> 200; GET /expenses/1 -> 200.
# GET /expenses?category=Food -> 200 (only Food records).
# GET /expenses?min_amount=100&max_amount=300 -> 200.
# POST /expenses/validate with valid body -> 200 (no record created).
# POST /expenses with valid body -> 201 (new ID 5).
# PUT /expenses/1 with Lunch, amount 200, category Food -> 200.
# DELETE /expenses/2 -> 200.
# GET /summary -> 200 (4 records, total 1249 after above changes).
# GET /summary/categories -> 200 (Food 950, Other 299).
# GET /expenses/999 -> 404; GET /expenses/abc -> 422.
# POST /expenses with negative amount or missing amount -> 422.
# PUT /expenses/999 with valid body -> 404; DELETE /expenses/999 -> 404.
# GET /expenses?min_amount=300&max_amount=100 -> 400.
# Verify actual response bodies and status codes in the Server response section.
# Limitations: no database, authentication or concurrent-write guarantees.
# Float amounts are suitable for this demonstration; production financial
# applications should use exact decimal or integer minor-unit arithmetic.

# The main guard runs demonstrations only when this file is executed directly.
# Importing the module through Uvicorn does not execute these print statements.
if __name__ == "__main__":
    demonstrate_modules()
