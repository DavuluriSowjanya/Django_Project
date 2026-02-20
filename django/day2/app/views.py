from django.shortcuts import render
#from django.http import HttpResponse
from django.http import JsonResponse



# Create your views here.
def home(request):
    return HttpResponse("home view")



# def about(request):
#     return HttpResponse("about view")
# def contact(request):
#     return HttpResponse("contact view")

# def home(request):
#     return HttpResponse("home view")
# def about(request):
#     return JsonResponse({"name":"sowji","age":22,"occupation":"student"})
# def contact(request):
#     return JsonResponse({"contact":567890234})
def about(request):
  return render(request,"about.html")



def contact(request):
  return render(request,"contact.html")