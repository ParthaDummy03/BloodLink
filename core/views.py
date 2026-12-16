from datetime import date
from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import DonorForm, BloodRequestForm, DISTRICTS
from .models import Donor, BloodRequest, BloodBank, BloodStock, BLOOD_GROUPS


def eligible_donors():
    """শুধু যাদের বয়স ৬০ বা তার কম। ৬০ পার হলে রেজিস্ট্রেশন আপনা-আপনি বাতিল ধরা হয়।"""
    today = date.today()
    try:
        cutoff = today.replace(year=today.year - 61)
    except ValueError:  # ২৯ ফেব্রুয়ারি
        cutoff = today.replace(year=today.year - 61, day=28)
    return Donor.objects.filter(date_of_birth__gt=cutoff)


def home(request):
    return render(request, 'core/home.html', {
        'donor_count': eligible_donors().count(),
        'fulfilled_count': BloodRequest.objects.filter(status='Fulfilled').count(),
        'bank_count': BloodBank.objects.count(),
    })


def dashboard(request):
    blood_group = request.GET.get('blood_group', '')
    district = request.GET.get('district', '')
    upazila = request.GET.get('upazila', '').strip()

    donors = eligible_donors()
    if blood_group:
        donors = donors.filter(blood_group=blood_group)
    if district:
        donors = donors.filter(district=district)
    if upazila:
        donors = donors.filter(upazila__icontains=upazila)

    context = {
        'donors': donors.order_by('-available', 'name'),
        'donor_count': eligible_donors().count(),
        'fulfilled_count': BloodRequest.objects.filter(status='Fulfilled').count(),
        'bank_count': BloodBank.objects.count(),
        'groups': [g for g, _ in BLOOD_GROUPS],
        'districts': DISTRICTS,
        'sel_group': blood_group,
        'sel_district': district,
        'sel_upazila': upazila,
    }
    return render(request, 'core/dashboard.html', context)


def register(request):
    if request.method == 'POST':
        form = DonorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. Thank you for becoming a donor!')
            return redirect('register')
    else:
        form = DonorForm()
    return render(request, 'core/register.html', {'form': form})


def request_blood(request):
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            blood_request = form.save()
            matches = eligible_donors().filter(
                blood_group=blood_request.blood_group, available=True
            ).order_by('name')
            return render(request, 'core/request.html', {
                'form': BloodRequestForm(),
                'submitted': blood_request,
                'matches': matches,
            })
    else:
        form = BloodRequestForm()
    return render(request, 'core/request.html', {'form': form})


def stock(request):
    items = BloodStock.objects.select_related('bank').order_by('bank__name', 'blood_group')
    return render(request, 'core/stock.html', {'items': items, 'today': date.today()})