from service.models import ProductStore, Product
from tests.factories import ProductFactory

def test_create_product():
    store = ProductStore()
    product = ProductFactory()
    store.add(product)
    assert len(store.list_all()) == 1

def test_read_product():
    store = ProductStore()
    product = ProductFactory()
    store.add(product)
    found = store.find_by_id(product.id)
    assert found is not None

def test_update_product():
    store = ProductStore()
    product = ProductFactory()
    store.add(product)
    product.name = "Updated"
    store.update(product)
    assert store.find_by_id(product.id).name == "Updated"

def test_delete_product():
    store = ProductStore()
    product = ProductFactory()
    store.add(product)
    store.delete(product.id)
    assert store.find_by_id(product.id) is None

def test_list_all():
    store = ProductStore()
    store.add(ProductFactory())
    store.add(ProductFactory())
    assert len(store.list_all()) == 2

def test_find_by_name():
    store = ProductStore()
    p = Product(id=1, name="Laptop", category="electronics", price=10.0, available=True)
    store.add(p)
    assert store.find_by_name("Laptop")[0].name == "Laptop"

def test_find_by_category():
    store = ProductStore()
    p = Product(id=1, name="Laptop", category="electronics", price=10.0, available=True)
    store.add(p)
    assert store.find_by_category("electronics")[0].category == "electronics"

def test_find_by_availability():
    store = ProductStore()
    p = Product(id=1, name="Laptop", category="electronics", price=10.0, available=True)
    store.add(p)
    assert store.find_by_availability(True)[0].available is True
