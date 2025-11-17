from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.db.models import Q
from django.views.generic import DetailView, ListView

from booksapp.models import Book


class BookListView(LoginRequiredMixin, ListView):
    model = Book
    template_name = "booksapp/book_list.html"
    context_object_name = "book_list"
    login_url = "account_login"


class BookDetailView(LoginRequiredMixin, PermissionRequiredMixin, DetailView):
    model = Book
    template_name = "booksapp/book_detail.html"
    context_object_name = "book"
    login_url = "account_login"

    permission_required = "booksapp.special_status"
    queryset = Book.objects.all().prefetch_related("reviews__author")


class SearchResultsView(ListView):
    model = Book
    context_object_name = "book_list"
    template_name = "booksapp/search_results.html"

    def get_queryset(self):
        query = self.request.GET.get("q")
        return Book.objects.filter(Q(title__icontains=query) | Q(title__icontains=query))
