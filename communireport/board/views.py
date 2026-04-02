from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.contrib import messages
from reports.models import Report
from .models import NeighbourhoodArea

def community_board(request, area_id=None):
    # Get area or default to first one
    areas = NeighbourhoodArea.objects.all()
    
    if area_id:
        current_area = get_object_or_404(NeighbourhoodArea, id=area_id)
    else:
        current_area = areas.first() if areas.exists() else None
    
    # Get all reports
    all_reports = Report.objects.all().order_by('-date_submitted')
    
    # Group by category
    grouped_reports = {}
    for category_code, category_label in Report.CATEGORY_CHOICES:
        reports_list = all_reports.filter(issue_category=category_code)
        grouped_reports[category_code] = {
            'label': category_label,
            'reports': reports_list,
            'count': reports_list.count()
        }
    
    # Status color mapping
    status_colors = {
        'submitted': 'red',
        'assigned': 'orange',
        'in_progress': 'orange',
        'resolved': 'green',
        'escalated': 'red',
    }
    
    status_labels = {
        'submitted': 'Unactioned',
        'assigned': 'In Progress',
        'in_progress': 'In Progress',
        'resolved': 'Resolved',
        'escalated': 'Escalated - Urgent',
    }
    
    context = {
        'current_area': current_area,
        'areas': areas,
        'grouped_reports': grouped_reports,
        'status_colors': status_colors,
        'status_labels': status_labels,
    }
    return render(request, 'board/community_board.html', context)

def escalate_report(request, report_id):
    report = get_object_or_404(Report, id=report_id)
    
    if report.status in ['submitted', 'assigned']:
        time_diff = timezone.now() - report.date_submitted
        if time_diff.total_seconds() > 72 * 3600:
            report.status = 'escalated'
            report.escalation_timestamp = timezone.now()
            report.save()
            messages.success(request, f'Report {report.reference_number} has been escalated to senior management.')
        else:
            hours_left = int((72 * 3600 - time_diff.total_seconds()) / 3600)
            messages.info(request, f'Report {report.reference_number} can be escalated after {hours_left} more hours.')
    else:
        messages.warning(request, f'Cannot escalate report in "{report.get_status_display()}" status.')
    
    return redirect('community_board')