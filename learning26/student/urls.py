from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.studentHome),
    path("dashbord/", views.studentDashbord),
    path("servicesList/", views.serviceList, name="servicesList"),
    path("createService/", views.createService, name="createService"),
    path("delete/<int:id>/", views.deleteservice, name="deleteservice"),

]
