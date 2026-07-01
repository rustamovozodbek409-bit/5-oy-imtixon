from django.shortcuts import render

from .models import Author, Record

def home_page(request):
    authors = Author.objects.all()
    
    return render(
        request=request,
        template_name= "home_page.html",
        context={"authors": authors}
    )

def record_page(request):
    records = Record.objects.all()
    
    return render(
        request=request,
        template_name= "record_page.html",
        context={"records": records}
    )