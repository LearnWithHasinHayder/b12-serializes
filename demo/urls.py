from django.urls import path, include
from .views import AdListView, AdDetailView, ad_listing, ad_submit, profile_check, HelloViewSet, AdModelViewSet, ProfileView
from rest_framework.routers import DefaultRouter

app_name = "demo"

router = DefaultRouter()
router.register("hello", HelloViewSet, basename="hello")
router.register("ads", AdModelViewSet, basename='ads')


urlpatterns = [
    path("", ad_listing, name="ad_listing"),
    path("ads/", AdListView.as_view(), name="ad-list"),
    path("ads/<int:pk>/", AdDetailView.as_view(), name="ad-detail"),
    path("submit/", ad_submit, name="ad-submit"),
    path("api/", include(router.urls), name="product_api"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("profile-check/", profile_check, name="profile-check"),
]
