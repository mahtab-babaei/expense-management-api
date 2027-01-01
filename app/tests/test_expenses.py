
def test_expenses_list_response_401(anon_client):
    response = anon_client.get("/expenses")
    assert response.status_code == 401


def test_expenses_list_response_200(auth_client):
    response = auth_client.get("/expenses")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_create_expenses_response_401(anon_client):
    payload = {
        "description": "string",
        "amount": 1
    }
    response = anon_client.post("/expenses", json=payload)
    assert response.status_code == 401


def test_create_expenses_response_201(auth_client):
    payload = {
        "description": "string",
        "amount": 1
    }
    response = auth_client.post("/expenses", json=payload)
    assert response.status_code == 201


def test_expenses_detail_response_401(anon_client, random_expense):
    expense_obj = random_expense
    response = anon_client.get(f"/expenses/{expense_obj.id}")

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن دسترسی یافت نشد"


def test_expense_detail_response_200(auth_client, random_expense):
    expense_obj = random_expense
    response = auth_client.get(f"/expenses/{expense_obj.id}")

    assert response.status_code == 200
    assert response.json()["id"] == expense_obj.id
    assert response.json()["description"] == expense_obj.description
    assert response.json()["amount"] == expense_obj.amount


def test_expense_detail_response_404(auth_client):
    response = auth_client.get("/expenses/1000")

    assert response.status_code == 404
    assert response.json()["error"] is True
    assert response.json()["status_code"] == 404
    assert response.json()["detail"] == "آیتم یافت نشد"


def test_update_expenses_detail_response_401(anon_client, random_expense):
    payload = {
        "description": "string",
        "amount": 1
    }
    expense_obj = random_expense
    response = anon_client.put(f"/expenses/{expense_obj.id}", json=payload)

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن دسترسی یافت نشد"


def test_update_expense_detail_response_200(auth_client, random_expense):
    payload = {
        "description": "string",
        "amount": 1
    }
    expense_obj = random_expense
    response = auth_client.put(f"/expenses/{expense_obj.id}", json=payload)

    assert response.status_code == 200
    assert response.json()["id"] == expense_obj.id
    assert response.json()["description"] == expense_obj.description
    assert response.json()["amount"] == expense_obj.amount


def test_update_expense_detail_response_404(auth_client):
    payload = {
        "description": "string",
        "amount": 1
    }
    response = auth_client.put("/expenses/1000", json=payload)

    assert response.status_code == 404
    assert response.json()["error"] is True
    assert response.json()["status_code"] == 404
    assert response.json()["detail"] == "آیتم یافت نشد"


def test_delete_expenses_response_401(anon_client, random_expense):
    expense_obj = random_expense
    response = anon_client.delete(f"/expenses/{expense_obj.id}")

    assert response.status_code == 401
    assert response.json()["detail"] == "توکن دسترسی یافت نشد"


def test_delete_expense_response_204(auth_client, random_expense):
    expense_obj = random_expense
    response = auth_client.delete(f"/expenses/{expense_obj.id}")

    assert response.status_code == 204


def test_delete_expense_response_404(auth_client):
    response = auth_client.delete("/expenses/1000")

    assert response.status_code == 404
    assert response.json()["error"] is True
    assert response.json()["status_code"] == 404
    assert response.json()["detail"] == "آیتم یافت نشد"
