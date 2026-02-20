from django.shortcuts import render
from .models import Product

def home(request):
    sale_only = request.GET.get("sale")
    
    if sale_only:
        products = Product.objects.filter(is_sale=True)
    else:
        products = Product.objects.all()

    return render(request, "main/home.html", {"products": products})