from django.contrib import admin
from .models import Article, Author, Book

admin.site.register([Article, Author, Book])
