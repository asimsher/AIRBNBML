import os
from django.db import models
from django.contrib.auth.models import AbstractUser
from multiselectfield import MultiSelectField
from phonenumber_field.modelfields import PhoneNumberField


USER_ROLE = (
    ('guest', 'guest'),
    ('host', 'host'),
)

PROPERTY_TYPE = (
    ('apartment', 'apartment'),
    ('house', 'house'),
    ('studio', 'studio' )
)

RULES_CHOICES = (
    ('no_smoking', 'no_smoking'),
    ('pets_allowed', 'pets_allowed')
)
STATUS_CHOICES = (
    ('pending', 'pending'),
    ('approved', 'approved'),
    ('rejected', 'rejected'),
    ('cancelled', 'cancelled'),
)

class UserProfile(AbstractUser):
    role = models.CharField(max_length=40, choices=USER_ROLE, default='guest')
    avatar = models.ImageField(upload_to='avatar/', null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)

    def __str__(self):
        return self.username
class City(models.Model):
    city_name = models.CharField(max_length=60, unique=True)

    def __str__(self):
        return self.city_name
class Property(models.Model):
    title = models.CharField(max_length=40)
    description = models.TextField()
    price_per_night = models.PositiveSmallIntegerField()
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    address = models.CharField(max_length=100)
    property_type = models.CharField(max_length=40, choices=PROPERTY_TYPE)
    rules = MultiSelectField(max_length=32,choices=RULES_CHOICES,max_choices=2,null=True,blank=True)
    max_quests = models.BooleanField( default=False, null=True, blank=True)
    bedrooms = models.BooleanField( default=False, null=True, blank=True)
    bathrooms = models.BooleanField( null=True, blank=True)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    active = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="images")
    property_image = models.ImageField(upload_to='property_image/')

    def __str__(self):
        return f"Image for {self.property.title}"

class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    guest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length=43, choices=STATUS_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.property
class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    quest = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)],
                                null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    created_at = models.DateField(auto_now_add=True)
