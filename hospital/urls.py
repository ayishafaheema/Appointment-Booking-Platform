from django.urls import path
from hospital import views

urlpatterns = [
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/<int:department_id>/edit/', views.update_department, name='edit_department'),
    path('departments/<int:department_id>/toggle_status/', views.toggle_department_status, name='toggle_department_status'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('doctors/add/', views.add_doctor, name='add_doctor'),
    path('doctors/<int:doctor_id>/edit/', views.update_doctor, name='edit_doctor'),
    path('doctors/<int:doctor_id>/toggle_status/', views.toggle_doctor_status, name='toggle_doctor_status')
]