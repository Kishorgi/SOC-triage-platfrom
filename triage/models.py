from django.db import models


class LogUpload(models.Model):
    file = models.FileField(upload_to="uploads/")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    total_lines = models.IntegerField(default=0)
    failed_logins = models.IntegerField(default=0)
    successful_logins = models.IntegerField(default=0)
    def __str__(self):
        return f"{self.file.name} ({self.uploaded_at:%Y-%m-%d %H:%M})"


class Alert(models.Model):
    upload = models.ForeignKey(LogUpload, on_delete=models.CASCADE, related_name="alerts")
    ip = models.GenericIPAddressField()
    count = models.IntegerField()
    first_seen = models.DateTimeField()
    severity = models.CharField(max_length=10)
    technique = models.CharField(max_length=60)

    def __str__(self):
        return f"{self.technique} from {self.ip} ({self.count} attempts)"