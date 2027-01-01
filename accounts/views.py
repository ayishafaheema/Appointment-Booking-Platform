from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from accounts.forms import PatientRegistrationForm
from accounts.models import PatientProfile



def patient_registration(request):
    register_form=PatientRegistrationForm()
    if request.method=="POST":
        register_form=PatientRegistrationForm(request.POST)
        if register_form.is_valid():
            with transaction.atomic():
                user = register_form.save()
                PatientProfile.objects.create(user=user)

            return redirect('login_view')

    return render(request, 'accounts/register.html',{"form": register_form})

def login_view(request):
    error = None

    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request, email=email, password=password)

        if user is not None:
            login(request, user)
            print("Logged-in email:", request.user.email)
            print("Logged-in role:", request.user.role)
            print("Authenticated:", request.user.is_authenticated)



            if user.role == "ADMIN":
                return redirect("admin_dashboard")

            elif user.role == "PATIENT":
                return redirect("patient_dashboard")

        else:
            error = "Invalid email or password."

    return render(request, "accounts/login.html", {"error": error})



@login_required
def patient_dashboard(request):
    return render(request, "accounts/patient_dashboard.html")

@login_required
def admin_dashboard(request):
    if request.user.role != "ADMIN":
        return redirect("login_view")

    return render(request, "accounts/admin_dashboard.html")

@require_POST
def logout_view(request):
    logout(request)
    return redirect('login_view')