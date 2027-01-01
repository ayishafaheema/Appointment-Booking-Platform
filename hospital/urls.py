from django.urls import path
from hospital import views

urlpatterns = [
    path('departments/', views.department_list, name='department_list'),
    path('departments/add/', views.add_department, name='add_department'),
    path('departments/<int:department_id>/edit/', views.update_department, name='edit_department'),
    path('departments/<int:department_id>/toggle_status/', views.toggle_department_status, name='toggle_department_status'),
]