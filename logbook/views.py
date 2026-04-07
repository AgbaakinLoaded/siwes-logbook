
import csv
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import LogEntry, Comment
from .forms import LogEntryForm, AttachmentForm, CommentForm

# ---------- Student Download Logs ----------
@login_required
def download_logs(request):
    logs = LogEntry.objects.filter(student=request.user)
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="my_logs.csv"'
    writer = csv.writer(response)
    writer.writerow(['Week', 'Date', 'Description', 'Skills Learned', 'Status'])
    for log in logs:
        writer.writerow([
            log.week_number,
            log.entry_date,
            log.description,
            log.skills_learned,
            log.status
        ])
    return response

# ---------- Authentication ----------
def home(request):
    return redirect("login")


def login_view(request):
    from .models import User
    from django.contrib.auth import authenticate
    error_message = None
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if hasattr(user, "role") and user.role == role:
                login(request, user)
                if role == "supervisor":
                    return redirect("supervisor_dashboard")
                else:
                    return redirect("student_dashboard")
            else:
                error_message = "No account exists for this role with the provided credentials."
        else:
            error_message = "Invalid username or password. Please try again."
    return render(request, "logbook/login.html", {"error_message": error_message})


def signup_view(request):
    from .models import User
    from .forms import CustomUserCreationForm
    roles = User.ROLE_CHOICES
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        role = request.POST.get('role', 'student')
        if form.is_valid():
            user = form.save(commit=False)
            user.role = role
            # Only set supervisor for students
            if role == 'student':
                user.supervisor = form.cleaned_data.get('supervisor')
            user.save()
            login(request, user)
            # Redirect by role
            if role == 'supervisor':
                return redirect("supervisor_dashboard")
            else:
                return redirect("student_dashboard")
    else:
        form = CustomUserCreationForm()
    return render(request, "logbook/signup.html", {"form": form, "roles": roles})


def logout_view(request):
    logout(request)
    return redirect("login")


# ---------- Student Views ----------
@login_required
def student_dashboard(request):
    logs = LogEntry.objects.filter(student=request.user).order_by('-entry_date')
    student = request.user
    return render(request, "logbook/student_dashboard.html", {"logs": logs, "student": student})

# ---------- Email Logs ----------
import io
from django.core.mail import EmailMessage

@login_required
def email_logs(request):
    logs = LogEntry.objects.filter(student=request.user)
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Week', 'Date', 'Description', 'Skills Learned', 'Status'])
    for log in logs:
        writer.writerow([
            log.week_number,
            log.entry_date,
            log.description,
            log.skills_learned,
            log.status
        ])
    email = EmailMessage(
        'Your SIWES Log Entries',
        'Attached are your log entries.',
        to=[request.user.email]
    )
    email.attach('my_logs.csv', output.getvalue(), 'text/csv')
    email.send()
    messages.success(request, 'Log entries emailed to you.')
    return redirect('student_dashboard')

@login_required
def create_log_entry(request):
    if request.method == 'POST':
        form = LogEntryForm(request.POST)
        attachment_form = AttachmentForm(request.POST, request.FILES)

        if form.is_valid() and attachment_form.is_valid():
            log_entry = form.save(commit=False)
            log_entry.student = request.user
            log_entry.save()

            # Save attachment only if provided
            if attachment_form.cleaned_data.get('file'):
                attachment = attachment_form.save(commit=False)
                attachment.log_entry = log_entry
                attachment.save()

            return redirect('student_dashboard')
    else:
        form = LogEntryForm()
        attachment_form = AttachmentForm()

    return render(request, 'logbook/create_log_entry.html', {
        'form': form,
        'attachment_form': attachment_form,
    })


