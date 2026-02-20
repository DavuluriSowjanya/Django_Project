from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Employees
# Create your views here.
def home(req):
    return HttpResponse("home view")

@api_view(["POST"])
def add_employee(req):
    print(req.data,"datafromclient")
    n=req.data.get("name")
    a=req.data.get("age")
    e=req.data.get("email")
    d=req.data.get("dept")
    s=req.data.get("salary")
    Employees.objects.create(name=n,age=a,email=e,dept=d,salary=s)
    #print(n,"name")
    return Response("add emp sucessfully....")
@api_view(["GET"])
def get_employees(req):
    allEmpData=Employees.objects.all().values()
    return Response({"employees":allEmpData})

@api_view(["GET"])
def get_employee(req):
    singleEmpData=Employees.objects.get(id=1)
    return Response({"employees":singleEmpData})