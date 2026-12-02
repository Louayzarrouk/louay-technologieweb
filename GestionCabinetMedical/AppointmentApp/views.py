from django.shortcuts import render
<<<<<<< HEAD
from django.shortcuts import render, get_object_or_404
from .models import Appointment

def rdv_par_statut(request, status):
    if status == 'en-attente':
        s = 'PENDING'
    elif status == 'confirme':
        s = 'CONFIRMED'
    else:
        s = 'CANCELLED'
    rdvs = Appointment.objects.filter(status=s)
    return render(request, 'AppointmentApp/rdv_par_statut.html', {'rdvs': rdvs})

def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, id=rdv_id, patient_id=patient_id)
    return render(request, 'AppointmentApp/detail_rdv.html', {'rdv': rdv})
=======

# Create your views here.
>>>>>>> 76a36bcc72134bb2687e39001e69ed8465d6c87e
