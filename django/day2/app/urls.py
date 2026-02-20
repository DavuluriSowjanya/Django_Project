from django.urls import path
from.views import home,about,contact
urlpatterns=[
    path("",home),
    path("about/",about),
    path("contact/",contact)

]
#if the path is empty in that port number will be avaliable i.e
#http://127.0.0.1:8000/(djnago server)
#http://127.0.0.1:3306/(local sql server)
#http://127.0.0.1:5173/(react server)
#server is nothing but small laptop it an be n no.of servers at a time in local