from django.urls import path
from .views import AdListView, AdDetailView, ad_listing, ad_submit
app_name = 'demo'

urlpatterns = [
    path('', ad_listing,name="ad_listing"),
    path('ads/', AdListView.as_view(), name='ad-list'),
    path('ads/<int:pk>/', AdDetailView.as_view(), name='ad-detail'),
    path('submit/', ad_submit, name='ad-submit'),
]
