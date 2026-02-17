from django.shortcuts import render,HttpResponse,redirect
from .models import Employee
from .forms import EmployeeForm
from .forms import  CourseForm
from .forms import SubjectForm, StudentForm

# Create your views here.
def employeeList(request):
   # employees = Employee.objects.all()
    employees = Employee.objects.all().values().order_by("id").values()
   # employees = Employee.objects.all().values_list()
    print(employees)
    return render(request,'employee/employeeList.html',{"employees":employees}) 

def employeeFilter(request): 
    employee = Employee.objects.filter(name="raj").values()
    employee2 = Employee.objects.filter(post="developer").values()
    employee3 = Employee.objects.filter(name="raj", post="developer").values()
    employee4 = Employee.objects.filter(age__gt=23).values() 
    employee5 = Employee.objects.filter(age__gte=23).values()
    employee6 = Employee.objects.filter(post__exact="developer").values()
    employee7 = Employee.objects.filter(post__iexact="developer").values()
    employee8 = Employee.objects.filter(name__contains="r").values()
    employee9 = Employee.objects.filter(name__icontains="R").values()
    employee10 = Employee.objects.filter(name__startswith="R").values()
    employee11 = Employee.objects.filter(name__endswith="R").values()
    employee12 = Employee.objects.filter(name__istartswith="R").values()
    employee13 = Employee.objects.filter(name__iendswith="R").values()
    employee14 = Employee.objects.filter(name__in=["raj","ravi"]).values()
    employee15 = Employee.objects.filter(age__range=[22,23]).values()
    employee16 = Employee.objects.order_by("age").values()
    employee17 = Employee.objects.order_by("-age").values()
    employee18 = Employee.objects.order_by("-salary").values()






    print("query 1", employee)
    print("qurey 2",employee2)
    print("query 3", employee3)
    print("query 4", employee4)
    print("query 5", employee5)
    print("query 6", employee6)
    print("query 7", employee7)
    print("query 8", employee8)
    print("query 9", employee9)
    print("query 10", employee10)
    print("query 11", employee11)
    print("query 12", employee12)
    print("query 13", employee13)
    print("query 14", employee14)
    print("query 15", employee15)
    print("query 16", employee16)
    print("query 17", employee17)
    print("query 18", employee18)

    return render(request, 'employee/employeeFilter.html', {'employees': employee})

def createEmployee(requeat):
    Employee.objects.create(name="ajay",age=23,salary=230000,join_date="2022-02-21",post="Developer")
    return HttpResponse("Employee Created...")

def createEmployeeWithForm(request):
    print(request.method)

    if request.method == "POST":
        form = EmployeeForm(request.POST)

        if form.is_valid():          # ✅ VALIDATION REQUIRED
            form.save()
            return redirect("employeelist")
    else:
        form = EmployeeForm()

    return render(request, 'employee/createEmployeeForm.html', {"form": form})

    

def createCourse(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        form.save()
        return HttpResponse("Course Create")   # URL name
    else:
        form = CourseForm()

    return render(request, "employee/createCourse.html", {"form": form})

# Create Subject
def addSubject(request):     # 🔁 renamed addCourse → addSubject
    if request.method == "POST":
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("addstudent")
    else:
        form = SubjectForm()
        return render(request, "employee/addSubject.html", {"form": form})


# Create Student
def addStudent(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("addsubject")
    else:
        form = StudentForm()
        return render(request, "employee/addStudent.html", {"form": form})
    
def deleteEmployee(request,id):
    print("id from url =",id)
    print("delete employee")
    Employee.objects.filter(id=id).delete()
    #return HttpResponse("Employee Delete...")
    return redirect("employeelist")

def filterEmployee(request):
    print("filter employee called...")
    employees = Employee.objects.filter(age__gt=22).values()
    print("filter employee =", employees)
    return render(request,'employee/employeeFilter.html',{"employees":employees})


def sortemployees(request, id):
    print("sort id =", id)

    # ASCENDING
    if id == 1:
        employees = Employee.objects.order_by("age")   # asc
        print("ASC ORDER")

    # DESCENDING
    elif id == 2:
        employees = Employee.objects.order_by("-age")  # desc
        print("DESC ORDER")

    else:
        employees = Employee.objects.all()

    # ✅ ALWAYS RETURN RESPONSE
    return render(request, "employee/employeeList.html", {"employees": employees})

def updateEmployee(request, id):
    employee = Employee.objects.get(id=id)

    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect("employeelist")
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employee/updateEmployee.html', {"form": form})
  