from .views import *
from django.urls import path, include
from rest_framework import routers

router = routers.DefaultRouter()
router.register(r'property', PropertySimpleViewSet, basename='property')
router.register(r'booking', BookingViewSet, basename='booking')


urlpatterns = [
    path( '', include( router.urls ) ),
    path('user/', UserProfileViewSet.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailViewSet.as_view(), name='user_list' ),
    path('city/', CityViewSet.as_view({'get': 'list', 'post': 'create'}), name='movie_detail'),
    path('booking/', BookingViewSet.as_view({'get': 'list', 'post': 'create'}), name='user_detail'),
    path('review/', ReviewViewSet.as_view(), name='user_list'),
    path('review/<int:pk>/', ReviewDetailViewSet.as_view(), name='review_detail' ),

    path( 'accounts/', include( 'allauth.urls' ) ),
]