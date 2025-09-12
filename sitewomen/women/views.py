from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseNotFound
from django.views import View
from django.views.generic import (
    ListView,
    DetailView,
    FormView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse, reverse_lazy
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


# def show_post(request, post_slug):
#     post = get_object_or_404(Women, slug=post_slug)

#     data = {
#         "title": post.title,
#         "menu": MENU,
#         "post": post,
#         "selected_category_id": 1,
#     }

#     return render(request, "women/post.html", data)


class ShowPost(DetailView):
    # model = Women
    template_name = "women/post.html"
    slug_url_kwarg = "post_slug"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = context["post"].title
        context["menu"] = MENU
        return context

    def get_object(self, queryset=None):
        return get_object_or_404(Women.published, slug=self.kwargs[self.slug_url_kwarg])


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


# class AddPage(View):
#     def get(self, request):
#         form = AddPostForm()
#         data = {"menu": MENU, "title": "Add an article", "form": form}
#         return render(request, "women/addpage.html", data)

#     def post(self, request):
#         form = AddPostForm(request.POST, request.FILES)
#         if form.is_valid():
#             form.save()
#             return redirect("home")
#         data = {"menu": MENU, "title": "Add an article", "form": form}
#         return render(request, "women/addpage.html", data)


# class AddPage(FormView):
#     form_class = AddPostForm
#     template_name = "women/addpage.html"
#     success_url = reverse_lazy("home")
#     extra_context = {"menu": MENU, "title": "Add an article"}

#     def form_valid(self, form):
#         # This method is called when valid form data has been POSTed.
#         # It should return an HttpResponse.
#         form.save()
#         return super().form_valid(form)


class AddPage(CreateView):
    form_class = AddPostForm  # instead of using model and fields.
    # model = Women
    # fields = "__all__"
    template_name = "women/addpage.html"
    extra_context = {"menu": MENU, "title": "Add an article"}


class UpdatePage(UpdateView):
    model = Women
    # form_class = AddPostForm  # or use fields = [...] to manually select fields
    fields = ["title", "content", "photo", "is_published", "cat"]
    template_name = "women/addpage.html"
    success_url = reverse_lazy("home")
    extra_context = {"menu": MENU, "title": "Edit an article"}


class DeletePage(DeleteView):
    model = Women
    template_name = "women/deletepage.html"
    success_url = reverse_lazy("home")
    extra_context = {"menu": MENU, "title": "Delete an article"}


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
        return Women.published.filter(
            tags__slug=self.kwargs["tag_slug"]
        ).select_related("cat")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = TagPost.objects.get(slug=self.kwargs["tag_slug"])
        context["title"] = "Posts with tag - " + tag.tag
        context["menu"] = MENU
        context["selected_category_id"] = None
        return context


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
