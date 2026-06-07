from django.db import models

class Job(models.Model):
    title = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary_range = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.title} ({self.department})"


class Person(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    email = models.EmailField(unique=True, null=True)
    address = models.CharField(max_length=255, null=True, blank=True)
    phone_number = models.CharField(max_length=200, null=True)
    job = models.ForeignKey(Job, on_delete=models.SET_NULL, null=True, blank=True, related_name='employees')

    def __str__(self):
        return self.name
