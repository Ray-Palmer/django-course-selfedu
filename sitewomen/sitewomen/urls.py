from django.contrib import admin
from django.urls import path, include
from women.views import page_not_found
from debug_toolbar.toolbar import debug_toolbar_urls


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("women.urls")),
] + debug_toolbar_urls()

handler404 = page_not_found  # Will be called if none of the URL patterns match.

admin.site.site_header = "Administration"
admin.site.index_title = "Famous Women of the World"
