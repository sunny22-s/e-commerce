from django.urls import  path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('addtocart/<int:pk>',addtocart,name='addtocart'),
    path('cart/',cart,name='cart')
]