@login_required
def add_log(request):
    if request.method == "POST":
        form = LogEntryForm(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.student = request.user
            log.save()
            return redirect("student_dashboard")
    else:
        form = LogEntryForm()
    return render(request, "logbook/add_log.html", {"form": form})


# ---------- Edit Log Entry ----------
@login_required
def edit_log_entry(request, log_id):
    log_entry = get_object_or_404(LogEntry, id=log_id, student=request.user)
    if log_entry.has_comments:
        messages.error(request, "You cannot edit this log entry because a supervisor has already commented.")
        return redirect('student_dashboard')

    if request.method == 'POST':
        form = LogEntryForm(request.POST, instance=log_entry)
        attachment_form = AttachmentForm(request.POST, request.FILES)
        if form.is_valid() and attachment_form.is_valid():
            form.save()
            # Save new attachment if provided
            if attachment_form.cleaned_data.get('file'):
                attachment = attachment_form.save(commit=False)
                attachment.log_entry = log_entry
                attachment.save()
            messages.success(request, "Log entry updated successfully.")
            return redirect('student_dashboard')
        else:
            return render(request, 'logbook/edit_log_entry.html', {
                'form': form,
                'attachment_form': attachment_form,
                'log_entry': log_entry,
            })
    else:
        form = LogEntryForm(instance=log_entry)
        attachment_form = AttachmentForm()
        return render(request, 'logbook/edit_log_entry.html', {
            'form': form,
            'attachment_form': attachment_form,
            'log_entry': log_entry,
        })


# ---------- Delete Log Entry ----------
@login_required
def delete_log_entry(request, log_id):
    log_entry = get_object_or_404(LogEntry, id=log_id, student=request.user)
    if log_entry.has_comments:
        messages.error(request, "You cannot delete this log entry because a supervisor has already commented.")
        return redirect('student_dashboard')

    if request.method == 'POST':
        log_entry.delete()
        messages.success(request, "Log entry deleted successfully.")
        return redirect('student_dashboard')

    return render(request, 'logbook/confirm_delete_log_entry.html', {
        'log_entry': log_entry,
    })


# ---------- Supervisor Views ----------
@login_required
def supervisor_email_logs(request):
    logs = LogEntry.objects.all().select_related("student")
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Student', 'Week', 'Date', 'Description', 'Skills Learned', 'Status'])
    for log in logs:
        writer.writerow([
            str(log.student),
            log.week_number,
            log.entry_date,
            log.description,
            log.skills_learned,
            log.status
        ])
    email = EmailMessage(
        'All SIWES Log Entries',
        'Attached are all log entries.',
        to=[request.user.email]
    )
    email.attach('all_logs.csv', output.getvalue(), 'text/csv')
    email.send()
    messages.success(request, 'All log entries emailed to you.')
    return redirect('supervisor_dashboard')
def supervisor_download_logs(request):
    logs = LogEntry.objects.all().select_related("student")
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="all_logs.csv"'
    writer = csv.writer(response)
    writer.writerow(['Student', 'Week', 'Date', 'Description', 'Skills Learned', 'Status'])
    for log in logs:
        writer.writerow([
            str(log.student),
            log.week_number,
            log.entry_date,
            log.description,
            log.skills_learned,
            log.status
        ])
    return response
def add_comment(request, log_id):
    log_entry = get_object_or_404(LogEntry, id=log_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.log_entry = log_entry
            comment.author = request.user
            comment.save()
            messages.success(request, 'Comment added successfully.')
            return redirect('supervisor_dashboard')
    else:
        form = CommentForm()
    return render(request, 'logbook/add_comment.html', {'form': form, 'log_entry': log_entry})
def supervisor_dashboard(request):
    logs = LogEntry.objects.all().select_related("student").order_by('-entry_date')
    return render(request, "logbook/supervisor_dashboard.html", {"logs": logs})


@login_required
def view_log(request, log_id):
    log = get_object_or_404(LogEntry, id=log_id)
    comments = Comment.objects.filter(log_entry=log)

    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.supervisor = request.user
            comment.log_entry = log
            comment.save()
            return redirect("view_log", log_id=log.id)
    else:
        form = CommentForm()

    return render(
        request,
        "logbook/view_log.html",
        {"log": log, "comments": comments, "form": form},
    )
