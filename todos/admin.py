from django.contrib import admin 
from .models import Task

# Register your models here.
# admin.site.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'completed', 'created_at')
    list_filter = ('completed', 'created_at')
    search_fields = ('title', 'description')
    
admin.site.register(Task, TaskAdmin)

