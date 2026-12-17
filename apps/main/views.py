from django.http import HttpResponse
from django.shortcuts import render



def home(request):

    # return HttpResponse('Hello world')
    # return HttpResponse('<h1> Hellow World </h1>')
    return render (request,'home.html')
    # return render (request,'taskHome.html')