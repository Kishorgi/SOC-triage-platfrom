from django.urls import path
from . import views

urlpatterns = [
    path("", views.upload_log, name="upload"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("alerts/", views.alert_list, name="alerts"),
]