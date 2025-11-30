from django.contrib.auth.models import AbstractUser
from django.db import models
from django.conf import settings

class User(AbstractUser):
    mobile = models.CharField(max_length=15, unique=True)
    full_name = models.CharField(max_length=100, blank=True)
    
    # We will use mobile as the unique identifier for authentication
    USERNAME_FIELD = 'mobile'
    REQUIRED_FIELDS = ['username', 'email'] # username is still required by AbstractUser but we auto-generate it or ignore it

    def __str__(self):
        return self.mobile

class Service(models.Model):
    SERVICE_CHOICES = (
        ('electricity', 'Electricity'),
        ('water', 'Water'),
        ('gas', 'Gas'),
    )
    name = models.CharField(max_length=20, choices=SERVICE_CHOICES, unique=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2) # e.g. 200 per unit
    unit_name = models.CharField(max_length=10) # e.g. "kW", "Liters", "m3"

    def __str__(self):
        return self.get_name_display()

class Order(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('delivering', 'Delivering'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    PAYMENT_CHOICES = (
        ('cash', 'Cash'),
        ('card', 'Card'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='orders')
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2) # Quantity
    location = models.TextField(blank=True, null=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    total_cost = models.DecimalField(max_digits=12, decimal_places=2)
    delivery_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    final_total = models.DecimalField(max_digits=12, decimal_places=2)
    payment_method = models.CharField(max_length=10, choices=PAYMENT_CHOICES, default='cash')
    notes = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    delivery_time_estimate = models.CharField(max_length=50, blank=True) # e.g. "30 mins"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order #{self.id} - {self.user.mobile}"
