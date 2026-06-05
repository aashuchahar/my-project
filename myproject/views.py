from django.http import HttpResponse

from django.shortcuts import render

def contact(request):
    return HttpResponse (request,"welcome to my project")

def course(request,code):
    return HttpResponse(request,code)    

def home(request):
    info={
        'title':'home page',
        
    }
    return render(request,"index.html",info)

