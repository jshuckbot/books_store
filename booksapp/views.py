from django.views.generic import ListView

from booksapp.models import Book


class BookListView(ListView):
    model = Book
    template_name = "booksapp/book_list.html"
    context_object_name = "book_list"
