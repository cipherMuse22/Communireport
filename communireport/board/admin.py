from django.contrib import admin
from .models import NeighbourhoodArea

@admin.register(NeighbourhoodArea)
class NeighbourhoodAreaAdmin(admin.ModelAdmin):
    list_display = ['area_name', 'municipal_region_code', 'ward_number']
    search_fields = ['area_name']
# Register your models here.
