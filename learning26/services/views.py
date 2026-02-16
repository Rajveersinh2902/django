from django.shortcuts import render, redirect, get_object_or_404
from .forms import ServiceForm
from . import services


# LIST
def service_list(request):
    data = services.get_all_services()
    return render(request, "services/list.html", {"data": data})


# CREATE
def service_create(request):
    if request.method == "POST":
        form = ServiceForm(request.POST)
        if form.is_valid():
            services.create_service(form)
            return redirect("service_list")
    else:
        form = ServiceForm()

    return render(request, "services/create.html", {"form": form})


# UPDATE
def service_update(request, id):
    obj = get_object_or_404(services.get_all_services(), id=id)

    if request.method == "POST":
        form = ServiceForm(request.POST, instance=obj)
        if form.is_valid():
            services.update_service(form)
            return redirect("service_list")
    else:
        form = ServiceForm(instance=obj)

    return render(request, "services/update.html", {"form": form})


# DELETE
def service_delete(request, id):
    services.delete_service(id)
    return redirect("service_list")

