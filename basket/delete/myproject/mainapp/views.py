from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import Product
from .cart import Cart

def index(request):
    template = 'mainapp/index.html'
    context = {
        'products': Product.objects.all()
    }
    return render(request, template, context)


def product_detail(request, product_id):
    template = 'mainapp/product_detail.html'
    context = {
        'product': Product.objects.get(id=product_id)
    }
    return render(request, template, context)

@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = Product.objects.get(id=product_id)
    if 'quantity' in request.POST:
        if 'update' in request.POST:
            cart.add(product=product, quantity=request.POST['quantity'], update_quantity=request.POST['update'])
        else:
            cart.add(product=product, quantity=request.POST['quantity'])
    elif 'quantity' not in request.POST and 'update' in request.POST:
        cart.add(product=product, update_quantity=request.POST['update'])
    else:
        cart.add(product=product)
    return redirect('/cart/detail/')

def cart_remove(request, product_id):
    cart = Cart(request)
    product = Product.objects.get(id=product_id)
    cart.remove(product)
    return redirect('/cart/detail/')

def cart_detail(request):
    template = 'mainapp/cart_detail.html'
    context = {
        'cart': Cart(request)
    }
    return render(request, template, context)


def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    return redirect('cart_detail')



@require_POST
def cart_add(request, product_id):
    cart = Cart(request)
    product = Product.objects.get(id=product_id)

    quantity = int(request.POST.get('quantity', 1))
    update = request.POST.get('update', False)

    cart.add(product=product, quantity=quantity, update_quantity=update)

    return redirect('/cart/detail/')
