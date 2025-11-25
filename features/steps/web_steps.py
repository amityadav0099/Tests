from behave import when, then
from service.routes import app

@when('I read the product with id "{product_id}"')
def step_impl(context, product_id):
    tester = app.test_client()
    context.response = tester.get(f"/products/{product_id}")

@then('I should get a product named "{name}"')
def step_impl(context, name):
    assert name in context.response.get_data(as_text=True)

@when("I fetch all products")
def step_impl(context):
    tester = app.test_client()
    context.response = tester.get("/products")

@then('I should see at least "{count}" products')
def step_impl(context, count):
    data = context.response.get_json()
    assert len(data) >= int(count)

@when('I search products by name "{name}"')
def step_impl(context, name):
    tester = app.test_client()
    context.response = tester.get(f"/products?name={name}")

@when('I search products by category "{category}"')
def step_impl(context, category):
    tester = app.test_client()
    context.response = tester.get(f"/products?category={category}")

@when('I search products by availability "{value}"')
def step_impl(context, value):
    tester = app.test_client()
    context.response = tester.get(f"/products?available={value}")

@then('I should get at least one in category "{category}"')
def step_impl(context, category):
    data = context.response.get_json()
    assert data[0]["category"] == category

@then("I should get only available products")
def step_impl(context):
    data = context.response.get_json()
    assert all(p["available"] is True for p in data)
