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


# prepopulated_fields - generates the specified attributes on the fly based on the values for a given attribute
# filter_horizontal - allows you to make attributes with many-to-many relationships more readable
# filter_vertical - same as the previous one, but stretches the attribute view in the admin panel vertically
# readonly_fields - allows you to specify attributes that are read-only
# fields - allows you to display only specified attributes in the admin panel form; the order in the collection is preserved in the admin panel
# exclude - allows you to exclude fields from display in the admin panel form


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
    # fields or exclude. Any of them does the same thing.
    # exclude = ["tags", "is_published"]
    # we can't use this property with prepopulated_fields, because this field must be mutable
    # readonly_fields = ["slug"]
    prepopulated_fields = {"slug": ("title",)}
    # filter_horizontal = ["tags"]
    filter_vertical = ["tags"]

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
