from factory import Factory, Faker
from service.models import Product

class ProductFactory(Factory):
    class Meta:
        model = Product

    id = Faker("random_int", min=1, max=9999)
    name = Faker("word")
    category = Faker("word")
    available = Faker("boolean")
    price = Faker("pyfloat", left_digits=2, right_digits=2, positive=True)
