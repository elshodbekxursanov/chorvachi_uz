from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Ad, Favorite, Category
from .forms import AdForm, RegisterForm


def home(request):
    ads = Ad.objects.all().order_by('-created_at')

    search = request.GET.get('search')
    category = request.GET.get('category')

    if search:
        ads = ads.filter(title__icontains=search)

    if category:
        ads = ads.filter(category_id=category)

    categories = Category.objects.all()

    return render(request, 'home.html', {
        'ads': ads,
        'categories': categories
    })


def detail(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    return render(request, 'detail.html', {'ad': ad})


@login_required
def create_ad(request):
    form = AdForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        ad = form.save(commit=False)
        ad.user = request.user
        ad.save()
        return redirect('/')
    return render(request, 'create.html', {'form': form})


def register_view(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('/')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/')
        return render(request, 'login.html', {'error': 'Xato login'})

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/')


def add_favorite(request, pk):
    ad = get_object_or_404(Ad, pk=pk)
    Favorite.objects.get_or_create(user=request.user, ad=ad)
    return redirect('/')


def favorites(request):
    favs = Favorite.objects.filter(user=request.user)
    return render(request, 'favorites.html', {'favs': favs})