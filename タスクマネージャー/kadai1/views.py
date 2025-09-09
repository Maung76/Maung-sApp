from django.shortcuts import render
from django.http import HttpResponse
import random
def index(request):
    return render(request,'kadai1/index.html')
    

