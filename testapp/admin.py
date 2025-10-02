from django.contrib import admin
from testapp.models import ToDo
class ToDoAdmin(admin.ModelAdmin):
    list_display = ['id','task']
admin.site.register(ToDo,ToDoAdmin)