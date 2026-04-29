from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.messages.views import SuccessMessageMixin
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Patient, Doctor, Appointment


def home(request):
    """Главная страница"""
    context = {
        'patient_count': Patient.objects.count(),
        'doctor_count': Doctor.objects.count(),
        'appointment_count': Appointment.objects.count(),
    }
    return render(request, 'core/home.html', context)


class PatientListView(ListView):
    """Список пациентов"""
    model = Patient
    template_name = 'core/patient_list.html'
    context_object_name = 'patients'
    paginate_by = 10


class PatientDetailView(DetailView):
    """Детали пациента"""
    model = Patient
    template_name = 'core/patient_detail.html'
    context_object_name = 'patient'


class PatientCreateView(SuccessMessageMixin, CreateView):
    """Создание пациента"""
    model = Patient
    template_name = 'core/patient_form.html'
    fields = ['first_name', 'last_name', 'phone', 'email', 'date_of_birth', 'address', 'notes']
    success_url = reverse_lazy('patient_list')
    success_message = 'Пациент успешно добавлен!'


class PatientUpdateView(SuccessMessageMixin, UpdateView):
    """Редактирование пациента"""
    model = Patient
    template_name = 'core/patient_form.html'
    fields = ['first_name', 'last_name', 'phone', 'email', 'date_of_birth', 'address', 'notes']
    success_message = 'Данные пациента обновлены!'


class PatientDeleteView(DeleteView):
    """Удаление пациента"""
    model = Patient
    template_name = 'core/patient_confirm_delete.html'
    success_url = reverse_lazy('patient_list')
    success_message = 'Пациент удален!'


class DoctorListView(ListView):
    """Список врачей"""
    model = Doctor
    template_name = 'core/doctor_list.html'
    context_object_name = 'doctors'
    paginate_by = 10


class DoctorDetailView(DetailView):
    """Детали врача"""
    model = Doctor
    template_name = 'core/doctor_detail.html'
    context_object_name = 'doctor'


class DoctorCreateView(SuccessMessageMixin, CreateView):
    """Создание врача"""
    model = Doctor
    template_name = 'core/doctor_form.html'
    fields = ['first_name', 'last_name', 'specialty', 'phone', 'email', 'cabinet', 'experience', 'education']
    success_url = reverse_lazy('doctor_list')
    success_message = 'Врач успешно добавлен!'


class DoctorUpdateView(SuccessMessageMixin, UpdateView):
    """Редактирование врача"""
    model = Doctor
    template_name = 'core/doctor_form.html'
    fields = ['first_name', 'last_name', 'specialty', 'phone', 'email', 'cabinet', 'experience', 'education']
    success_message = 'Данные врача обновлены!'


class DoctorDeleteView(DeleteView):
    """Удаление врача"""
    model = Doctor
    template_name = 'core/doctor_confirm_delete.html'
    success_url = reverse_lazy('doctor_list')
    success_message = 'Врач удален!'


class AppointmentListView(ListView):
    """Список записей на прием"""
    model = Appointment
    template_name = 'core/appointment_list.html'
    context_object_name = 'appointments'
    paginate_by = 10


class AppointmentDetailView(DetailView):
    """Детали записи"""
    model = Appointment
    template_name = 'core/appointment_detail.html'
    context_object_name = 'appointment'


class AppointmentCreateView(SuccessMessageMixin, CreateView):
    """Создание записи на прием"""
    model = Appointment
    template_name = 'core/appointment_form.html'
    fields = ['patient', 'doctor', 'date', 'time', 'status', 'reason']
    success_url = reverse_lazy('appointment_list')
    success_message = 'Запись на прием успешно создана!'


class AppointmentUpdateView(SuccessMessageMixin, UpdateView):
    """Редактирование записи"""
    model = Appointment
    template_name = 'core/appointment_form.html'
    fields = ['patient', 'doctor', 'date', 'time', 'status', 'reason', 'diagnosis', 'notes']
    success_message = 'Запись обновлена!'


class AppointmentDeleteView(DeleteView):
    """Удаление записи"""
    model = Appointment
    template_name = 'core/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointment_list')
    success_message = 'Запись удалена!'