MENU = [
    {"title": "About", "url_name": "about"},
    {"title": "Add an article", "url_name": "add_page"},
    {"title": "Feedback", "url_name": "contact"},
    {"title": "Log in", "url_name": "login"},
]


class DataMixin:
    title_of_page = None
    selected_category_id = None
    extra_context = {}
    paginate_by = 5

    def __init__(self):
        if self.title_of_page:
            self.extra_context["title"] = self.title_of_page

        if self.selected_category_id is not None:
            self.extra_context["selected_category_id"] = self.selected_category_id

        if "menu" not in self.extra_context:
            self.extra_context["menu"] = MENU

    def get_mixin_context(self, context, **kwargs):
        context["menu"] = MENU
        context["selected_category_id"] = None
        context.update(kwargs)
        return context
