from django.views.generic import DetailView, ListView

from booksapp.models import Book


class BookListView(ListView):
    model = Book
    template_name = "booksapp/book_list.html"
    context_object_name = "book_list"


class BookDetailView(DetailView):
    model = Book
    template_name = "booksapp/book_detail.html"
    context_object_name = "book"
