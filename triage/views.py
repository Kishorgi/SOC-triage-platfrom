from django import forms
from django.shortcuts import render, redirect

from .models import LogUpload, Alert
from .parsers.auth_parser import parse_auth_log
from .detectors.brute_force import detect_brute_force


class UploadForm(forms.ModelForm):
    class Meta:
        model = LogUpload
        fields = ["file"]


def upload_log(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            upload = form.save()
            events = parse_auth_log(upload.file.path)
            for a in detect_brute_force(events):
                Alert.objects.create(
                    upload=upload,
                    ip=a["ip"],
                    count=a["count"],
                    first_seen=a["first_seen"],
                    severity=a["severity"],
                    technique=a["technique"],
                )
            return redirect("alerts")
    else:
        form = UploadForm()
    return render(request, "triage/upload.html", {"form": form})


def alert_list(request):
    alerts = Alert.objects.select_related("upload").order_by("-first_seen")
    return render(request, "triage/alerts.html", {"alerts": alerts})