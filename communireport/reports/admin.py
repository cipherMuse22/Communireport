from django.contrib import admin
from .models import Report

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['reference_number', 'issue_category', 'status', 'date_submitted', 'submitter_type']
    list_filter = ['status', 'issue_category', 'submitter_type']
    search_fields = ['reference_number']
    readonly_fields = ['reference_number', 'date_submitted', 'escalation_timestamp']
# Register your models here.
