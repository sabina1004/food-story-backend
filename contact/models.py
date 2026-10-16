from django.db import models

class ContactMessage(models.Model):
    name = models.CharField(max_length=30)
    email = models.EmailField()
    subject = models.CharField(max_length=50)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ("new", "New"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
    ]

    status = models.CharField(max_length=20,choices=STATUS_CHOICES,default="new",)

    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.subject
