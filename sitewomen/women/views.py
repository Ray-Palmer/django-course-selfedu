from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseNotFound
from .models import Women


MENU = [
    {"title": "About", "url_name": "about"},
    {"title": "Add an article", "url_name": "add_page"},
    {"title": "Feedback", "url_name": "contact"},
    {"title": "Log in", "url_name": "login"},
]

data_db = [
    {
        "id": 1,
        "title": "Angelina Jolie",
        "content": """<h1>Angelina Jolie</h1> (formerly Jolie Pitt) was born on June 4, 1975, in Los Angeles, California. She is an American film, television, and voice actress, film director, screenwriter, producer, model, and UN Goodwill Ambassador.
                    She is an Academy Award winner, three-time Golden Globe winner (the first actress in history to win the award three years in a row), and two-time Screen Actors Guild Award winner.""",
        "is_published": True,
    },
    {
        "id": 2,
        "title": "Margot Robbie",
        "content": "Biography of Margot Robbie",
        "is_published": False,
    },
    {
        "id": 3,
        "title": "Julia Roberts",
        "content": "Biography of Julia Roberts",
        "is_published": True,
    },
]

cats_db = [
    {"id": 1, "name": "Actresses"},
    {"id": 2, "name": "Singers"},
    {"id": 3, "name": "Athletes"},
]


def index(request):  # request - HttpRequest
    posts = Women.objects.filter(is_published=1)
    data = {
        "title": "Home Page",
        "menu": MENU,
        "posts": posts,
        "selected_category": 0,
    }
    return render(request, "women/index.html", context=data)


def about(request):
    data = {"title": "About", "menu": MENU}
    return render(request, "women/about.html", data)


def show_post(request, post_slug):
    post = get_object_or_404(Women, slug=post_slug)

    data = {
        "title": post.title,
        "menu": MENU,
        "post": post,
        "selected_category": 1,
    }

    return render(request, "women/post.html", data)


def addpage(request):
    return HttpResponse("Add an article")


def contact(request):
    return HttpResponse("Contact us")


def login(request):
    return HttpResponse("Log In")


def show_category(request, cat_id):
    data = {
        "title": "Display by categories",
        "menu": MENU,
        "posts": data_db,
        "selected_category_id": cat_id,
    }
    return render(request, "women/index.html", context=data)


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
