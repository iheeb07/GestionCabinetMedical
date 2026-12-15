from django.shortcuts import render
from django.views.generic import ListView, DetailView, DeleteView
from django.urls import reverse_lazy

from .models import Appointment

# Create your views here.
class RdvListView(ListView):          #get appointment list
    model=Appointment
    template_name='RDVs/rdv_list.html'
    context_object_name='rdvs'

    def get_queryset(self):
        return Appointment.objects.select_related('doctor', 'patient').order_by('appointment_date')


class RdvDetailView(DetailView):        #get appointment details
    model=Appointment
    template_name='RDVs/rdv_details.html'
    context_object_name='rdv'

class DeleteRdvView(DeleteView):        #delete appointment (GET = confirmation, POST = suppression)
    model=Appointment
    template_name='RDVs/rdv_confirm_delete.html'
    context_object_name='rdv'
    success_url = reverse_lazy('rdv_list')