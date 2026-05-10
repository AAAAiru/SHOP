from django.shortcuts import render
from .models import Goods

def index(request):
    goods = Goods.objects.all()
    return render(request, 'index.html', {"goods": goods})

def detail(request, id):
    good = Goods.objects.get(id=id)
    return render(request, 'detail.html', {"good": good})