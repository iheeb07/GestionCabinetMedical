from django.urls import path
from . import views
#Account app urls
urlpatterns = [
    # route:chemin, nom de la methode a invoquer dans laview, name de la route
    path('home/',views.home, name='accountapp_home' ),
    path('doctors/',views.getDoctorList, name='accountapp_doctors'),
    path('doctorsListView/',views.DoctorListView.as_view(), name='accountapp_doctors_list')
]

