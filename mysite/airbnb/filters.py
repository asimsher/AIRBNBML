from django_filters.rest_framework import FilterSet
from .models import *


class PropertyFilters(FilterSet):
    class Meta:
        model = Property
        fields = {
            'title': ['exact'],
            'price_per_night': ['gte', 'lte'],
            'address': ['exact'],
            'city':  ['exact'],
            'active':  ['exact'],
            'property_type':  ['exact']
        }