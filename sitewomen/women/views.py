from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseNotFound
from django.views import View
from django.views.generic import ListView
from .models import *
from .forms import AddPostForm, UploadFileForm


MENU = [
    {"title": "About", "url_name": "about"},
    {"title": "Add an article", "url_name": "add_page"},
    {"title": "Feedback", "url_name": "contact"},
    {"title": "Log in", "url_name": "login"},
]


# def index(request):  # request - HttpRequest
#     posts = Women.published.all().select_related("cat")

#     data = {
#         "title": "Home Page",
#         "menu": MENU,
#         "posts": posts,
#         "selected_category_id": 0,
#     }

#     return render(request, "women/index.html", context=data)


class WomenHome(ListView):
    # model = Women  # To link DB
    template_name = "women/index.html"
    context_object_name = "posts"
    extra_context = {
        "title": "Home Page",
        "menu": MENU,
        "selected_category_id": 0,
    }

    def get_queryset(self):
        """
        Instead of using model = Women field, because we can't sort posts when
        using attribute model.
        """
        return Women.published.all().select_related("cat")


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


# def addpage(request):
#     if request.method == "POST":
#         form = AddPostForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect("home")
#     else:
#         form = AddPostForm()

#     data = {"menu": MENU, "title": "Add an article", "form": form}
#     return render(request, "women/addpage.html", data)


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


# def show_category(request, cat_slug):
#     category = get_object_or_404(Category, slug=cat_slug)
#     posts = Women.published.filter(cat_id=category.pk).select_related("cat")

#     data = {
#         "title": f"Category: {category.name}",
#         "menu": MENU,
#         "posts": posts,
#         "selected_category_id": category.pk,
#     }

#     return render(request, "women/index.html", context=data)


class WomenCategory(ListView):
    template_name = "women/index.html"
    context_object_name = "posts"
    allow_empty = False  # raise Error page_not_found if no result was returned

    def get_queryset(self):
        return Women.published.filter(cat__slug=self.kwargs["cat_slug"]).select_related(
            "cat"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = context["posts"][0].cat
        context["title"] = "Category - " + category.name
        context["menu"] = MENU
        context["selected_category_id"] = category.pk
        return context


# def show_tag_postlist(request, tag_slug):
#     tag = get_object_or_404(TagPost, slug=tag_slug)
#     posts = tag.tags.filter(is_published=Women.Status.PUBLISHED).select_related("cat")

#     data = {
#         "title": f"Tag: {tag.tag}",
#         "menu": MENU,
#         "posts": posts,
#         "selected_category_id": None,
#     }

#     return render(request, "women/index.html", context=data)


class ShowTagPostList(ListView):
    template_name = "women/index.html"  # Define the template.
    context_object_name = "posts"  # Define a name to use in templates.
    allow_empty = False  # Prohibit empty lists

    def get_queryset(self):
        """
        We override the get_queryset method while saving the TagPost object using the
        tag slug received in kwargs. This queryset stores a collection of all Women
        objects associated with this tag.
        """
        self.tag = get_object_or_404(TagPost, slug=self.kwargs["tag_slug"])
        return self.tag.tags.filter(is_published=Women.Status.PUBLISHED).select_related(
            "cat"
        )

    def get_context_data(self, **kwargs):
        """
        We override the get_context_data method, first calling it from the parent
        class and storing it in the context variable. Next, we add a few more key-value
        pairs to our context dictionary.
        """
        context = super().get_context_data(**kwargs)
        context["title"] = "Posts with tag - " + self.tag.tag
        context["menu"] = MENU
        context["selected_category_id"] = Women.Status.DRAFT
        return context


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
