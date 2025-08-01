from django.shortcuts import render

# Create your views here.
def base(request):
    return render(request, 'base.html')
def womens(request):
    return render(request,'womens.html')
def header(request):
    return render(request,'header.html')
def mens(request):
    return render(request,'mens.html')
def accessories(request):
    return render(request,'accessories.html')
def allproducts(request):
    return render(request,'allproducts.html')
def desc(request):
    return render(request, 'desc.html')
def register(request):
    return render(request,'register.html')