from django.shortcuts import render

# Create your views here.

def studentHome(request):
    return render(request,"student/studentHome.html")
def studentDashbord(request):
    student = {"name":"Rajveersinh","age":23,"city":"DevbhumiDwarka" }
    return render(request,"student/studentDashbord.html",student)