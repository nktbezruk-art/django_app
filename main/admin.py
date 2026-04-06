from django.contrib import admin
from .models import Task


# Register your models here.
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'completed', 'created')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('completed', 'created')
    search_fields = ('title',)
