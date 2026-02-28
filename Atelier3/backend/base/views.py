from django.shortcuts import render
from django.views import View
# Create your views here.

class ProductView(View):
    def get(self,request):
        listeVoitures=["BMW","Mercedec","Renault","Fiat"]
        return render(request,"products.html",{"produits":listeVoitures})
class IndexView(View):
    def get(self,request):
        return render(request,"index.html")