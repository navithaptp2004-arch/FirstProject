from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def biryani(request):
    return HttpResponse('iam preparing biryani')
def food(request):
    return render(request,'food.html')

