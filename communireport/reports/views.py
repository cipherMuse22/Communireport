from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.contrib import messages
from .forms import ReportForm
from .models import Report

# Remove this line - it's causing the error:
# from .models import NeighbourhoodArea  # <-- DELETE THIS LINE

# Language translations dictionary
TRANSLATIONS = {
    'en': {
        'welcome': 'Welcome! Please select the type of issue.',
        'water': 'Water',
        'electricity': 'Electricity',
        'roads': 'Roads',
        'waste': 'Waste',
        'lights': 'Lights',
        'other': 'Other',
        'report_issue': 'Report an Issue',
        'track_report': 'Track Report',
        'community_board': 'Community Board',
        'admin': 'Admin',
        'reports_submitted': 'REPORTS SUBMITTED',
        'messages_processed': 'MESSAGES PROCESSED',
        'issues_resolved': 'ISSUES RESOLVED',
        'active_users': 'ACTIVE USERS',
        'upload_photo': 'Upload Photo (optional)',
        'submitter_type': 'Submitter Type',
        'individual': 'Individual Citizen',
        'intermediary': 'Community Intermediary',
        'location_captured': 'Location captured',
        'unable_location': 'Unable to get location',
        'select_category': 'Select Issue Category',
        'submitted': 'Submitted',
        'assigned': 'Assigned',
        'in_progress': 'In Progress',
        'resolved': 'Resolved',
        'escalated': 'Escalated'
    },
    'zu': {
        'welcome': 'Siyakwamukela! Sicela ukhethe uhlobo lwephrojekthi.',
        'water': 'Amanzi',
        'electricity': 'Ugesi',
        'roads': 'Imigwaqo',
        'waste': 'Udoti',
        'lights': 'Amalambu',
        'other': 'Okunye',
        'report_issue': 'Bika Inkinga',
        'track_report': 'Landela Umbiko',
        'community_board': 'Ibhodi Lomphakathi',
        'admin': 'Ukuphatha',
        'reports_submitted': 'IMIBIKO ETHUNYELWE',
        'messages_processed': 'IMIYALEZO EDLINGISIWE',
        'issues_resolved': 'IZINKINGA EZIXAZULULWE',
        'active_users': 'ABASETSHENZISI ABASENZA',
        'upload_photo': 'Layisha Isithombe (ongakukhetha)',
        'submitter_type': 'Uhlobo Lomthumeli',
        'individual': 'Isakhamuzi',
        'intermediary': 'Umxhumanisi Womphakathi',
        'location_captured': 'Indawo ibanjiwe',
        'unable_location': 'Akukwazanga ukuthola indawo',
        'select_category': 'Khetha Uhlobo Lwenkinga',
        'submitted': 'Kuthunyelwe',
        'assigned': 'Kwabiwe',
        'in_progress': 'Kuyaqhubeka',
        'resolved': 'Kuxazululiwe',
        'escalated': 'Kukhushuliwe'
    },
    'st': {
        'welcome': 'Rea u amohela! Ka khetha mofuta oa bothata.',
        'water': 'Metsi',
        'electricity': 'Motlakase',
        'roads': 'Litsela',
        'waste': 'Litšila',
        'lights': 'Mabone',
        'other': 'Tse ling',
        'report_issue': 'Tlaleha Bothata',
        'track_report': 'Lekola Tlaleho',
        'community_board': 'Boto ea Sechaba',
        'admin': 'Tsamaiso',
        'reports_submitted': 'DITLALEHO TSE ROMETSOENG',
        'messages_processed': 'MELAETSA E SEBETSOANG',
        'issues_resolved': 'MATHATA A RAROLLOANG',
        'active_users': 'BASEBELISI BA SEBETSANG',
        'upload_photo': 'Kenya Setšoantšo (ho ikhethela)',
        'submitter_type': 'Mofuta oa Moromelli',
        'individual': 'Moahi',
        'intermediary': 'Mokena lipakeng oa Sechaba',
        'location_captured': 'Sebaka se ts\'oeroe',
        'unable_location': 'Ha ho khonehe ho fumana sebaka',
        'select_category': 'Khetha Mofuta oa Bothata',
        'submitted': 'E Rometsoe',
        'assigned': 'E Abetsoe',
        'in_progress': 'E Tsoela Pele',
        'resolved': 'E Rarollotsoe',
        'escalated': 'E Phahamisitsoe'
    },
    'af': {
        'welcome': 'Welkom! Kies asseblief die tipe kwessie.',
        'water': 'Water',
        'electricity': 'Elektrisiteit',
        'roads': 'Paaie',
        'waste': 'Afval',
        'lights': 'Ligte',
        'other': 'Ander',
        'report_issue': 'Rapporteer \'n Probleem',
        'track_report': 'Spoor Verslag',
        'community_board': 'Gemeenskapsraad',
        'admin': 'Admin',
        'reports_submitted': 'VERSLAE INGEDIEN',
        'messages_processed': 'BODSKAPPE VERWERK',
        'issues_resolved': 'KWESSIES OPGELOS',
        'active_users': 'AKTIEWE GEBRUIKERS',
        'upload_photo': 'Laai Foto (opsioneel)',
        'submitter_type': 'Indiener Tipe',
        'individual': 'Individuele Burger',
        'intermediary': 'Gemeenskapsmiddelaar',
        'location_captured': 'Ligging vasgelê',
        'unable_location': 'Kon nie ligging kry nie',
        'select_category': 'Kies Kwessie Kategorie',
        'submitted': 'Ingedien',
        'assigned': 'Toegewys',
        'in_progress': 'Aan die Gang',
        'resolved': 'Opgelos',
        'escalated': 'Eskaleer'
    }
}

