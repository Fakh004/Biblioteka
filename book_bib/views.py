from django.shortcuts import render, redirect, HttpResponse
from .models import Book, Category
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.contrib.auth import login, authenticate, logout

def book_list(request):
    books = Book.objects.all()
    print(books)
    categories = Category.objects.all()
    return render(request, 'book_list_veiws.html', {'books': books, 'categories': categories})

def book_detail_veiw(request, pk):
    book = Book.objects.get(pk=pk)
    if not book:
        return HttpResponse(f"Book with {pk} not found")
    return render(request, 'book_detail_veiws.html', {'book': book})

def property_delete_view(request, pk):
    book = Book.objects.filter(id=pk).first()
    if not book:
        return HttpResponse(f"Book with id {pk} not found")
    if request.method == "GET":
        return render(request, "confirm_delete.html", context={"book":book})
    elif request.method == "POST":
        book.delete()
        return redirect("book_list")

from django.shortcuts import render, redirect
from .models import Book, Category

def book_add(request):
    categories = Category.objects.all()  

    if request.method == "POST":
        book_name = request.POST.get("book_name")
        author = request.POST.get("author")
        category_id = request.POST.get("category")
        pages = request.POST.get("pages")
        description = request.POST.get("description")
        reyting = request.POST.get("reyting")
        image = request.FILES.get("image")
        try:
            category = Category.objects.get(pk=category_id)
        except Category.DoesNotExist:
            return render(request, "add_book.html", {"categories": categories, "error": "Category does not exist"})

        Book.objects.create(
            book_name=book_name,
            author=author,
            category=category,
            pages=pages,
            description=description,
            reyting=reyting,
            image=image
        )
        return redirect("book_list") 

    return render(request, "add_book.html", {"categories": categories})

def book_edit(request, pk):
    book = Book.objects.get(pk=pk)
    categories = Category.objects.all()

    if request.method == "POST":
        book.book_name = request.POST.get("book_name")
        book.author = request.POST.get("author")
        category_id = request.POST.get("category")
        book.pages = request.POST.get("pages")
        book.description = request.POST.get("description")
        book.reyting = request.POST.get("reyting")
        image = request.FILES.get("image")

        try:
            category = Category.objects.get(pk=category_id)
            book.category = category
        except Category.DoesNotExist:
            return render(request, "edit_book.html", {"book": book, "categories": categories, "error": "Category does not exist"})

        if image:
            book.image = image

        book.save()
        return redirect("book_list")

    return render(request, "edit_book.html", {"book": book, "categories": categories})

def register_view(request):
    if request.method == "GET":
        return render(request, "register.html")
    elif request.method == "POST":
        username = request.POST.get("username", None)
        email = request.POST.get("email", None)
        password = request.POST.get("password", None)
        confirm = request.POST.get("confirm_password", None)
        if not username or not password or not email:
            return render(request, "register.html", {
                "username": username,
                "email": email,
                "error": "All fields are required."})
        if password != confirm:
            return render(request, "register.html", {
                "username": username,
                "email": email,
                "error": "Passwords do not match."})
        hash_password = make_password(password)
        user= User.objects.filter(username=username).first()
        if user:
            return render(request, "register.html", {
                "username": username,
                "email": email,
                "error": "Username already exists."})
        user = User(
            username=username,
            email=email,
            password=hash_password
        )
        user.save()
        return redirect("login")


def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")
    elif request.method == "POST":
        username = request.POST.get("username", None)
        password = request.POST.get("password", None)
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect("book_list")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})


def logout_view(request):
    if request.method == "GET":
        return render(request, "logout.html")
    elif request.method == "POST":
        logout(request)
        return redirect("book_list")