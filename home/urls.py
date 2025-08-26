from django.contrib import admin
from django.urls import path
from home import views

urlpatterns = [
    path("", views.index, name='home'),
    path("index.html", views.index, name='home'),
    path("login.html", views.login, name='login'),
    path("about.html", views.about, name='about'),
    path("cart.html", views.cart, name='cart'),
    path("checkout.html", views.checkout, name='checkout'),
    path("contact.html", views.contact, name='contact'),
    path("kids.html", views.kids, name='kids'),
    path("men.html", views.men, name='men'),
    path("shop.html", views.shop, name='shop'),
    path("shop_airjordan.html", views.shop_airjordan, name='shop_airjordan'),
    path("shop_single.html", views.shop_single, name='shop_single'),
    path("signup.html", views.signup, name='signup'),
    path("thankyou.html", views.thankyou, name='thankyou'),
    path("women.html", views.women, name='women')

]