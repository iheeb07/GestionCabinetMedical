from django.urls import path
from . import views
#Account app urls
urlpatterns = [
    # route:chemin, nom de la methode a invoquer dans laview, name de la route
    path('home/<str:classe>',views.home, name='home' ),     #route parametré  route/<type:parametre>
    #related to fucntion base view
    path('doctors/',views.getDoctorList, name='accountapp_doctors'),
    path('patients/',views.getPatientList, name='accountapp_patients'),
    
    #related to class based view
    path('doctorsListView/',views.DoctorListView.as_view(), name='doctorList'),      #itha listview lezem as_view
    path('patientsListView/',views.PatientListView.as_view(), name='patientList'),
    path('doctors/<int:id_doctor>/',views.doctorDetails, name='doctor_details')
]

