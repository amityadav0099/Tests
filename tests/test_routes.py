import json
from service.routes import app

def test_read_product():
    tester = app.test_client()
    response = tester.get("/products/1")
    assert response.status_code in [200, 404]

def test_list_all():
    tester = app.test_client()
    response = tester.get("/products")
    assert response.status_code == 200

def test_create_update_delete():
    tester = app.test_client()

    # create
    response = tester.post("/products", json={
        "id": 1,
        "name": "Phone",
        "category": "electronics",
        "price": 100.0,
        "available": True
    })
    assert response.status_code == 201

    # update
    response = tester.put("/products/1", json={"name": "Updated Phone"})
    assert response.status_code == 200

    # delete
    response = tester.delete("/products/1")
    assert response.status_code == 204

def test_list_by_name():
    tester = app.test_client()
    response = tester.get("/products?name=Phone")
    assert response.status_code == 200

def test_list_by_category():
    tester = app.test_client()
    response = tester.get("/products?category=electronics")
    assert response.status_code == 200

def test_list_by_availability():
    tester = app.test_client()
    response = tester.get("/products?available=true")
    assert response.status_code == 200
