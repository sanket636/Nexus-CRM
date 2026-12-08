from django.db import models
from django.conf import settings


class Customer(models.Model):

    CUSTOMER_STATUS = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('PROSPECT', 'Prospect'),
    ]

    SOURCE_CHOICES = [
        ('WEBSITE', 'Website'),
        ('REFERRAL', 'Referral'),
        ('SOCIAL_MEDIA', 'Social Media'),
        ('ADVERTISEMENT', 'Advertisement'),
        ('OTHER', 'Other'),
    ]

    # Basic Information
    company_name = models.CharField(max_length=200)
    contact_person = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    alternate_phone = models.CharField(max_length=15, blank=True)

    # Business Information
    website = models.URLField(blank=True)
    industry = models.CharField(max_length=100, blank=True)

    # Address Information
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, default='India')
    pincode = models.CharField(max_length=10, blank=True)

    # CRM Information
    status = models.CharField(
        max_length=20,
        choices=CUSTOMER_STATUS,
        default='PROSPECT'
    )

    source = models.CharField(
        max_length=20,
        choices=SOURCE_CHOICES,
        default='OTHER'
    )

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_customers'
    )

    notes = models.TextField(blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.company_name