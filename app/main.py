from fastapi import FastAPI
from app.expenses.routes import router as expense_routes

app = FastAPI(
    title="Expense Management Application",
    description="This is a expense management application with FastAPI",
    contact={"name": "Mahtab Babaei",
             "url": "https://github.com/mahtab-babaei",
             "email": "mahtaab.babaei@gmail.com"
             }
)

app.include_router(expense_routes)
