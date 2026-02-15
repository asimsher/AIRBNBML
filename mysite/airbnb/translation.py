from .models import *
from modeltranslation.translator import TranslationOptions, register


@register(City)
class ProductTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(Property)
class ProductTranslationOptions(TranslationOptions):
    fields = ('title', 'description', 'city', 'address',)