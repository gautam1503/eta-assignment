from django.contrib import admin
from .models import Leave

@admin.register(Leave)
class LeaveAdmin(admin.ModelAdmin):
    list_display = ['user', 'reason', 'start_date', 'end_date', 'status', 'applied_at']
    list_filter = ['status', 'start_date', 'applied_at']
    search_fields = ['user__username', 'user__email', 'reason']
    readonly_fields = ['applied_at']
    date_hierarchy = 'applied_at'
    
    actions = ['approve_leaves', 'reject_leaves']
    
    def approve_leaves(self, request, queryset):
        updated = queryset.update(status='approved')
        self.message_user(request, f'{updated} leave requests were approved.')
    approve_leaves.short_description = "Approve selected leaves"
    
    def reject_leaves(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} leave requests were rejected.')
    reject_leaves.short_description = "Reject selected leaves"
