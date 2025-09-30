from django.urls import path

from booksapp.views import BookListView

urlpatterns = [path("", BookListView.as_view(), name="book_list")]
