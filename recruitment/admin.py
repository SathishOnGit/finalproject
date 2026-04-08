from django.contrib import admin
from .models import (UserProfile, JobSeekerProfile, EmployerProfile,
                     JobCategory, Job, Application, SavedJob, Notification)


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'location', 'created_at']
    list_filter = ['role']
    search_fields = ['user__username', 'user__email']


@admin.register(JobSeekerProfile)
class JobSeekerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'job_title', 'experience_years', 'current_company']
    search_fields = ['user__username', 'skills']


@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'user', 'industry', 'company_size']
    search_fields = ['company_name', 'industry']


@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'employer', 'location', 'job_type', 'is_active', 'is_featured', 'created_at']
    list_filter = ['job_type', 'experience_level', 'is_active', 'is_featured', 'category']
    search_fields = ['title', 'description', 'skills_required']
    list_editable = ['is_active', 'is_featured']


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ['applicant', 'job', 'status', 'applied_at']
    list_filter = ['status']
    search_fields = ['applicant__username', 'job__title']


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'saved_at']


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'notification_type', 'is_read', 'created_at']
    list_filter = ['notification_type', 'is_read']
