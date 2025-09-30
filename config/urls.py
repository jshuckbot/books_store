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
