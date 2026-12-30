from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.expenses.exceptions import ExpenseNotFoundError
from app.expenses.routes import router as expense_routes
from app.users.routes import router as user_routes

app = FastAPI(
    title="Expense Management Application",
    description="This is a expense management application with FastAPI",
    contact={
        "name": "Mahtab Babaei",
        "url": "https://github.com/mahtab-babaei",
        "email": "mahtaab.babaei@gmail.com",
    },
)

app.include_router(expense_routes)
app.include_router(user_routes)

@app.exception_handler(ExpenseNotFoundError)
async def expense_notfound_exception_handler(request, exc):
    error_response = {
        "error": True,
        "status_code": exc.status_code,
        "detail": str(exc.detail)
    }
    return JSONResponse(status_code=exc.status_code, content=error_response)