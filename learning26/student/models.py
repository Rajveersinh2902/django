from django.db import models


# --------------------
# Student Model
# --------------------
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()

    class Meta:
        db_table = "student"

    def __str__(self):
        return self.name


# --------------------
# Product Model
# --------------------
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()

    class Meta:
        db_table = "product"

    def __str__(self):
        return self.name


# --------------------
# StudentProfile Model
# --------------------
class StudentProfile(models.Model):

    HOBBIES = (
        ("reading", "Reading"),
        ("travel", "Travel"),
        ("music", "Music"),
    )

    studentId = models.OneToOneField(Student, on_delete=models.CASCADE)
    studentHobbies = models.CharField(max_length=100, choices=HOBBIES)
    studentAddress = models.CharField(max_length=100)
    studentPhone = models.CharField(max_length=10)
    studentGender = models.CharField(max_length=10)
    studentDOB = models.DateField()

    class Meta:
        db_table = "student_profile"

    def __str__(self):
        return self.studentId.name


# --------------------
# Category Model
# --------------------
class Category(models.Model):
    categoryName = models.CharField(max_length=100)
    categoryDescription = models.TextField()
    categoryStatus = models.BooleanField(default=True)

    class Meta:
        db_table = "category"

    def __str__(self):
        return self.categoryName


# --------------------
# Service Model
# --------------------
class Service(models.Model):
    serviceName = models.CharField(max_length=100)
    servicePrice = models.IntegerField()
    serviceDescription = models.TextField()
    discount = models.IntegerField(null=True, blank=True)
    serviceStatus = models.BooleanField(default=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="services",
        null=True,
        blank=True,
    )

    class Meta:
        db_table = "service"

    def __str__(self):
        return self.serviceName

