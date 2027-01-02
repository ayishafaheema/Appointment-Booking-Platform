
from django import forms
from django.db.models import Q

from hospital.models import Department, Doctor


class DepartmentForm(forms.ModelForm):

    class Meta:
        model = Department
        fields = ['name', 'description']

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department name'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department description',
                'rows': 4
            }),
        }


class DoctorForm(forms.ModelForm):

    class Meta:
        model = Doctor
        fields = [
            'full_name',
            'qualifications',
            'specialization',
            'email',
            'phone_number',
            'department',
        ]

        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor full name'
            }),
            'qualifications': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor qualifications',
                'rows': 3
            }),
            'specialization': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor specialization'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor email'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter doctor phone number'
            }),
            'department': forms.Select(attrs={
                'class': 'form-select'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        department_queryset = Department.objects.filter(is_active=True)


        if self.instance and self.instance.pk:
            department_queryset = Department.objects.filter(
                Q(is_active=True) | Q(pk=self.instance.department_id)
            )

        self.fields['department'].queryset = department_queryset
