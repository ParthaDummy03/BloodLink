from datetime import date
from django.db import models

BLOOD_GROUPS = [(g, g) for g in ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']]
GENDERS = [('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]


class Donor(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDERS)
    date_of_birth = models.DateField()
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    district = models.CharField(max_length=50)
    upazila = models.CharField(max_length=50)
    area = models.CharField(max_length=100)
    address = models.CharField(max_length=200)
    mobile = models.CharField(max_length=11, unique=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def age(self):
        today = date.today()
        dob = self.date_of_birth
        return today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

    def __str__(self):
        return f"{self.name} ({self.blood_group})"


class BloodRequest(models.Model):
    STATUS = [('Pending', 'Pending'), ('Fulfilled', 'Fulfilled')]

    patient_name = models.CharField(max_length=100)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.PositiveIntegerField()
    hospital = models.CharField(max_length=150)
    contact = models.CharField(max_length=11)
    status = models.CharField(max_length=10, choices=STATUS, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} needs {self.blood_group} ({self.status})"


class BloodBank(models.Model):
    name = models.CharField(max_length=150)
    district = models.CharField(max_length=50)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return self.name


class BloodStock(models.Model):
    bank = models.ForeignKey(BloodBank, on_delete=models.CASCADE)
    blood_group = models.CharField(max_length=3, choices=BLOOD_GROUPS)
    units = models.PositiveIntegerField()
    expiry_date = models.DateField()

    def __str__(self):
        return f"{self.bank.name}: {self.blood_group} x {self.units}"