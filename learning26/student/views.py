from django.shortcuts import redirect, render, get_object_or_404
from .models import Service
from .forms import ServiceForm      

# Home
def studentHome(request):
    return render(request,"student/studentHome.html")

def studentDashbord(request):
    student = {"name":"Rajveersinh","age":23,"city":"DevbhumiDwarka"}
    return render(request,"student/studentDashbord.html", student)

# Service List
def serviceList(request):
    services = Service.objects.all()
    return render(request, "student/serviceList.html", {"services": services})

# Create Service
def createService(request):
    if request.method == 'POST':
        form = ServiceForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("servicesList")
        else:
            # ❌ ERROR MESSAGE
            return render(request, 'student/createService.html', {
                'form': form,
                'error': "All fields are required!"
            })
    else:
        form = ServiceForm()

    return render(request, 'student/createService.html', {'form': form})

# Delete Service
def deleteservice(request, id):
    service = get_object_or_404(Service, id=id)

    if request.method == "POST":
        service.delete()
        return redirect("servicesList")

    return redirect("servicesList")
