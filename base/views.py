
from itertools import product
from django.shortcuts import render,redirect
from .models import CartModel, Products
from django.db.models import Q

# Create your views here.
def home(request):

    #search operation if there are no records present
    nomatch = False

    if 'q' in request.GET:
        q = request.GET['q']
        all_products = Products.objects.filter(Q(pname__icontains = q) | Q(pdesc__icontains = q))
        # print(len(all_products))
        if len(all_products) == 0:
            nomatch = True
    elif 'cat' in request.GET:
        cat=request.GET['cat']
        all_products = Products.objects.filter(pcategory=cat)

    else:
        all_products = Products.objects.all()

    category = [] #empty
    # a = Products.objects.all()
    for i in Products.objects.all():
        if i.pcategory not in category: #mobile,sports,
            category+=[i.pcategory] 
        


    return render(request,'home.html',{'all_products':all_products,'nomatch':nomatch,'category':category})


def addtocart(request,pk):
    product = Products.objects.get(id=pk)

    CartModel.objects.create(
        pname = product.pname,
        price = product.price,
        pcategory = product.pcategory,
        quantity = 1,
        totalprice = product.price,
        host = request.user
    )
    return redirect('home')

def cart(request):
    return render(request,'cart.html')