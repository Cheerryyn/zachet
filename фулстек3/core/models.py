from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from datetime import time


class Patient(models.Model):
    """Модель пациента"""
    first_name = models.CharField('Имя', max_length=100)
    last_name = models.CharField('Фамилия', max_length=100)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)
    date_of_birth = models.DateField('Дата рождения', null=True, blank=True)
    address = models.CharField('Адрес', max_length=255, blank=True)
    notes = models.TextField('Заметки', blank=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Пациент'
        verbose_name_plural = 'Пациенты'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"


class Doctor(models.Model):
    """Модель врача"""
    first_name = models.CharField('Имя', max_length=100)
    last_name = models.CharField('Фамилия', max_length=100)
    specialty = models.CharField('Специальность', max_length=150)
    phone = models.CharField('Телефон', max_length=20)
    email = models.EmailField('Email', blank=True)
    cabinet = models.CharField('Кабинет', max_length=10, blank=True)
    experience = models.PositiveIntegerField('Стаж (лет)', default=0)
    education = models.TextField('Образование', blank=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.last_name} {self.first_name} - {self.specialty}"

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"


class Appointment(models.Model):
    """Модель записи на прием"""
    STATUS_CHOICES = [
        ('scheduled', 'Запланировано'),
        ('confirmed', 'Подтверждено'),
        ('completed', 'Завершено'),
        ('cancelled', 'Отменено'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments',
        verbose_name='Пациент'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='appointments',
        verbose_name='Врач'
    )
    date = models.DateField('Дата приема')
    time = models.TimeField('Время приема')
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=STATUS_CHOICES,
        default='scheduled'
    )
    reason = models.TextField('Причина обращения', blank=True)
    diagnosis = models.TextField('Диагноз', blank=True)
    notes = models.TextField('Заметки', blank=True)
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    updated_at = models.DateTimeField('Дата обновления', auto_now=True)

    class Meta:
        verbose_name = 'Запись на прием'
        verbose_name_plural = 'Записи на прием'
        ordering = ['-date', '-time']
        unique_together = ['doctor', 'date', 'time']

    def __str__(self):
        return f"{self.patient} - {self.doctor} ({self.date} {self.time})"