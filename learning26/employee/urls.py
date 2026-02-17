from . import views
from django.urls import path
urlpatterns = [
    path('employeeList/',views.employeeList,name="employeelist"),
    path('employeeFilter/',views.employeeFilter),
    path('createemployee/',views.createEmployee),
    path('createemployeeWithForm/',views.createEmployeeWithForm,name="createemployeewithform"),
    path('createCourse/',views.createCourse),
    path("add-student/", views.addStudent, name="add_student"),
    path("add-subject/", views.addSubject, name="add_subject"),
    path("deleteemployee/", views.deleteEmployee, name="deleteemployee"),
    path("deleteemployee/<int:id>/", views.deleteEmployee, name="deleteemployee"),
    path("filteremployee/", views.filterEmployee, name="filteremployee"),
    path("sortemployees/<int:id>/", views.sortemployees, name="sortemployees"),
    path("updateemployee/<int:id>/", views.updateEmployee, name="updateemployee"),
    

]
