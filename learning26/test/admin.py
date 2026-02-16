from django.contrib import admin
from .models import Profile, Category, Transaction, Budget, SavingsGoal

admin.site.register(Profile)
admin.site.register(Category)
admin.site.register(Transaction)
admin.site.register(Budget)
admin.site.register(SavingsGoal)


# Register your models here.
