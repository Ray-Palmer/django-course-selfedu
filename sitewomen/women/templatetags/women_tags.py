from django import template
from women.models import Category, TagPost


register = template.Library()


@register.inclusion_tag("women/list_categories.html")
def show_categories(selected_category_id=0):
    categories = Category.objects.all()
    return {"categories": categories, "selected_category_id": selected_category_id}


@register.inclusion_tag("women/list_tags.html")
def show_all_tags():
    return {"tags": TagPost.objects.all()}
