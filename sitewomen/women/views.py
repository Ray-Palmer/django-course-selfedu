from django.shortcuts import render
from django.http import HttpResponse


def index(request):  # HttpRequest
    return HttpResponse("Web page women.")


def categories(request):
    return HttpResponse("<h1>Posts by categories</h1>")
