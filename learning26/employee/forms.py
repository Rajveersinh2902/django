from django import forms
from .models import Employee
from .models import Course
from .models import Subject, Student
 

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee   # ✅ correct spelling
        fields = '__all__'

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course   # ✅ correct spelling
        fields = '__all__'

class SubjectForm(forms.ModelForm):   # 🔁 renamed CourseForm → SubjectForm
    class Meta:
        model = Subject
        fields = "__all__"


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"