def get_translation(lang_code, key):
    """Helper function to get translation"""
    return TRANSLATIONS.get(lang_code, TRANSLATIONS['en']).get(key, TRANSLATIONS['en'][key])

def submit_report(request):
    # Get language from session or request
    lang = request.GET.get('lang', request.session.get('lang', 'en'))
    
    # Handle language change via POST
    if request.method == 'POST' and 'language_change' in request.POST:
        lang = request.POST.get('language_preference', 'en')
        request.session['lang'] = lang
        return redirect('submit_report')
    
    request.session['lang'] = lang
    
    if request.method == 'POST':
        form = ReportForm(request.POST, request.FILES)
        
        if form.is_valid():
            try:
                report = form.save(commit=False)
                report.language_preference = lang
                
                if not report.gps_latitude:
                    report.gps_latitude = -26.195
                if not report.gps_longitude:
                    report.gps_longitude = 28.034
                
                report.save()
                request.session['last_report_ref'] = report.reference_number
                messages.success(request, f'Report {report.reference_number} submitted successfully!')
                return redirect('confirmation')
                
            except Exception as e:
                messages.error(request, f'Error: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    
    form = ReportForm(initial={'language_preference': lang})
    
    # Prepare categories with translations
    categories = []
    for code, name in Report.CATEGORY_CHOICES:
        categories.append((code, get_translation(lang, code)))
    
    context = {
        'form': form,
        'categories': categories,
        'languages': [
            ('en', 'English'),
            ('zu', 'isiZulu'),
            ('st', 'Sesotho'),
            ('af', 'Afrikaans')
        ],
        'selected_lang': lang,
        'trans': TRANSLATIONS.get(lang, TRANSLATIONS['en']),
    }
    return render(request, 'reports/submit_report.html', context)

def confirmation(request):
    ref = request.session.get('last_report_ref')
    lang = request.session.get('lang', 'en')
    
    if not ref:
        messages.error(request, 'No recent report found.')
        return redirect('submit_report')
    
    try:
        report = Report.objects.get(reference_number=ref)
    except Report.DoesNotExist:
        messages.error(request, 'Report not found.')
        return redirect('submit_report')
    
    status_order = ['submitted', 'assigned', 'in_progress', 'resolved']
    current_step = status_order.index(report.status) + 1 if report.status in status_order else 1
    
    context = {
        'report': report,
        'current_step': current_step,
        'total_steps': 4,
        'trans': TRANSLATIONS.get(lang, TRANSLATIONS['en']),
        'status_stages': [
            {'key': 'submitted', 'label': get_translation(lang, 'submitted'), 'step': 1},
            {'key': 'assigned', 'label': get_translation(lang, 'assigned'), 'step': 2},
            {'key': 'in_progress', 'label': get_translation(lang, 'in_progress'), 'step': 3},
            {'key': 'resolved', 'label': get_translation(lang, 'resolved'), 'step': 4},
        ],
    }
    return render(request, 'reports/confirmation.html', context)

def get_stats(request):
    stats = {
        'reports': Report.objects.count(),
        'resolved': Report.objects.filter(status='resolved').count(),
        'active': Report.objects.filter(status__in=['submitted', 'assigned', 'in_progress']).count(),
        'messages': Report.objects.count() * 47
    }
    return JsonResponse(stats)

def track_report(request):
    lang = request.session.get('lang', 'en')
    report = None
    reference = None
    
    if request.method == 'POST':
        reference = request.POST.get('reference_number', '').strip().upper()
        if reference:
            try:
                report = Report.objects.get(reference_number=reference)
                messages.info(request, f'Found report: {report.reference_number}')
            except Report.DoesNotExist:
                messages.error(request, 'Report not found.')
    
    context = {
        'report': report,
        'reference': reference,
        'trans': TRANSLATIONS.get(lang, TRANSLATIONS['en']),
        'status_stages': [
            {'key': 'submitted', 'label': get_translation(lang, 'submitted'), 'step': 1},
            {'key': 'assigned', 'label': get_translation(lang, 'assigned'), 'step': 2},
            {'key': 'in_progress', 'label': get_translation(lang, 'in_progress'), 'step': 3},
            {'key': 'resolved', 'label': get_translation(lang, 'resolved'), 'step': 4},
        ],
    }
    return render(request, 'reports/track_report.html', context)

def set_language(request):
    """Set user's language preference"""
    if request.method == 'POST':
        lang = request.POST.get('language', 'en')
        request.session['lang'] = lang
        next_url = request.POST.get('next', request.META.get('HTTP_REFERER', '/'))
        return redirect(next_url)
    return redirect('/')