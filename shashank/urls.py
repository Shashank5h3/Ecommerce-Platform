from django.urls import path
from.import views

urlpatterns = [
    path('',views.base, name='base'),
    path('womens',views.womens, name='womens'),
    path('header',views.header, name='header'),
    path('mens',views.mens, name='mens'),
    path('accessories',views.accessories, name='accessories'),
    path('allproducts',views.allproducts, name='allproducts'),
    path('desc',views.desc, name='desc'),
    path('register',views.register, name='register'),
]