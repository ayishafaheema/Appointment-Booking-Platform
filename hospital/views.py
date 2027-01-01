from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from hospital.forms import DepartmentForm
from hospital.models import Department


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
    department = Department.objects.get(id=department_id)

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
    department = Department.objects.get(id=department_id)
    department.is_active = not department.is_active
    department.save()
    return redirect('department_list')

