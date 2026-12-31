from django.contrib import admin
from .models import JobApplication, Interview

class InterviewInline(admin.TabularInline):
    model = Interview
    extra = 1

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'company_name',
        'job_role',
        'user',
        'location',
        'status',
        'application_date'
    )
    list_filter = ('status', 'application_date')
    search_fields = (
        'company_name',
        'job_role',
        'location'
    )
    inlines = [InterviewInline]

@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = (
        'application',
        'interview_date',
        'interview_type'
    )
