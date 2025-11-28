from django.http import HttpResponse
from django.shortcuts import redirect
from django.views.decorators.csrf import csrf_exempt

FEEDBACKS = []


@csrf_exempt
def index(request):
    """
    GET – показує форму
    POST – приймає число, рахує послідовність Коллатца,
           передає через redirect на /result
    """

    if request.method == "POST":
        n_str = request.POST.get("number", "").strip()

        if not n_str:
            return HttpResponse("""
                <h1>Collatz Calculator</h1>
                <p style='color:red;'>Введіть число!</p>
                <form method="POST">
                    <input type="number" name="number">
                    <button type="submit">Розрахувати</button>
                </form>
                <a href="/">На головну</a>
            """)

        try:
            n = int(n_str)
        except ValueError:
            return HttpResponse("""
                <h1>Collatz Calculator</h1>
                <p style='color:red;'>Потрібно ввести ціле число!</p>
                <form method="POST">
                    <input type="number" name="number">
                    <button type="submit">Розрахувати</button>
                </form>
                <a href="/">На головну</a>
            """)

        if n <= 0:
            return HttpResponse("""
                <h1>Collatz Calculator</h1>
                <p style='color:red;'>Число має бути > 0!</p>
                <form method="POST">
                    <input type="number" name="number">
                    <button type="submit">Розрахувати</button>
                </form>
                <a href="/">На головну</a>
            """)

        seq = [n]
        x = n

        while x != 1:
            if x % 2 == 0:
                x = x // 2
            else:
                x = x * 3 + 1
            seq.append(x)

        sequence_str = ",".join(str(i) for i in seq)

        return redirect(f"/result?start={n}&seq={sequence_str}")

    return HttpResponse("""
        <h1>Collatz Calculator</h1>
        <form method="POST">
            <label>Введіть число:</label>
            <input type="number" name="number" min="1">
            <button type="submit">Розрахувати</button>
        </form>

        <hr>
        <a href="/feedback">Залишити відгук</a> |
        <a href="/rating">Рейтинг</a>
    """)

def result_view(request):
    start = request.GET.get("start")
    seq = request.GET.get("seq")

    if not start or not seq:
        return HttpResponse("""
            <h1>Немає результату</h1>
            <p>Спочатку введіть число на головній сторінці.</p>
            <a href="/">На головну</a>
        """)

    sequence = seq.split(",")

    html_list = " → ".join(sequence)

    return HttpResponse(f"""
        <h1>Результат Collatz</h1>
        <p><b>Початкове число:</b> {start}</p>
        <p><b>Послідовність:</b></p>
        <p>{html_list}</p>

        <a href="/">На головну</a>
    """)


@csrf_exempt
def feedback_view(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        rating_str = request.POST.get("rating", "").strip()

        if not name:
            name = "Анонім"

        try:
            rating = int(rating_str)
        except:
            rating = None

        if not rating or rating < 1 or rating > 5:
            return HttpResponse("""
                <h1>Feedback</h1>
                <p style='color:red;'>Оцінка має бути від 1 до 5</p>

                <form method="POST">
                    <input type="text" name="name" placeholder="Ваше ім'я"><br><br>
                    <input type="number" name="rating" min="1" max="5"><br><br>
                    <button type="submit">Надіслати</button>
                </form>

                <a href="/">На головну</a>
            """)

        FEEDBACKS.append({"name": name, "rating": rating})
        return redirect("/rating")

    return HttpResponse("""
        <h1>Feedback</h1>
        <form method="POST">
            <label>Ім'я:</label><br>
            <input type="text" name="name"><br><br>

            <label>Оцінка (1-5):</label><br>
            <input type="number" name="rating" min="1" max="5"><br><br>

            <button type="submit">Надіслати</button>
        </form>

        <a href="/">На головну</a>
    """)


def rating_view(request):
    total = len(FEEDBACKS)

    counts = {i: 0 for i in range(1, 6)}
    sum_rating = 0

    for fb in FEEDBACKS:
        r = fb["rating"]
        counts[r] += 1
        sum_rating += r

    avg = (sum_rating / total) if total > 0 else 0
    avg_str = f"{avg:.2f}" if total > 0 else "N/A"

    rows = ""
    for i in range(1, 6):
        rows += f"<tr><td>{i}</td><td>{counts[i]}</td></tr>"

    return HttpResponse(f"""
        <h1>Рейтинг користувачів</h1>

        <table border="1" cellpadding="5">
            <tr><th>Оцінка</th><th>Кількість</th></tr>
            {rows}
        </table>

        <p><b>Всього відгуків:</b> {total}</p>
        <p><b>Середня оцінка:</b> {avg_str}</p>

        <a href="/feedback">Залишити відгук</a><br>
        <a href="/">На головну</a>
    """)
