# BAMIDELE OLUMILUA UNIVERSITY OF EDUCATION, SCIENCE AND TECHNOLOGY SIWES LOGBOOK

## Overview
This is a modern, web-based SIWES logbook management system built with Django. It allows students to record weekly industrial training activities, upload evidence images, and receive supervisor feedback. Supervisors can review, comment, and download all student logbooks. The system features a portal-style UI, secure authentication, and CSV/email export.

## Features
- **Custom User Roles:** Student and Supervisor roles with tailored dashboards and permissions.
- **Student Log Entries:** Students create, edit, and delete weekly log entries, describing activities and skills learned. Optional image uploads are supported.
- **Supervisor Comments:** Supervisors can view all student log entries, add comments, and download/export logbooks.
- **File Uploads:** Students can upload images as evidence for each log entry. Images are displayed in both dashboards.
- **CSV & Email Export:** Both students and supervisors can download logbooks as CSV files. Email export is also available.
- **Modern UI:** Portal-style, green-themed interface with background images and responsive design.
- **Secure Authentication:** Custom signup/login with role selection and supervisor linking for students.

## Workflow
1. **Signup:**
   - Students select their supervisor during signup.
   - Supervisors register with their role.
2. **Login:**
   - Users are redirected to their respective dashboards after login.
3. **Student Dashboard:**
   - View, create, edit, and delete log entries.
   - Upload images (optional) for each entry.
   - Download logbook as CSV or email.
   - View supervisor comments.
4. **Supervisor Dashboard:**
   - View all student log entries, including images.
   - Add comments to entries.
   - Download all logbooks as CSV or email.
5. **Log Entry Management:**
   - Students can only edit/delete entries without supervisor comments.
   - Attachments are shown for each entry.

## Manual
- **Installation:**
  1. Install Python 3.10+ and pip.
  2. Install dependencies: `pip install -r requirements.txt`
  3. Run migrations: `python manage.py migrate`
  4. Start server: `python manage.py runserver`
- **Usage:**
  - Access the app at `http://localhost:8000/`
  - Sign up as a student or supervisor.
  - Students select their supervisor during signup.
  - Use dashboards to manage log entries and comments.
  - Download logbooks as needed.

## Technologies
- Django 5.x
- Bootstrap 5
- Pillow (for image uploads)

## File Structure
- `logbook/` - Main app with models, views, forms, templates
- `siweslog/` - Project settings and URLs
- `requirements.txt` - Python dependencies
- `db.sqlite3` - Default database

## Authors
- Project submitted to BAMIDELE OLUMILUA UNIVERSITY OF EDUCATION, SCIENCE AND TECHNOLOGY

## Developer
- 3A AFRICAN TECHNOLOGICAL AGENCY

## License
This project is for educational use and SIWES logbook management.
