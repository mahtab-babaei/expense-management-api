from fastapi import FastAPI
from app.expenses.routes import router as expense_routes
from app.users.routes import router as user_routes

app = FastAPI(
    title="Expense Management Application",
    description="This is a expense management application with FastAPI",
    contact={"name": "Mahtab Babaei",
             "url": "https://github.com/mahtab-babaei",
             "email": "mahtaab.babaei@gmail.com"
             }
)

app.include_router(expense_routes)
app.include_router(user_routes)
