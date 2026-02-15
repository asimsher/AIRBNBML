from rest_framework import serializers
from .models import *
import joblib
from django.contrib.auth import settings
import os

model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
model = joblib.load(model_path)


vec_path = os.path.join(settings.BASE_DIR, 'vec.pkl')
vec = joblib.load(vec_path)

class UserProfileSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'email', 'password','role', 'avatar', 'phone_number']

class UserProfileSimpleSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'avatar']

class UserProfileSimpleRoleSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['role']

class CitySerializers( serializers.ModelSerializer ):
    class Meta:
        model = City
        fields = ['id', 'city_name']



class PropertySimpleSerializers( serializers.ModelSerializer ):
    class Meta:
        model = Property
        fields = ['id', 'title']

class BookingSerializers( serializers.ModelSerializer ):
    property = PropertySimpleSerializers(read_only=True)
    guest = UserProfileSimpleRoleSerializers(read_only=True)
    class Meta:
        model = Booking
        fields = ['id', 'property', 'guest', 'check_in', 'check_out', 'status',
                  'created_at']


class ReviewSerializers( serializers.ModelSerializer ):
    check_comments = serializers.SerializerMethodField()
    class Meta:
        model = Review
        fields = ['id', 'property', 'quest', 'comment',  'rating', 'created_at',
                  'check_comments']

    def get_check_comments(self, obj):
        return model.predict(vec.transform([obj.comment]))

class PropertySerializers( serializers.ModelSerializer ):
    city = CitySerializers(read_only=True)
    owner = UserProfileSimpleSerializers(read_only=True)
    comment = ReviewSerializers(read_only=True)
    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'price_per_night',
                  'city', 'address', 'property_type', 'rules', 'max_quests', 'bedrooms',
                  'bathrooms', 'owner', 'images', 'active', 'comment']
