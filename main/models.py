from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=255)
    year = models.DateField(blank=True, null=True)
    country = models.CharField(max_length=255)
    
    def __str__(self):
        return self.name
    
class Book(models.Model):
    title = models.CharField(max_length=255)
    desc = models.TextField()
    genre = models.CharField(max_length=255, blank=True, null=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    published_year = models.SmallIntegerField()
    
    def __str__(self):
        return self.title
    
class Article(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    publication_date = models.DateField(blank=True, null=True)
    views = models.IntegerField(default=0)

    def __str__(self):
        return self.title