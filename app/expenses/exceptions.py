class ExpenseNotFoundError(Exception):
    status_code: int
    detail: str

    def __init__(self, status_code, detail):
        self.status_code = status_code
        self.detail = detail
