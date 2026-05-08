from django.db import models
from django.contrib.auth.models import AbstractUser

class Organization(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    
    def delete(self, *args, **kwargs):
        if self.name == 'Gast' or self.name == 'SeaTerra':
            return
        super().delete(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Unternehmen'
        verbose_name_plural = 'Unternehmen'


class CustomUser(AbstractUser):
    def get_guest_org():
        return Organization.objects.get_or_create(name='Gast')[0].pk
    
    def delete(self, *args, **kwargs):
        if self.is_superuser:
            return
        super().delete(*args, **kwargs)

    organization = models.ForeignKey(Organization, on_delete=models.SET_NULL, null=True, related_name='members')

class Manual(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='manuals/')
    organizations = models.ManyToManyField('Organization', related_name='manuals', blank=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Handbuch'
        verbose_name_plural = 'Handbücher'

class SoftwareDownload(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='software/')
    organizations = models.ManyToManyField('Organization', related_name='software', blank=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Software Download'
        verbose_name_plural = 'Software Downloads'

class DataDownload(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to='data/')
    organizations = models.ManyToManyField('Organization', related_name='data_downloads', blank=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Daten Download'
        verbose_name_plural = 'Daten Downloads'

class Ticket(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    organization = models.ForeignKey('Organization', on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets')
    user = models.ForeignKey('CustomUser', on_delete=models.CASCADE, related_name='tickets')

    STATUS_CHOICES = [
        ('open', 'Offen'),
        ('in_progress', 'In Bearbeitung'),
        ('resolved', 'Abgeschlossen'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        self.organization = self.user.organization
        super().save(*args, **kwargs)

    class Meta:
        verbose_name = 'Ticket'
        verbose_name_plural = 'Tickets'
