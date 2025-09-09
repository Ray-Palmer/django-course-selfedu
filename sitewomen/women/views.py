from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseNotFound
from .models import Women, Category, TagPost
from .forms import AddPostForm, UploadFileForm
from time import strftime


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


def handle_uploaded_file(f):
    with open(
        f"uploads/{strftime("%Y_%m_%d_at_%H-%M-%S")}_{f.name}", "wb+"
    ) as destination:
        for chunk in f.chunks():
            destination.write(chunk)


def about(request):
    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(form.cleaned_data["file"])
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
        form = AddPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = AddPostForm()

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
