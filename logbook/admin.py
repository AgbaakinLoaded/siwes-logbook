from django.contrib import admin
from .models import User, LogEntry, Comment, Attachment

class CommentInline(admin.TabularInline):
    model = Comment
    extra = 1

class AttachmentInline(admin.TabularInline):
    model = Attachment
    extra = 1

class LogEntryAdmin(admin.ModelAdmin):
    list_display = ('student', 'entry_date', 'week_number')
    list_filter = ('student__username', 'week_number')
    search_fields = ('description', 'skills_learned', 'student__username')
    inlines = [CommentInline, AttachmentInline]

class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('username', 'role')
    list_filter = ('role',)
    search_fields = ('username',)

admin.site.register(User, UserProfileAdmin)
admin.site.register(LogEntry, LogEntryAdmin)
admin.site.register(Comment)
admin.site.register(Attachment)
