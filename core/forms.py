import re
from datetime import date
from django import forms
from .models import Donor, BloodRequest

DISTRICTS = [
    'Bagerhat', 'Bandarban', 'Barguna', 'Barishal', 'Bhola', 'Bogura', 'Brahmanbaria',
    'Chandpur', 'Chapainawabganj', 'Chattogram', 'Chuadanga', "Cox's Bazar", 'Cumilla',
    'Dhaka', 'Dinajpur', 'Faridpur', 'Feni', 'Gaibandha', 'Gazipur', 'Gopalganj',
    'Habiganj', 'Jamalpur', 'Jashore', 'Jhalokathi', 'Jhenaidah', 'Joypurhat',
    'Khagrachhari', 'Khulna', 'Kishoreganj', 'Kurigram', 'Kushtia', 'Lakshmipur',
    'Lalmonirhat', 'Madaripur', 'Magura', 'Manikganj', 'Meherpur', 'Moulvibazar',
    'Munshiganj', 'Mymensingh', 'Naogaon', 'Narail', 'Narayanganj', 'Narsingdi',
    'Natore', 'Netrokona', 'Nilphamari', 'Noakhali', 'Pabna', 'Panchagarh', 'Patuakhali',
    'Pirojpur', 'Rajbari', 'Rajshahi', 'Rangamati', 'Rangpur', 'Satkhira', 'Shariatpur',
    'Sherpur', 'Sirajganj', 'Sunamganj', 'Sylhet', 'Tangail', 'Thakurgaon',
]


class DonorForm(forms.ModelForm):
    district = forms.ChoiceField(
        label='District',
        choices=[('', 'Select district')] + [(d, d) for d in DISTRICTS],
        widget=forms.Select(attrs={'class': 'form-select py-2'}),
    )

    class Meta:
        model = Donor
        fields = ['name', 'gender', 'date_of_birth', 'blood_group', 'district',
                  'upazila', 'area', 'address', 'mobile', 'available']
        labels = {
            'name': 'Full name',
            'gender': 'Gender',
            'date_of_birth': 'Date of birth',
            'blood_group': 'Blood group',
            'upazila': 'Upazila / Thana',
            'area': 'Area',
            'address': 'Present address',
            'mobile': 'Mobile number',
            'available': 'Available to donate',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control py-2'}),
            'gender': forms.Select(attrs={'class': 'form-select py-2'}),
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control py-2'}, format='%Y-%m-%d'),
            'blood_group': forms.Select(attrs={'class': 'form-select py-2'}),
            'upazila': forms.TextInput(attrs={'class': 'form-control py-2', 'placeholder': 'e.g. Panchlaish'}),
            'area': forms.TextInput(attrs={'class': 'form-control py-2', 'placeholder': 'e.g. Khulshi, GEC Circle'}),
            'address': forms.TextInput(attrs={'class': 'form-control py-2'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control py-2', 'placeholder': '01XXXXXXXXX'}),
            'available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
        error_messages = {
            'mobile': {'unique': 'This mobile number is already registered.'},
        }

    def clean_date_of_birth(self):
        dob = self.cleaned_data['date_of_birth']
        today = date.today()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        if age < 18 or age > 60:
            raise forms.ValidationError(
                f'Donor must be between 18 and 60 years old (your age: {age}).')
        return dob

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if not re.fullmatch(r'01[0-9]{9}', mobile):
            raise forms.ValidationError('Enter 11 digits, starting with 01.')
        return mobile


class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ['patient_name', 'blood_group', 'units', 'hospital', 'contact']
        labels = {
            'patient_name': 'Patient / requester name',
            'blood_group': 'Blood group',
            'units': 'Units required',
            'hospital': 'Hospital / location',
            'contact': 'Contact number',
        }
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control py-2'}),
            'blood_group': forms.Select(attrs={'class': 'form-select py-2'}),
            'units': forms.NumberInput(attrs={'class': 'form-control py-2', 'min': 1}),
            'hospital': forms.TextInput(attrs={'class': 'form-control py-2'}),
            'contact': forms.TextInput(attrs={'class': 'form-control py-2', 'placeholder': '01XXXXXXXXX'}),
        }

    def clean_units(self):
        units = self.cleaned_data['units']
        if units < 1 or units > 10:
            raise forms.ValidationError('Units must be between 1 and 10.')
        return units

    def clean_contact(self):
        contact = self.cleaned_data['contact']
        if not re.fullmatch(r'01[0-9]{9}', contact):
            raise forms.ValidationError('Enter 11 digits, starting with 01.')
        return contact