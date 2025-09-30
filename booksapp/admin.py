from django.contrib import admin

from booksapp.models import Book


class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "price",
    )


admin.site.register(Book, BookAdmin)
