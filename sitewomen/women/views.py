from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, HttpResponseNotFound
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)
from django.urls import reverse, reverse_lazy
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required

from .models import *
from .forms import AddPostForm
from .utils import DataMixin


class WomenHome(DataMixin, ListView):
    template_name = "women/index.html"
    context_object_name = "posts"
    title_of_page = "Home Page"
    selected_category_id = 0

    def get_queryset(self):
        return Women.published.all().select_related("cat")


@login_required
def about(request):
    actresses_list = Women.published.all()
    paginator = Paginator(actresses_list, 3)

    page_number = request.GET.get("page")
    page_object = paginator.get_page(page_number)

    data = {"title": "About", "page_object": page_object}
    return render(request, "women/about.html", data)


class ShowPost(DataMixin, DetailView):
    template_name = "women/post.html"
    slug_url_kwarg = "post_slug"
    context_object_name = "post"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return self.get_mixin_context(context, title=context["post"].title)

    def get_object(self, queryset=None):
        return get_object_or_404(Women.published, slug=self.kwargs[self.slug_url_kwarg])


class AddPage(PermissionRequiredMixin, LoginRequiredMixin, DataMixin, CreateView):
    form_class = AddPostForm
    template_name = "women/addpage.html"
    title_of_page = "Add an article"
    permission_required = "women.add_women"  # <application>.<action>_<DB>

    def form_valid(self, form):
        post = form.save(commit=False)  # commit=False - don't save post to DB
        post.author = self.request.user  # add an author for the post.
        return super().form_valid(form)  # save post to DB now


class UpdatePage(PermissionRequiredMixin, DataMixin, UpdateView):
    model = Women
    fields = ["title", "content", "photo", "is_published", "cat"]
    template_name = "women/addpage.html"
    success_url = reverse_lazy("home")
    title_of_page = "Edit an article"
    permission_required = "women.change_women"


class DeletePage(DataMixin, DeleteView):
    model = Women
    template_name = "women/deletepage.html"
    success_url = reverse_lazy("home")
    title_of_page = "Delete an article"


@permission_required(perm="women.view_women", raise_exception=True)
def contact(request):
    return HttpResponse("Contact us")


def login(request):
    return HttpResponse("Log In")


class WomenCategory(DataMixin, ListView):
    template_name = "women/index.html"
    context_object_name = "posts"
    allow_empty = False

    def get_queryset(self):
        return Women.published.filter(cat__slug=self.kwargs["cat_slug"]).select_related(
            "cat"
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        category = context["posts"][0].cat
        return self.get_mixin_context(
            context,
            title="Category - " + category.name,
            selected_category_id=category.pk,
        )


class ShowTagPostList(DataMixin, ListView):
    template_name = "women/index.html"
    context_object_name = "posts"
    allow_empty = False

    def get_queryset(self):
        return Women.published.filter(
            tags__slug=self.kwargs["tag_slug"]
        ).select_related("cat")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = TagPost.objects.get(slug=self.kwargs["tag_slug"])
        return self.get_mixin_context(context, title="Posts with tag - " + tag.tag)


def page_not_found(request, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")
