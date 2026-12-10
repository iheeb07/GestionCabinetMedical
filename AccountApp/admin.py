from django.contrib import admin

from .models import User, Doctor, Patient, Specialty

from AppointmentApp.models import Appointment

class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1

class DoctorAdmin(admin.ModelAdmin):
    inlines = [AppointmentStacked]

    
admin.site.register(User)
class UseerAdmin(admin.ModelAdmin):
    pass
admin.site.register(Patient)
admin.site.register(Doctor, DoctorAdmin)
admin.site.register(Specialty)