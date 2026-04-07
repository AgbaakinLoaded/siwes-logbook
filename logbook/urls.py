from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # root redirects to login
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # Student URLs
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('student/log/create/', views.create_log_entry, name='create_log_entry'),
    path('student/log/<int:log_id>/edit/', views.edit_log_entry, name='edit_log_entry'),
    path('student/log/<int:log_id>/delete/', views.delete_log_entry, name='delete_log_entry'),
    path('student/log/download/', views.download_logs, name='download_logs'),
    path('student/log/email/', views.email_logs, name='email_logs'),

    # Supervisor URLs
    path('supervisor/dashboard/', views.supervisor_dashboard, name='supervisor_dashboard'),
    path('supervisor/log/<int:log_id>/comment/', views.add_comment, name='add_comment'),
    path('supervisor/log/download/', views.supervisor_download_logs, name='supervisor_download_logs'),
    path('supervisor/log/email/', views.supervisor_email_logs, name='supervisor_email_logs'),
]
