from django.contrib import admin
from .models import Resource

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'subscription_level', 'created_at')
    list_filter = ('subscription_level',)
    search_fields = ('title', 'description')
