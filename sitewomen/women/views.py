from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseNotFound
from django.views import View
from django.views.generic import TemplateView
from .models import *
from .forms import AddPostForm, UploadFileForm


MENU = [
    {"title": "About", "url_name": "about"},
    {"title": "Add an article", "url_name": "add_page"},
    {"title": "Feedback", "url_name": "contact"},
    {"title": "Log in", "url_name": "login"},
]


def index(request):  # request - HttpRequest
    posts = Women.published.all().select_related("cat")

    data = {
        "title": "Home Page",
        "menu": MENU,
        "posts": posts,
        "selected_category_id": 0,
    }

    return render(request, "women/index.html", context=data)


class WomenHome(TemplateView):
    template_name = "women/index.html"
    extra_context = {
        "title": "Home Page",
        "menu": MENU,
        "posts": Women.published.all().select_related("cat"),
        "selected_category_id": 0,
    }

    # def get_context_data(self, **kwargs):
    #     context = super().get_context_data(**kwargs)
    #     context["title"] = "Home Page"
    #     context["menu"] = MENU
    #     context["posts"] = Women.published.all().select_related("cat")
    #     context["selected_category_id"] = int(self.request.GET.get("cat_id", 0))
    #     return context


def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            fp = UploadFiles(file=form.cleaned_data["file"])
            fp.save()
    else:
        form = UploadFileForm()

    data = {"title": "About", "menu": MENU, "form": form}
    return render(request, "women/about.html", data)


def show_post(request, post_slug):
    post = get_object_or_404(Women, slug=post_slug)

    data = {
        "title": post.title,
        "menu": MENU,
        "post": post,
        "selected_category_id": 1,
    }

    return render(request, "women/post.html", data)


def addpage(request):
    if request.method == "POST":
        form = AddPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = AddPostForm()

    data = {"menu": MENU, "title": "Add an article", "form": form}
    return render(request, "women/addpage.html", data)


class AddPage(View):
    def get(self, request):
        form = AddPostForm()
        data = {"menu": MENU, "title": "Add an article", "form": form}
        return render(request, "women/addpage.html", data)

    def post(self, request):
        form = AddPostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
        data = {"menu": MENU, "title": "Add an article", "form": form}
        return render(request, "women/addpage.html", data)


def contact(request):
    return HttpResponse("Contact us")


def login(request):
    return HttpResponse("Log In")


def show_category(request, cat_slug):
    category = get_object_or_404(Category, slug=cat_slug)
    posts = Women.published.filter(cat_id=category.pk).select_related("cat")

    data = {
        "title": f"Category: {category.name}",
        "menu": MENU,
        "posts": posts,
        "selected_category_id": category.pk,
    }

    return render(request, "women/index.html", context=data)


def show_tag_postlist(request, tag_slug):
    tag = get_object_or_404(TagPost, slug=tag_slug)
    posts = tag.tags.filter(is_published=Women.Status.PUBLISHED).select_related("cat")

    data = {
        "title": f"Tag: {tag.tag}",
        "menu": MENU,
        "posts": posts,
        "selected_category_id": None,
    }

    return render(request, "women/index.html", context=data)


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
