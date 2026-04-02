from django import forms
from .models import Report

class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ['issue_category', 'photograph', 'gps_latitude', 'gps_longitude', 
                  'language_preference', 'submitter_type']
        widgets = {
            'issue_category': forms.HiddenInput(),
            'gps_latitude': forms.HiddenInput(),
            'gps_longitude': forms.HiddenInput(),
            'language_preference': forms.HiddenInput(),
            'submitter_type': forms.Select(attrs={'class': 'form-control'}),
            'photograph': forms.FileInput(attrs={'class': 'form-control'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make photo optional
        self.fields['photograph'].required = False
        # Set default for GPS (will be overridden by JavaScript)
        self.fields['gps_latitude'].required = False
        self.fields['gps_longitude'].required = False