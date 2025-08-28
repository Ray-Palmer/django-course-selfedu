from django import template
import women.views as views


register = template.Library()


@register.simple_tag(name='getcats')
def get_categories():
    return views.cats_db


@register.inclusion_tag('women/list_categories.html')
def show_categories(selected_category_id=0):
    categories = views.cats_db
    return {'categories': categories, 'selected_category_id': selected_category_id}
