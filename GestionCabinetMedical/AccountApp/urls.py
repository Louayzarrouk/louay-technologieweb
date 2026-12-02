from django.urls import path
from . import views

app_name = "Account"

urlpatterns = [
    path("", views.index, name="index"),
    path("affiche/", views.affiche, name="affiche"),
    path('bonjour/<str:classe>/', views.bonjour, name='bonjour'),
    path('medecins/', views.ListMedecin, name='list_medecins'),
    path('medecins/<int:medecin_id>/', views.DetailMedecin, name='detail_medecin'),
]
