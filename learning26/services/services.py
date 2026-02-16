from .models import Service

def get_all_services():
    return Service.objects.all()

def get_service(service_id):
    return Service.objects.get(id=service_id)

def create_service(form):
    return form.save()

def update_service(form):
    return form.save()

def delete_service(service_id):
    service = Service.objects.get(id=service_id)
    service.delete()
