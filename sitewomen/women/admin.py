from django.contrib import admin, messages
from .models import Women, Category


class MarriedFilter(admin.SimpleListFilter):
    title = "Marital Status"
    parameter_name = "status"

    def lookups(self, request, model_admin):
        return [("married", "Married"), ("single", "Single")]

    def queryset(self, request, queryset):
        if self.value() == "married":
            return queryset.filter(husband__isnull=False)
        elif self.value() == "single":
            return queryset.filter(husband__isnull=True)


@admin.register(Women)
class WomenAdmin(admin.ModelAdmin):
    list_display = ("title", "time_create", "is_published", "cat", "brief_info")
    list_display_links = ("title",)
    ordering = ["-time_create", "title"]
    list_editable = ["is_published"]
    list_per_page = 8
    actions = ["set_published", "set_drafted"]
    search_fields = ["title__startswith", "cat__name"]
    list_filter = [MarriedFilter, "cat__name", "is_published"]
    fields = ["title", "content", "slug", "cat", "husband", "tags"]
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ["tags"]

    @admin.display(description="Brief description", ordering="content")
    def brief_info(self, women: Women):
        return f"Text contains {len(women.content)} symbols."

    @admin.action(description="Change status to published")
    def set_published(self, request, queryset):
        count = queryset.update(is_published=Women.Status.PUBLISHED)
        self.message_user(request, f"The status for {count} articles has been changed.")

    @admin.action(description="Remove articles from publication")
    def set_drafted(self, request, queryset):
        count = queryset.update(is_published=Women.Status.DRAFT)
        self.message_user(
            request,
            f"{count} articles were removed from publication.",
            messages.WARNING,
        )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    list_display_links = ("id", "name")
