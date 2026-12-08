from django.db import models
from django.conf import settings


class Lead(models.Model):

    STATUS_CHOICES = [
        ('NEW', 'New'),
        ('CONTACTED', 'Contacted'),
        ('QUALIFIED', 'Qualified'),
        ('PROPOSAL', 'Proposal'),
        ('NEGOTIATION', 'Negotiation'),
        ('CONVERTED', 'Converted'),
        ('LOST', 'Lost'),
    ]

    SOURCE_CHOICES = [
        ('WEBSITE', 'Website'),
        ('REFERRAL', 'Referral'),
        ('SOCIAL_MEDIA', 'Social Media'),
        ('ADVERTISEMENT', 'Advertisement'),
        ('COLD_CALL', 'Cold Call'),
        ('OTHER', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    ]

    company_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150)

    email = models.EmailField()
    phone = models.CharField(max_length=15)

    alternate_phone = models.CharField(
        max_length=15,
        blank=True
    )

    website = models.URLField(blank=True)
    industry = models.CharField(max_length=100, blank=True)

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default='OTHER'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='NEW'
    )

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='MEDIUM'
    )

    estimated_value = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_leads'
    )

    description = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    expected_close_date = models.DateField(
        null=True,
        blank=True
    )  

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.company_name