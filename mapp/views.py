from Tools.scripts.finddiv import processdir
from django.contrib.admin.templatetags.admin_list import paginator_number
from django.shortcuts import render,redirect
from django.core.paginator import Paginator

# Create your views here.

from .models import Book
def createbook(request):

    if request.method == "POST":
        title=request.POST.get('title')
        price=request.POST.get('price')
        image = request.FILES.get('image')
        book=Book(title=title,price=price,image=image)
        book.save()
        return redirect('booklist')

    books = Book.objects.all()
    return render(request, 'book.html', {'books':books})
def listbook(request):
    books=Book.objects.all()
    paginator=Paginator(books,4)
    page_number=request.GET.get('page')
    try:
        page=paginator.get_page(page_number)
    except EmptyPage:
        page=paginator.page(page_number.num_pages)

    return render(request,'listbook.html' ,{'books':'books','page':page})
def details(request,book_id):
    book=Book.objects.get(id=book_id)
    return render(request,'details.html',{'book':book})
def update(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=="POST":
     book.title=request.POST.get('title')
     book.price=request.POST.get('price')
     book.image = request.FILES.get('image')
     book.quantity=request.POST.get('quantity')
     book.save()
     return redirect('booklist')
    return render(request,'update.html',{'book':book})
def delete(request,book_id):
    book=Book.objects.get(id=book_id)
    if request.method=="POST":
        book.delete()
        return redirect('booklist')
    return render(request,'delete.html',{'book':book})
def index(request):
    return render(request,'index.html')