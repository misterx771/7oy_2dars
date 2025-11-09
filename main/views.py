from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Author, Book, Article


# ---------------------- AUTHOR ----------------------
@api_view(['GET','POST','PUT','PATCH','DELETE'])
def author(request):
    if request.method == 'GET':
        data = {}
        authors = Author.objects.all()
        for a in authors:
            data[a.id] = {
                "name": a.name,
                "year": a.year,
                "country": a.country,
            }
        return Response(data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        name = request.POST.get('name')
        year = request.POST.get('year')
        country = request.POST.get('country')
        
        a = Author.objects.create(
            name=name,
            year=year, 
            country=country
        )
        
        return Response({'message': f'{a.name} created', 'id': a.id}, status=status.HTTP_201_CREATED)

    if request.method == 'PUT':
        a = get_object_or_404(Author, pk=request.POST.get('id'))
        a.name = request.POST.get('name','')
        a.year = request.POST.get('year','')
        a.country = request.POST.get('country','')
        
        a.save()
        
        return Response({'message': f'{a.name} updated'}, status=status.HTTP_200_OK)

    if request.method == 'PATCH':
        a = get_object_or_404(Author, pk=request.POST.get('id'))
        
        name = request.POST.get('name')
        year = request.POST.get('year')
        country = request.POST.get('country')
        
        if name: a.name = name
        if year: a.year = year
        if country: a.country = country
        
        a.save()
        
        return Response({'message': f'{a.name} updated'}, status=status.HTTP_200_OK)

    if request.method == 'DELETE':
        a = get_object_or_404(Author, pk=request.POST.get('id'))
        
        a.delete()
        return Response({'message': 'Author deleted'}, status=status.HTTP_204_NO_CONTENT)


# ---------------------- BOOK ----------------------
@api_view(['GET','POST','PUT','PATCH','DELETE'])
def book(request):
    if request.method == 'GET':
        books = Book.objects.all()
        data = {}
        for b in books:
            data[b.id] = {
                "title": b.title,
                "desc": b.desc,
                "genre": b.genre,
                "author": b.author.name,
                "published_year": b.published_year,
            }
            
        return Response(data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        b = Book.objects.create(
            title=request.POST.get('title'),
            desc=request.POST.get('desc'),
            genre=request.POST.get('genre'),
            author_id=request.POST.get('author'),
            published_year=request.POST.get('published_year')
        )
        
        return Response({'message': f'{b.title} created', 'id': b.id}, status=status.HTTP_201_CREATED)

    if request.method == 'PUT':
        b = get_object_or_404(Book, pk=request.POST.get('id'))
        
        b.title = request.POST.get('title','')
        b.desc = request.POST.get('desc','')
        b.genre = request.POST.get('genre','')
        b.author = request.POST.get('author','')
        b.published_year = request.POST.get('published_year','')
        
        b.save()
        
        return Response({'message': f'{b.title} updated'}, status=status.HTTP_200_OK)

    if request.method == 'PATCH':
        b = get_object_or_404(Book, pk=request.POST.get('id'))
        
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        genre = request.POST.get('genre')
        author_id = request.POST.get('author')
        published_year = request.POST.get('published_year')
        
        if title: b.title = title
        if desc: b.desc = desc
        if genre: b.genre = genre
        if author_id: b.author = author_id
        if published_year: b.published_year = published_year
        
        b.save()
        
        return Response({'message': f'{b.title} updated'}, status=status.HTTP_200_OK)

    if request.method == 'DELETE':
        b = get_object_or_404(Book, pk=request.POST.get('id'))
        b.delete()
        return Response({'message': 'Book deleted'}, status=status.HTTP_204_NO_CONTENT)


# ---------------------- ARTICLE ----------------------
@api_view(['GET','POST','PUT','PATCH','DELETE'])
def article(request):
    if request.method == 'GET':
        articles = Article.objects.all()
        data = {}
        for a in articles:
            data[a.id] = {
                "title": a.title,
                "content": a.content,
                "book": a.book.title,
                "publication_date": a.publication_date,
                "views": a.views,
            }
        return Response(data, status=status.HTTP_200_OK)

    if request.method == 'POST':
        a = Article.objects.create(
            
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            book_id=request.POST.get('book'),
            publication_date=request.POST.get('publication_date'),
            views=0
        )
        
        return Response({'message': f'{a.title} created', 'id': a.id}, status=status.HTTP_201_CREATED)

    if request.method == 'PUT':
        a = get_object_or_404(Article, pk=request.POST.get('id'))
        a.title = request.POST.get('title','')
        a.content = request.POST.get('content','')
        a.book = request.POST.get('book','')
        a.publication_date = request.POST.get('publication_date','')
        a.views = request.POST.get('views',0)
        a.save()
        
        return Response({'message': f'{a.title} updated'}, status=status.HTTP_200_OK)

    if request.method == 'PATCH':
        a = get_object_or_404(Article, pk=request.POST.get('id'))
        title = request.POST.get('title')
        content = request.POST.get('content')
        book_id = request.POST.get('book')
        publication_date = request.POST.get('publication_date')
        views = request.POST.get('views')
        
        if title: a.title = title
        if content: a.content = content
        if book_id: a.book = book_id
        if publication_date: a.publication_date = publication_date
        if views: a.views = views
        
        a.save()
        
        return Response({'message': f'{a.title} updated'}, status=status.HTTP_200_OK)

    if request.method == 'DELETE':
        a = get_object_or_404(Article, pk=request.POST.get('id'))
        a.delete()
        
        return Response({'message': 'Article deleted'}, status=status.HTTP_204_NO_CONTENT)
