from django.shortcuts import render
from django.http import Http404, HttpResponse
from .models import Doctor,Patient
from django.views.generic import ListView
# Create your views here.
#CRUD

#function based view
#/home
def home(request,classe):
    return HttpResponse(f"<h1>bonjour {classe} dans notre application de cabinet medical !!!</h1>")

#/doctors
def getDoctorList(request):
    #listeName="liste des docteurs"
    doctorList=Doctor.objects.all().order_by('username')  #order by name
    #return render(request, 'Account/doctor_list.html', {'listeName': listeName})
    return render(request, 'Account/doctor_list.html', {'doctorsLV': doctorList})

def doctorDetails(request,id_doctor):
    try:
        doctor=Doctor.objects.get(pk=id_doctor)
    except Doctor.DoesNotExist:
        raise Http404("Doctor inexistant")

    context={
        'doctor':doctor,
        'rdvs':doctor.appointments.select_related('patient').order_by('appointment_date')
    }
    return render(request, 'Account/doctor-details.html', context)
#/patients
def getPatientList(request):
    patientList=Patient.objects.all().order_by('username')
    return render(request, 'Account/patient_list.html', {'patientsLV': patientList})

#class based view
#listView bech manaamlouch request
class DoctorListView(ListView):           #get doctor list
    model=Doctor
    template_name='Account/doctor_list.html'
    context_object_name='doctorsLV'

class PatientListView(ListView):          #get patient list
    model=Patient
    template_name='Account/patient_list.html'
    context_object_name='patientsLV'

