from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from hospital.forms import DepartmentForm, DoctorForm
from hospital.models import Department, Doctor


@login_required
@permission_required('hospital.view_department', raise_exception=True)
def department_list(request):
    departments = Department.objects.all()

    return render(
        request,'hospital/department_list.html',
        {'departments': departments})

@login_required
@permission_required('hospital.add_department', raise_exception=True)
def add_department(request):

    if request.method == 'POST':
        form = DepartmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm()

    return render(
        request,
        'hospital/add_department.html',
        {'form': form}
    )

@login_required
@permission_required('hospital.change_department', raise_exception=True)
def update_department(request, department_id):
    department = get_object_or_404(Department, id=department_id)

    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=department)

        if form.is_valid():
            form.save()
            return redirect('department_list')

    else:
        form = DepartmentForm(instance=department)

    return render(
        request,
        'hospital/update_department.html',
        {'form': form}
    )
@login_required
@permission_required('hospital.change_department', raise_exception=True)
@require_POST
def toggle_department_status(request, department_id):
    department = get_object_or_404(Department, id=department_id)
    department.is_active = not department.is_active
    department.save()
    return redirect('department_list')



@login_required
@permission_required('hospital.view_doctor', raise_exception=True)
def doctor_list(request):
    doctors = Doctor.objects.select_related('department').all()
    return render(request, 'hospital/doctor_list.html', {'doctors': doctors})

@login_required
@permission_required('hospital.add_doctor', raise_exception=True)
def add_doctor(request):
    if request.method == 'POST':
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('doctor_list')
    else:
        form = DoctorForm()
    return render(request, 'hospital/add_doctor.html', {'form': form})


@login_required
@permission_required('hospital.change_doctor', raise_exception=True)
def update_doctor(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == 'POST':
        form = DoctorForm(request.POST, instance=doctor)

        if form.is_valid():
            form.save()
            return redirect('doctor_list')

    else:
        form = DoctorForm(instance=doctor)

    return render(
        request,
        'hospital/update_doctor.html',
        {'form': form}
    )


@login_required
@permission_required('hospital.change_doctor', raise_exception=True)
@require_POST
def toggle_doctor_status(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    doctor.is_active = not doctor.is_active
    doctor.save(update_fields=['is_active'])

    return redirect('doctor_list')


