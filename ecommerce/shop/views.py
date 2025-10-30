from django.shortcuts import render
from django.views import View
from shop.models import Category
from shop.models import Product

# Create your views here.
class Categoryview(View):
    def get(self,request):
        c=Category.objects.all()
        context={'category':c}
        return render(request,'categories.html',context)

class ProductView(View):
    def get(self,request,i):
        c=Category.objects.get(id=i)
        context={'category':c}
        return render(request,'product.html',context)