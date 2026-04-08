# 🌉 TalentBridge — Online Recruitment Platform
### Final Year Project | Anna University | Python Django

---

## 📋 Project Overview

**TalentBridge** is a full-featured web-based recruitment platform that connects
job seekers and employers on a single, unified platform. Built using Python and
the Django web framework for the backend, and Bootstrap 5 with custom CSS for
the frontend.

---

## 🚀 Features

### For Job Seekers
- Register and create a detailed professional profile
- Upload resume (PDF/DOC)
- Search and filter jobs by title, skills, location, type, and experience
- One-click job applications with custom cover letter
- Track application status in real-time
- Save jobs for later
- Get notified on application updates

### For Employers
- Register company profile with logo and description
- Post unlimited job vacancies
- Manage all applications in one dashboard
- Update application status (Reviewing → Shortlisted → Interview → Selected)
- Schedule interviews with date/time
- Add notes to candidate applications

### General
- Clean, responsive UI (Bootstrap 5 + custom design system)
- Role-based access control (Job Seeker / Employer)
- Admin panel (Django Admin)
- Notification system
- Public company profiles

---

## 🛠 Technology Stack

| Layer      | Technology                    |
|------------|-------------------------------|
| Language   | Python 3.10+                  |
| Framework  | Django 4.2                    |
| Database   | SQLite (dev) / PostgreSQL     |
| Frontend   | HTML5, CSS3, Bootstrap 5      |
| Auth       | Django Auth (built-in)        |
| Media      | Pillow (images/files)         |
| Fonts      | Syne + DM Sans (Google Fonts) |
| Icons      | Font Awesome 6                |

---

## ⚙️ Setup Instructions

### 1. Clone / Extract the project
```bash
cd talentbridge/
```

### 2. Create a virtual environment
```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Seed demo data (optional but recommended)
```bash
python manage.py seed_data
```

### 6. Create admin superuser (if not using seed_data)
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

### 8. Open in browser
```
http://127.0.0.1:8000/
```

---

## 🔑 Demo Login Credentials (after seed_data)

| Role      | Username           | Password  |
|-----------|--------------------|-----------|
| Admin     | admin              | admin123  |
| Employer  | infosys_hr         | demo1234  |
| Employer  | zoho_hr            | demo1234  |
| Job Seeker| arjun_dev          | demo1234  |
| Job Seeker| karthik_fresher    | demo1234  |

**Admin Panel:** http://127.0.0.1:8000/admin/

---

## 📁 Project Structure

```
talentbridge/
├── manage.py
├── requirements.txt
├── README.md
├── talentbridge/           # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── recruitment/            # Main app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # URL patterns
│   ├── forms.py            # Django forms
│   ├── admin.py            # Admin config
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py   # Demo data seeder
│   ├── templates/
│   │   └── recruitment/       # HTML templates
│   │       ├── base.html
│   │       ├── dashboard_base.html
│   │       ├── home.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── dashboard.html
│   │       ├── job_list.html
│   │       ├── job_detail.html
│   │       ├── apply_job.html
│   │       ├── post_job.html
│   │       ├── employer_jobs.html
│   │       ├── manage_applications.html
│   │       ├── my_applications.html
│   │       ├── edit_profile.html
│   │       ├── saved_jobs.html
│   │       ├── notifications.html
│   │       ├── company_list.html
│   │       ├── company_detail.html
│   │       ├── about.html
│   │       └── contact.html
│   └── static/
│       └── recruitment/
│           └── css/
│               └── main.css   # Custom stylesheet
└── media/                  # User uploads
    ├── resumes/
    └── profile_pics/
```

---

## 🗄 Database Models

1. **UserProfile** — Extends Django User with role (jobseeker/employer), location, bio
2. **JobSeekerProfile** — Skills, experience, education, resume, LinkedIn/GitHub
3. **EmployerProfile** — Company name, size, industry, logo, description
4. **JobCategory** — IT, Marketing, Design, Finance, etc.
5. **Job** — Full job listing with salary, type, deadline, featured flag
6. **Application** — Links seeker to job with status tracking
7. **SavedJob** — Bookmarked jobs per user
8. **Notification** — In-app notifications for status updates

---

## 📸 Key Pages

| URL | Page |
|-----|------|
| `/` | Home with search & featured jobs |
| `/jobs/` | Job listing with search & filters |
| `/jobs/<id>/` | Job detail page |
| `/jobs/<id>/apply/` | Apply for job |
| `/jobs/post/` | Post a new job (employer) |
| `/dashboard/` | User dashboard |
| `/my-jobs/` | Employer's job management |
| `/applications/` | Job seeker's applications |
| `/companies/` | Browse companies |
| `/profile/edit/` | Edit profile |
| `/admin/` | Django admin panel |

---

## 📌 Notes

- This project uses **SQLite** by default for ease of setup. To use PostgreSQL,
  update the `DATABASES` setting in `talentbridge/settings.py`.
- Media files (resumes, logos) are stored in the `media/` directory.
- For production deployment, set `DEBUG = False` and configure `ALLOWED_HOSTS`.

---

*Developed for Anna University Final Year Project — 2024*
