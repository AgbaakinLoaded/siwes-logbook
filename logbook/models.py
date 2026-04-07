from django.db import models
from django.contrib.auth.models import AbstractUser

# ---------------------------
# Custom User with roles
# ---------------------------
class User(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Student'),
        ('supervisor', 'Supervisor'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    supervisor = models.ForeignKey('self', null=True, blank=True, limit_choices_to={'role': 'supervisor'}, on_delete=models.SET_NULL, related_name='students')
    supervisor = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL, limit_choices_to={'role': 'supervisor'}, related_name='students')

    def is_student(self):
        return self.role == 'student'

    def is_supervisor(self):
        return self.role == 'supervisor'


# ---------------------------
# Student Log Entries
# ---------------------------
class LogEntry(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('commented', 'Commented'),
        ('approved', 'Approved'),
    ]

    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='log_entries')
    entry_date = models.DateField()
    week_number = models.PositiveIntegerField()
    description = models.TextField()
    skills_learned = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Week {self.week_number} - {self.student.username}"

    @property
    def has_comments(self):
        return self.comments.exists()


# ---------------------------
# Supervisor Comments
# ---------------------------
class Comment(models.Model):
    log_entry = models.ForeignKey(LogEntry, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by {self.author.username} on {self.log_entry}"


# ---------------------------
# Attachments (File Uploads)
# ---------------------------
class Attachment(models.Model):
    log_entry = models.ForeignKey(LogEntry, on_delete=models.CASCADE, related_name="attachments")
    file = models.FileField(upload_to="attachments/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Attachment for {self.log_entry}"
