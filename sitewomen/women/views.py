from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, Http404


def index(request):  # HttpRequest
    return HttpResponse("Web page women.")


def categories(request, cat_id):
    return HttpResponse(f"<h1>Posts by categories</h1><p>id: {cat_id}</p>")


def categories_by_slug(request, cat_slug):
    if request.GET:
        print(request.GET)
    return HttpResponse(f"<h1>Posts by categories</h1><p>slug: {cat_slug}</p>")


def archive(request, year):
    if year > 2025:
        raise Http404()
    return HttpResponse(f"<h1>Archive by years</h1><p>year: {year}</p>")


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
