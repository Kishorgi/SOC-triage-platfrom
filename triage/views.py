from django import forms
from django.contrib import messages
from django.db.models import Sum
from django.shortcuts import render, redirect

from .models import LogUpload, Alert
from .parsers.auth_parser import parse_auth_log_full
from .parsers.windows_parser import parse_windows_csv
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
            if upload.file.name.lower().endswith(".csv"):
                result = parse_windows_csv(upload.file.path)
            else:
                result = parse_auth_log_full(upload.file.path)
            upload.total_lines = result["total_lines"]
            upload.failed_logins = len(result["failed"])
            upload.successful_logins = len(result["success"])
            upload.save()

            found = detect_brute_force(result["failed"])
            for a in found:
                Alert.objects.create(
                    upload=upload,
                    ip=a["ip"],
                    count=a["count"],
                    first_seen=a["first_seen"],
                    severity=a["severity"],
                    technique=a["technique"],
                )

            if found:
                messages.warning(
                    request,
                    f"Analyzed {upload.total_lines} lines: {len(found)} suspicious alert(s) found.",
                )
            else:
                messages.success(
                    request,
                    f"Analyzed {upload.total_lines} lines: no suspicious activity found.",
                )
            return redirect("dashboard")
    else:
        form = UploadForm()
    return render(request, "triage/upload.html", {"form": form})


def alert_list(request):
    alerts = Alert.objects.select_related("upload").order_by("-first_seen")
    return render(request, "triage/alerts.html", {"alerts": alerts})


def dashboard(request):
    totals = LogUpload.objects.aggregate(
        failed=Sum("failed_logins"), success=Sum("successful_logins")
    )
    failed = totals["failed"] or 0
    success = totals["success"] or 0
    top_ips = (
        Alert.objects.values("ip").annotate(total=Sum("count")).order_by("-total")[:5]
    )
    context = {
        "uploads": LogUpload.objects.count(),
        "failed": failed,
        "success": success,
        "alert_count": Alert.objects.count(),
        "high_count": Alert.objects.filter(severity="High").count(),
        "chart_data": {
            "logins": [success, failed],
            "ips": [i["ip"] for i in top_ips],
            "attempts": [i["total"] for i in top_ips],
        },
    }
    return render(request, "triage/dashboard.html", context)