from django.shortcuts import render, redirect
from django.http import (
    HttpResponse,
    HttpResponseNotFound,
    Http404,
    HttpResponseRedirect,
    HttpResponsePermanentRedirect,
)
from django.urls import reverse
from django.template.loader import render_to_string
from django.template.defaultfilters import slugify


MENU = ["About", "Add Article", "Contact Us", "Log In"]


class MyClass:
    def __init__(self, a, b):
        self.a = a
        self.b = b


def index(request):  # request - HttpRequest
    # t = render_to_string("women/index.html")
    # return HttpResponse(t)
    data = {
        "title": "home page",
        "menu": MENU,
        "float": 28.56,
        "lst": [1, 2, "abc", True],
        "set": {1, 2, 3, 2, 5},
        "dict": {"key_1": "value_1", "key_2": "value_2"},
        "obj": MyClass(10, 20),
        "url": slugify("The main page"),
    }
    return render(request, "women/index.html", context=data)


def about(request):
    data = {"title": "About", "menu": MENU}
    return render(request, "women/about.html", data)


def categories(request, cat_id):
    return HttpResponse(f"<h1>Posts by categories</h1><p>id: {cat_id}</p>")


def categories_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f"<h1>Posts by categories</h1><p>slug: {cat_slug}</p>")


def archive(request, year):
    """
    301 - page permanently moved to a new URL.
    302 - page temporarily moved to a new URL.
    """
    if year > 2025:
        # return redirect("/")  # To the home page, using code 302
        # return redirect("/", permanent=True)  # code 301
        # return redirect("home")  # to the home page, using name="name" in urls.py
        url = reverse("cats", args=("music",))
        # return redirect(url)  # .../cats/music
        # return HttpResponseRedirect('home')  # code 302
        return HttpResponsePermanentRedirect("home")  # code 301

    return HttpResponse(f"<h1>Archive by years</h1><p>year: {year}</p>")


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
