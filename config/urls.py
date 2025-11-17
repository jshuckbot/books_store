from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin, auth
from django.urls import include, path

urlpatterns = [
    # Админка Django
    path("admin/", admin.site.urls),
    # Управление пользователями
    # path("accountsapp/", include("django.contrib.auth.urls")),
    path("accountsapp/", include("allauth.urls")),
    # Локальные приложения
    # path("accountsapp/", include("accountsapp.urls")),
    path("booksapp/", include("booksapp.urls")),
    path("", include("pagesapp.urls")),
]

if settings.DEBUG:
    import debug_toolbar

    urlpatterns = [
        path("__debug__/", include(debug_toolbar.urls)),
    ] + urlpatterns
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
