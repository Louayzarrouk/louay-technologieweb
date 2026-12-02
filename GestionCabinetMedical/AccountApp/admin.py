from django.contrib import admin
<<<<<<< HEAD
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.admin import AppointmentInline

from .models import Doctor, Patient, Specialty, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    # Formulaire de création (mot de passe haché) enrichi
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )
=======
from .models import User, Doctor, Patient,Specialty
>>>>>>> 76a36bcc72134bb2687e39001e69ed8465d6c87e


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)

<<<<<<< HEAD

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'license_number', 'phone')
    list_filter = ('specialties',)
    search_fields = ('license_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Médecin', {'fields': ('license_number', 'phone', 'specialties')}),
    )


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    fieldsets = (
        ('Compte', {'fields': ('username', 'first_name', 'last_name', 'email')}),
        ('Patient', {'fields': ('national_id', 'phone', 'birth_date')}),
    )
    inlines = [AppointmentInline]
=======
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name','first_name','license_number','phone')
    search_fields = ('specialties',)
    ordering = ('last_name',)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name','first_name','phone')
    search_fields = ('last_name','first_name','national_id')
    ordering = ('last_name',)



# Register your models here.
>>>>>>> 76a36bcc72134bb2687e39001e69ed8465d6c87e
