from django.contrib import admin
from .models import Airport, AirportRoute

@admin.register(Airport)
class AirportAdmin(admin.ModelAdmin):
    """
    Admin configuration for Airport model
    """
    list_display = ['code', 'name', 'city', 'country', 'created_at']
    list_filter = ['country', 'city']
    search_fields = ['code', 'name', 'city']
    ordering = ['code']


@admin.register(AirportRoute)
class AirportRouteAdmin(admin.ModelAdmin):
    """
    Admin configuration for AirportRoute model
    """
    list_display = ['route_name', 'position', 'airport_code', 'duration', 'created_at']
    list_filter = ['route_name', 'position', 'airport_code__country']
    search_fields = ['route_name', 'airport_code__code', 'airport_code__name']
    ordering = ['route_name', 'position']
    list_editable = ['duration']
    
    fieldsets = (
        ('Route Information', {
            'fields': ('route_name', 'position')
        }),
        ('Airport Details', {
            'fields': ('airport_code', 'duration')
        }),
    )
