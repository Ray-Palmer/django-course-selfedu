from django.contrib import admin
from django.urls import path, include
from debug_toolbar.toolbar import debug_toolbar_urls
from django.conf.urls.static import static
from . import settings
from women.views import page_not_found

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("women.urls")),
    path("users/", include("users.urls", namespace="users")),
] + debug_toolbar_urls()

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = page_not_found

admin.site.site_header = "Administration"
admin.site.index_title = "Famous Women of the World"
