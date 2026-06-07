from django.contrib import admin
from .models import Company, Employee

# Custom admin for Company
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'type', 'added_on', 'active')
    search_fields = ('name', 'location', 'type')
    list_filter = ('type', 'active')

# Custom admin for Employee
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'company', 'position', 'hired_on', 'active')
    search_fields = ('first_name', 'last_name', 'email', 'company__name', 'position')
    list_filter = ('company', 'active')

# Register models with custom admin
admin.site.register(Company, CompanyAdmin)
admin.site.register(Employee, EmployeeAdmin)
