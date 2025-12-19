from django.contrib import admin
from .models import Subject, Topic, Resource

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "created_at")
    search_fields = ("name",)

@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("name", "subject", "difficulty_level", "created_at")
    list_filter = ("subject", "difficulty_level")
    search_fields = ("name",)

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "topic", "resource_type", "difficulty_level", "estimated_time_minutes")
    list_filter = ("topic", "resource_type", "difficulty_level")
    search_fields = ("title",)

