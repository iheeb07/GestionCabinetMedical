from django.contrib import admin

from .models import Appointment

@admin.action(description='confirmer les rendez-vous')
def confirmAppointments(modeladmin, request, queryset):
    queryset.update(status=Appointment.Status.CONFIRMED)


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("reason", "status", "appointment_date", "duration_minutes")
    list_filter = ("status", "appointment_date")
    search_fields=('reason', 'status')
    list_editable = ("status", "appointment_date")
    list_per_page = 1
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at","updated_at")
    actions = [confirmAppointments]
    fieldsets = (
        ('doctor/patient', {'fields': ('doctor', 'patient')}),
        ('info RDV', {'fields': ('reason', 'status')}),
        ('date/duration', {'fields': ('appointment_date', 'duration_minutes')}),
    )