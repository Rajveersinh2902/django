from django.shortcuts import redirect, render
from .forms import UserForm
from .models import User
from django.contrib.auth import login
# Create your views here.

def register(request):
    if request.method == 'POST':
        form = UserForm(request.POST or None)
        if form.is_valid():
            form.save()
            #user = User.objects.get(username=form.cleaned_data.get('username'))
            #login(request, user)
            return redirect('employeeList')
    else:
        form = UserForm()
    return render(request, 'core/register.html', {'form': form})
