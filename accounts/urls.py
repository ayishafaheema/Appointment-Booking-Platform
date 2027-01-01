from django.urls import path

from accounts import views

urlpatterns = [
    path('register/', views.patient_registration, name='patient_registration'),
    path("login/", views.login_view, name="login_view"),
    path("dashboard/", views.patient_dashboard, name="patient_dashboard"),
    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("logout/", views.logout_view, name="logout_view"),

]