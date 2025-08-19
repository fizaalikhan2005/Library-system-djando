from django.shortcuts import get_object_or_404, redirect, render
from .models import Books

# Create your views here.
def home(request):
    books=Books.objects.all()
    context ={
        'books':books
    }
    return render(request, 'index.html', context)

def form(request):
    if request.method == 'POST':
        title = request.POST['title']
        author = request.POST['author']
        availability = request.POST['availability']  
        image = request.FILES.get('image')
        Books.objects.create(title=title, author=author, availability=availability, image=image)
        return redirect('home')
    
def detail(request,pk):
    books = get_object_or_404(Books, pk=pk)
    context ={
        'books': books
    }
    return render(request,'detail.html',context)