from django.http import HttpResponse
from .models import Product
import random
from faker import Faker


def products_view(request):
    products = Product.objects.all()

    html = "<h1>Список товарів</h1>"
    html += "<table border='1' cellpadding='5'>"
    html += "<tr><th>ID</th><th>Name</th><th>Brand</th><th>Part #</th><th>Origin</th><th>Price</th></tr>"

    for p in products:
        html += f"""
        <tr>
            <td>{p.id}</td>
            <td>{p.name}</td>
            <td>{p.vehicle_brand}</td>
            <td>{p.part_number}</td>
            <td>{p.origin_country}</td>
            <td>{p.price}</td>
        </tr>
        """

    html += "</table>"
    return HttpResponse(html)

def replenish_view(request, count):
    fake = Faker()
    brands = ["BMW", "Audi", "Mercedes", "Toyota", "Honda"]
    countries = ["Germany", "Japan", "USA", "Poland", "China"]

    for _ in range(count):
        Product.objects.create(
            name=fake.word().capitalize() + " Part",
            vehicle_brand=random.choice(brands),
            part_number=f"PN-{fake.random_number(6)}",
            origin_country=random.choice(countries),
            price=round(random.uniform(10, 500), 2)
        )

    return HttpResponse(f"Додано {count} нових записів!")
