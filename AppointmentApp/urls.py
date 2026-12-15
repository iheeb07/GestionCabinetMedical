from django.urls import path
from . import views
#Appointment app urls
urlpatterns = [
    path('rdvs/',views.RdvListView.as_view(), name='rdv_list'),
    path('rdvs/<int:pk>/',views.RdvDetailView.as_view(), name='rdv_details'),
    path('rdvs/<int:pk>/delete/',views.DeleteRdvView.as_view(), name='delete_rdv'),
]
