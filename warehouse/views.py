from django.http import HttpResponse
from django.utils import timezone
from .models import Product
import random
from datetime import timedelta


def products_view(request):
    products = Product.objects.all()

    rows = ""
    for p in products:
        rows += f"""
            <tr>
                <td>{p.name}</td>
                <td>{p.category}</td>
                <td>{p.weight_grams} г</td>
                <td>{p.expiry_date}</td>
                <td>{p.price} грн</td>
            </tr>
        """

    html = f"""
        <h1>Список товарів</h1>
        <table border="1" cellpadding="5">
            <tr>
                <th>Назва</th>
                <th>Категорія</th>
                <th>Вага</th>
                <th>Термін придатності</th>
                <th>Ціна</th>
            </tr>
            {rows}
        </table>
        <br>
        <a href="/replenish/5">Додати 5 нових товарів</a>
    """

    return HttpResponse(html)


def replenish_view(request, count):
    names = ["Йогурт", "Печиво", "Ковбаса", "Сир твердий", "Кефір", "Батончик", "Олія", "Сметана"]
    categories = ["Молочні", "М'ясні", "Солодощі", "Хлібобулочні", "Олії"]

    for _ in range(count):
        name = random.choice(names)
        category = random.choice(categories)
        weight = random.randint(100, 1500)
        expiry = timezone.now().date() + timedelta(days=random.randint(10, 365))
        price = round(random.uniform(20, 200), 2)

        Product.objects.create(
            name=name,
            category=category,
            weight_grams=weight,
            expiry_date=expiry,
            price=price
        )

    return HttpResponse(f"<h1>Додано {count} нових записів!</h1><a href='/products'>Переглянути товари</a>")
