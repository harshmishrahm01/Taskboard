from django.contrib import admin
from .models import Task, Note

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """Admin configuration for the Task model"""
    list_display = ('title', 'user', 'completed', 'created_at')
    list_filter = ('completed', 'created_at', 'user')
    search_fields = ('title', 'user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    """Admin configuration for the Note model"""
    list_display = ('get_short_content', 'user', 'has_image', 'created_at')
    list_filter = ('created_at', 'user')
    search_fields = ('content', 'user__username')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    
    def get_short_content(self, obj):
        """Display a truncated version of the note content"""
        return obj.content[:50] + ('...' if len(obj.content) > 50 else '')
    get_short_content.short_description = 'Content'
    
    def has_image(self, obj):
        """Display whether the note has image attached"""
        return bool(obj.image)
    has_image.boolean = True
    has_image.short_description = 'Has Image'
