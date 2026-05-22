from django.shortcuts import render
from .models import Product

def product_list(request):
    products = Product.objects.all()   # retrieve all products
    return render(request, 'product_list.html', {'products': products})
