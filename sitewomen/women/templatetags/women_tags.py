from django import template
import women.views as views
from women.models import Category


register = template.Library()


@register.inclusion_tag("women/list_categories.html")
def show_categories(selected_category_id=0):
    categories = Category.objects.all()
    return {"categories": categories, "selected_category_id": selected_category_id}
