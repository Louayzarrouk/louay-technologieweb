<<<<<<< HEAD
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Doctor

def index(request):
    return HttpResponse("you're at the index page.") 

def affiche (request):
    context = {'classe':"3A33"}
    return render(request, 'affiche.html', context)

def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")

def ListMedecin(request):
    medecins = Doctor.objects.all().order_by('username')
    context = {
        'medecins': medecins
    }
    return render(request, 'AccountApp/list_medecins.html', context)

def DetailMedecin(request, medecin_id):
    medecin = get_object_or_404(Doctor, id=medecin_id)
    # Récupération des rendez-vous liés à ce médecin (via la relation inverse appointment_set)
    rdvs = medecin.appointment_set.select_related('patient').all()
    context = {
        'medecin': medecin,
        'rdvs': rdvs
    }
    return render(request, 'AccountApp/detail_medecin.html', context)
=======
from django.shortcuts import render

# Create your views here.
>>>>>>> 76a36bcc72134bb2687e39001e69ed8465d6c87e
