from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Cart
from django.http import HttpResponse

# Create your views here.


def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    context = {
            "product" : product
            }
    return render(request, 'catalog/product_detail.html', context)


def home(request):
    products = Product.objects.all()
    context = {'products' : products}
    return render(request, 'catalog/home.html', context)


def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    item, created = Cart.objects.get_or_create(product=product)

    if not created:
        item_quantity += 1
        item.save()
    return redirect('cart')


def cart(request):
    items = Cart.objects.all()
    total = sum(item.subtotal() for item in items)

    context = {
        'items': items, 
         'total': total 
    }
    return render(request, 'catalog/cart.html', context)