from django.contrib import admin
from .models import Patient, Doctor, Appointment


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    """Админка для пациентов"""
    list_display = ['full_name', 'phone', 'email', 'date_of_birth', 'created_at']
    list_filter = ['created_at']
    search_fields = ['first_name', 'last_name', 'phone', 'email']
    list_per_page = 20


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    """Админка для врачей"""
    list_display = ['full_name', 'specialty', 'phone', 'cabinet', 'experience']
    list_filter = ['specialty', 'experience']
    search_fields = ['first_name', 'last_name', 'specialty']
    list_per_page = 20


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    """Админка для записей"""
    list_display = ['patient', 'doctor', 'date', 'time', 'status']
    list_filter = ['status', 'date', 'doctor']
    search_fields = ['patient__last_name', 'doctor__last_name', 'reason']
    list_per_page = 20