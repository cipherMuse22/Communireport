from django.db import models
from django.utils import timezone
import uuid

class Report(models.Model):
    CATEGORY_CHOICES = [
        ('water', 'Water'),
        ('electricity', 'Electricity'),
        ('roads', 'Roads'),
        ('waste', 'Waste'),
        ('lights', 'Lights'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('assigned', 'Assigned'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('escalated', 'Escalated'),
    ]
    
    SUBMITTER_CHOICES = [
        ('individual', 'Individual Citizen'),
        ('intermediary', 'Community Intermediary'),
    ]
    
    # Fields
    reference_number = models.CharField(max_length=20, unique=True, editable=False)
    issue_category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    photograph = models.ImageField(upload_to='reports/', blank=True, null=True)
    gps_latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    gps_longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    date_submitted = models.DateTimeField(default=timezone.now)
    language_preference = models.CharField(max_length=2, choices=[('en','English'),('zu','isiZulu'),('st','Sesotho'),('af','Afrikaans')], default='en')
    submitter_type = models.CharField(max_length=20, choices=SUBMITTER_CHOICES, default='individual')
    
    # For escalation tracking
    escalation_timestamp = models.DateTimeField(null=True, blank=True)
    
    def save(self, *args, **kwargs):
        if not self.reference_number:
            # Generate reference: CATEGORY_CODE + random digits (e.g., WA-0091)
            prefix = self.issue_category[:2].upper()
            unique_id = str(uuid.uuid4().int)[:4]
            self.reference_number = f"{prefix}-{unique_id}"
        super().save(*args, **kwargs)
    
def __str__(self):
    return f"{self.reference_number} - {self.get_issue_category_display()}"
