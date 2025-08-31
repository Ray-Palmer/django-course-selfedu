from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, HttpResponseNotFound
from .models import Women


MENU = [
    {"title": "About", "url_name": "about"},
    {"title": "Add an article", "url_name": "add_page"},
    {"title": "Feedback", "url_name": "contact"},
    {"title": "Log in", "url_name": "login"},
]


def index(request):  # request - HttpRequest
    posts = Women.published.all()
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
    posts = Women.objects.all()
    data = {
        "title": "Display by categories",
        "menu": MENU,
        "posts": posts,
        "selected_category_id": cat_id,
    }
    return render(request, "women/index.html", context=data)


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
