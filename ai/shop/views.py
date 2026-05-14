from itertools import product

from django.shortcuts import render
from .models import Product

# Create your views here.
def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})
def delivery_form(request):
    return render(request, 'delivery_form.html')
 
