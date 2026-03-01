from django.shortcuts import render

# Create your views here.

from django.http import HttpResponse
from .models import TestProduct

def insert_test_data(request):
    TestProduct.objects.create(
        name="Laptop",
        price=50000
    )
    return HttpResponse("Inserted into PostgreSQL")



def view_test_data(request):
    data = TestProduct.objects.all()
    output = ""
    for i in data:
        output += f"{i.name} - {i.price} <br>"
    return HttpResponse(output)

def template(request):
    return render(request,"index.html")


