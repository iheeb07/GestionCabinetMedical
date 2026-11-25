from django.contrib import admin

from .models import User, Doctor, Patient, Specialty


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'license_number', 'phone')

    def get_readonly_fields(self, request, obj=None):
        # obj existe = modification : license_number n'est plus modifiable
        if obj:
            return ('license_number',)
        return ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'national_id', 'phone', 'birth_date')

    def get_readonly_fields(self, request, obj=None):
        # obj existe = modification : national_id n'est plus modifiable
        if obj:
            return ('national_id',)
        return ()


admin.site.register(User)
admin.site.register(Specialty)
