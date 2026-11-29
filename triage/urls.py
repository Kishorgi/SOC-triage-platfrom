from django.urls import path
from . import views

urlpatterns = [
    path("", views.upload_log, name="upload"),
    path("alerts/", views.alert_list, name="alerts"),
]