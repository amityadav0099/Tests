from behave import given
from service.models import ProductStore, Product

@given("the database is initialized with sample data")
def step_impl(context):
    context.store = ProductStore()
    sample = Product(id=1, name="Laptop", category="electronics", price=1000, available=True)
    context.store.add(sample)
