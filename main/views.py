from django.shortcuts import render, get_object_or_404
from .models import Category, Product

def home(request):
    """Главная страница"""
    categories = Category.objects.all()
    return render(request, 'main/home.html', {'categories': categories})

def category_detail(request, slug):
    """Страница категории"""
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, is_available=True)
    return render(request, 'main/category.html', {
        'category': category,
        'products': products
    })

def product_detail(request, slug):
    """Страница товара"""
    product = get_object_or_404(Product, slug=slug)
    return render(request, 'main/product.html', {'product': product})