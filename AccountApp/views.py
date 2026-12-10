from multiprocessing import context

from django.shortcuts import render
from django.http import HttpResponse
from .models import Doctor
from django.views.generic import ListView
# Create your views here.
#CRUD

#function based view
#/home
def home(request):
    return HttpResponse("<h1>bonjour 3A13 dans notre application de cabinet medical !!!</h1>")

#/doctors
def getDoctorList(request):
    #listeName="liste des docteurs"
    doctorList=Doctor.objects.prefetch_related('specialties')
    #return render(request, 'Account/doctor_list.html', {'listeName': listeName})
    return render(request, 'Account/doctor_list.html', {'doctorList': doctorList})
#/patients

#class based view
#listView bech manaamlouch request
class DoctorListView(ListView):           #get doctor list
    model:Doctor
    template_name:'Account/doctor_list.html'
    context_object_name:'doctorsClass'