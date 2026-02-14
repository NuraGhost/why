from django.shortcuts import render
from django.http import HttpResponse

# Ваша "база даних"
POST = [
    {
        'id': 1,
        'title': 'Вступ до Django',
        'slug': 'vstup-do-django',
        'content': 'Django - це чудовий веб-фреймворк на Python...',
        'category': 'python',
        'author': 'Іван',
        'date': '2025-01-15'
    },
    {
        'id': 2,
        'title': 'Основи Python',
        'slug': 'osnovy-python',
        'content': 'Python - одна з найпопулярніших мов програмування...',
        'category': 'python',
        'author': 'Марія',
        'date': '2025-01-10'
    },
    {
        'id': 3,
        'title': 'HTML та CSS',
        'slug': 'html-ta-css',
        'content': 'HTML використовується для структури, CSS - для стилів...',
        'category': 'web',
        'author': 'Петро',
        'date': '2025-01-20'
    },
    {
        'id': 4,
        'title': 'JavaScript для початківців',
        'slug': 'javascript-dlya-pochatkivtsiv',
        'content': 'JavaScript робить веб-сторінки інтерактивними...',
        'category': 'web',
        'author': 'Олена',
        'date': '2024-12-25'
    },
    {
        'id': 5,
        'title': 'Робота з базами даних',
        'slug': 'robota-z-bazamy-danyh',
        'content': 'Бази даних зберігають інформацію...',
        'category': 'database',
        'author': 'Іван',
        'date': '2024-11-30'
    },
]


def about(request):
    return HttpResponse("<h1>Про нас</h1><p>Ми вчимося створювати сайти на Django.</p>")


def contact(request):
    return HttpResponse("<h1>Контакти</h1><p>Зв'яжіться з нами: email@example.com</p>")


def index(request):
    query_author = request.GET.get('q')

    results = POST

    if query_author:
        filtered_posts = []
        for post in results:
            if post['author'] == query_author:
                filtered_posts.append(post)
        results = filtered_posts

    output_text = "<h1>Список статей:</h1>"

    if not results:
        output_text += "<p>За запитом статей не знайдено.</p>"

    for post in results:
        link = f"/blog/{post['id']}/"
        output_text += f"<p>Стаття: <a href='{link}'>{post['title']}</a></p>"

    # Додамо посилання на скидання фільтру, якщо він був
    if query_author:
        output_text += "<br><a href='/'>Показати всі</a>"

    return HttpResponse(output_text)


def post_detail(request, id):
    found_post = None

    for post in POST:
        if post['id'] == id:
            found_post = post
            break

    if found_post:
        output_text = f"""
        <h1>{found_post['title']}</h1>
             <p><strong>Автор:</strong> {found_post['author']}</p>
             <p><strong>Категорія:</strong> {found_post['category']}</p>
             <p><strong>Дата:</strong> {found_post['date']}</p>
             <hr>
             <p>{found_post['content']}</p>
             <br>
             <a href="/">На головну</a>
            """
        return HttpResponse(output_text)

    else:
        return HttpResponse("<h1>Статтю не знайдено</h1>", status=404)