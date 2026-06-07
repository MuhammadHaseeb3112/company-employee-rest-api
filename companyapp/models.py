from django.db import models

# Create your models here.

class Company(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    about = models.TextField()
    type = models.CharField(max_length=50, choices=(('Private', 'Private'), ('Public', 'Public'), ('Government', 'Government')))
    added_on = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    address = models.TextField(max_length=255, null=True, blank=True)
    company = models.ForeignKey(Company, related_name='employees', on_delete=models.CASCADE)
    position = models.CharField(max_length=100, choices=(('Manager', 'Manager'), ('Developer', 'Developer'), ('Designer', 'Designer'), ('QA', 'QA'), ('HR', 'HR')))
    hired_on = models.DateField()
    active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"