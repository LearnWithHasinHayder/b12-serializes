from django.contrib import admin
from .models import Advertisement

# Register your models here.
@admin.register(Advertisement)
class AdvertisementAdmin(admin.ModelAdmin):
    list_display = ('item', 'name', 'expected_price', 'is_approved')
    list_editable = ('is_approved',)