from django.contrib import admin
from .models import Person, Job

# Inline view: Show People under each Job
class PersonInline(admin.TabularInline):
    model = Person
    extra = 1
    fields = ('name', 'age', 'email', 'address', 'phone_number')
    show_change_link = True


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'department', 'salary_range')
    search_fields = ('title', 'department')
    list_filter = ('department',)
    inlines = [PersonInline]


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'age', 'email', 'job')
    search_fields = ('name', 'email', 'job__title')
    list_filter = ('age', 'job__department')
    ordering = ('id',)
    list_per_page = 20
