from django.http import HttpResponse


def hello_view(request):
    response = HttpResponse()

    if "author" not in request.COOKIES:
        response.set_cookie("author", "Shchirba")

    counter = request.session.get("counter", 0)
    counter += 1
    request.session["counter"] = counter

    cookies_html = ""
    for key, value in request.COOKIES.items():
        cookies_html += f"<li>{key}: {value}</li>"

    if "author" not in request.COOKIES:
        cookies_html += "<li>author: Shchirba</li>"

    html = f"""
    <html>
    <body>
        <h1>Hello!</h1>

        <h2>Всі cookies:</h2>
        <ul>
            {cookies_html}
        </ul>

        <h2>Кількість переглядів сторінки:</h2>
        <p>{counter}</p>

    </body>
    </html>
    """

    response.content = html
    return response
