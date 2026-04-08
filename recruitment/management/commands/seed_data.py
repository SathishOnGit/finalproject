"""
Management command to populate TalentBridge with demo data.
Run: python manage.py seed_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from recruitment.models import (UserProfile, JobSeekerProfile, EmployerProfile,
                                 JobCategory, Job, Application)


CATEGORIES = [
    ('Information Technology', 'laptop-code'),
    ('Marketing & Sales', 'chart-line'),
    ('Design & Creative', 'paint-brush'),
    ('Finance & Accounting', 'calculator'),
    ('Human Resources', 'users'),
    ('Healthcare', 'heartbeat'),
    ('Education', 'graduation-cap'),
    ('Engineering', 'cogs'),
    ('Data Science & AI', 'brain'),
    ('Customer Support', 'headset'),
]

EMPLOYERS_DATA = [
    {
        'username': 'infosys_hr', 'first_name': 'Meera', 'last_name': 'Krishnan',
        'email': 'hr@infosys.example.com', 'password': 'demo1234',
        'company_name': 'Infosys Technologies', 'industry': 'Information Technology',
        'company_size': '500+', 'headquarters': 'Bangalore, Karnataka',
        'company_description': 'A global leader in next-generation digital services and consulting.',
        'founded_year': 1981,
    },
    {
        'username': 'tcs_recruit', 'first_name': 'Rajan', 'last_name': 'Pillai',
        'email': 'hr@tcs.example.com', 'password': 'demo1234',
        'company_name': 'Tata Consultancy Services', 'industry': 'Information Technology',
        'company_size': '500+', 'headquarters': 'Mumbai, Maharashtra',
        'company_description': 'TCS is an IT services, consulting and business solutions organization.',
        'founded_year': 1968,
    },
    {
        'username': 'zoho_hr', 'first_name': 'Priya', 'last_name': 'Nair',
        'email': 'hr@zoho.example.com', 'password': 'demo1234',
        'company_name': 'Zoho Corporation', 'industry': 'Software Products',
        'company_size': '201-500', 'headquarters': 'Chennai, Tamil Nadu',
        'company_description': 'Zoho is a cloud software suite and SaaS application provider.',
        'founded_year': 1996,
    },
]

SEEKERS_DATA = [
    {
        'username': 'arjun_dev', 'first_name': 'Arjun', 'last_name': 'Sharma',
        'email': 'arjun@example.com', 'password': 'demo1234',
        'job_title': 'Full Stack Developer', 'experience_years': 3,
        'skills': 'Python, Django, React, JavaScript, PostgreSQL, Git',
        'education': 'B.E. Computer Science - Anna University (2021)',
        'current_company': 'Freshworks', 'expected_salary': '₹8,00,000 - ₹12,00,000',
    },
    {
        'username': 'divya_ds', 'first_name': 'Divya', 'last_name': 'Menon',
        'email': 'divya@example.com', 'password': 'demo1234',
        'job_title': 'Data Scientist', 'experience_years': 2,
        'skills': 'Python, Machine Learning, TensorFlow, Pandas, SQL, Power BI',
        'education': 'M.Tech Data Science - IIT Madras (2022)',
        'current_company': 'KPMG', 'expected_salary': '₹10,00,000 - ₹15,00,000',
    },
    {
        'username': 'karthik_fresher', 'first_name': 'Karthik', 'last_name': 'Rajan',
        'email': 'karthik@example.com', 'password': 'demo1234',
        'job_title': 'Software Developer', 'experience_years': 0,
        'skills': 'Java, Spring Boot, MySQL, HTML, CSS, JavaScript',
        'education': 'B.E. Computer Science - Anna University (2024)',
        'current_company': '', 'expected_salary': '₹4,00,000 - ₹6,00,000',
    },
]

JOBS_DATA = [
    {
        'employer_idx': 0, 'category': 'Information Technology',
        'title': 'Senior Python Developer',
        'description': 'We are looking for an experienced Python developer to join our dynamic team. You will work on enterprise-scale web applications, APIs, and cloud infrastructure. You will collaborate with cross-functional teams to deliver high-quality software solutions.',
        'requirements': '5+ years of Python development experience\nStrong knowledge of Django or FastAPI\nExperience with PostgreSQL and Redis\nFamiliarity with Docker and Kubernetes\nExcellent problem-solving skills',
        'responsibilities': 'Design and develop scalable backend services\nCode reviews and mentoring junior developers\nCollaborate with frontend and DevOps teams\nWrite unit and integration tests',
        'skills_required': 'Python, Django, FastAPI, PostgreSQL, Redis, Docker, REST API',
        'location': 'Bangalore, Karnataka', 'job_type': 'full_time',
        'experience_level': 'senior', 'salary_min': 1200000, 'salary_max': 2000000,
        'openings': 3, 'is_featured': True,
    },
    {
        'employer_idx': 0, 'category': 'Data Science & AI',
        'title': 'Machine Learning Engineer',
        'description': 'Join our AI/ML team to build and deploy machine learning models that power intelligent applications. You will work on computer vision, NLP, and recommendation systems.',
        'requirements': '3+ years ML experience\nProficiency in Python and TensorFlow/PyTorch\nExperience deploying ML models to production\nStrong statistical background',
        'responsibilities': 'Build and train ML models\nDeploy models using MLOps pipelines\nMonitor model performance in production\nResearch latest ML techniques',
        'skills_required': 'Python, TensorFlow, PyTorch, Scikit-learn, MLflow, Docker, SQL',
        'location': 'Hyderabad, Telangana', 'job_type': 'full_time',
        'experience_level': 'mid', 'salary_min': 1500000, 'salary_max': 2500000,
        'openings': 2, 'is_featured': True,
    },
    {
        'employer_idx': 1, 'category': 'Information Technology',
        'title': 'Java Backend Developer',
        'description': 'TCS is hiring Java developers to work on large-scale enterprise applications. You will be part of a team delivering mission-critical software for global clients.',
        'requirements': 'B.E./B.Tech in CS or related field\n3-6 years Java experience\nSpring Boot and Microservices knowledge\nREST API design experience',
        'responsibilities': 'Develop RESTful APIs and microservices\nParticipate in agile ceremonies\nWrite technical documentation\nSupport client deliverables',
        'skills_required': 'Java, Spring Boot, Microservices, Hibernate, MySQL, Git, Maven',
        'location': 'Chennai, Tamil Nadu', 'job_type': 'full_time',
        'experience_level': 'mid', 'salary_min': 700000, 'salary_max': 1200000,
        'openings': 10, 'is_featured': False,
    },
    {
        'employer_idx': 1, 'category': 'Information Technology',
        'title': 'Fresher Software Engineer',
        'description': 'TCS Campus Hiring — We welcome fresh graduates from Anna University and other institutions to join our flagship talent program. Comprehensive training provided.',
        'requirements': 'B.E./B.Tech or MCA (2024 passout)\nMinimum 60% throughout academics\nBasic knowledge of any programming language\nGood communication skills',
        'responsibilities': 'Learn TCS methodologies and tools\nWork on client projects under guidance\nParticipate in training programs',
        'skills_required': 'Java, Python, C++, Data Structures, Algorithms, Communication',
        'location': 'Chennai, Tamil Nadu', 'job_type': 'full_time',
        'experience_level': 'fresher', 'salary_min': 350000, 'salary_max': 500000,
        'openings': 50, 'is_featured': True,
    },
    {
        'employer_idx': 2, 'category': 'Information Technology',
        'title': 'Django Web Developer',
        'description': 'Zoho is looking for a skilled Django developer to build internal and customer-facing web applications. You will work with a talented team in our Chennai office.',
        'requirements': '2+ years Django experience\nStrong Python skills\nHTML/CSS/JavaScript knowledge\nDatabase design experience',
        'responsibilities': 'Build and maintain Django applications\nDesign database schemas\nCreate RESTful APIs\nCollaborate with UI/UX team',
        'skills_required': 'Python, Django, JavaScript, PostgreSQL, Bootstrap, REST API, Git',
        'location': 'Chennai, Tamil Nadu', 'job_type': 'full_time',
        'experience_level': 'junior', 'salary_min': 600000, 'salary_max': 900000,
        'openings': 5, 'is_featured': False,
    },
    {
        'employer_idx': 2, 'category': 'Design & Creative',
        'title': 'UI/UX Designer',
        'description': 'Zoho is hiring a creative UI/UX designer to improve user experience across our product suite. You will work closely with product managers and engineers.',
        'requirements': '2+ years UI/UX design experience\nProficiency in Figma and Adobe XD\nStrong portfolio of web/mobile designs\nUnderstanding of user research methods',
        'responsibilities': 'Create wireframes, prototypes and mockups\nConduct user research and usability testing\nCollaborate with developers for implementation\nMaintain design system',
        'skills_required': 'Figma, Adobe XD, User Research, Wireframing, CSS, Prototyping',
        'location': 'Chennai, Tamil Nadu', 'job_type': 'full_time',
        'experience_level': 'junior', 'salary_min': 500000, 'salary_max': 800000,
        'openings': 2, 'is_featured': False,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with demo data for TalentBridge'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.NOTICE('🌱 Seeding TalentBridge demo data...'))

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            admin = User.objects.create_superuser('admin', 'admin@talentbridge.in', 'admin123')
            self.stdout.write(self.style.SUCCESS('✅ Superuser created: admin / admin123'))

        # Create job categories
        category_objects = {}
        for name, icon in CATEGORIES:
            cat, created = JobCategory.objects.get_or_create(name=name, defaults={'icon': icon})
            category_objects[name] = cat
        self.stdout.write(self.style.SUCCESS(f'✅ {len(CATEGORIES)} categories created'))

        # Create employers
        employer_users = []
        for emp_data in EMPLOYERS_DATA:
            if not User.objects.filter(username=emp_data['username']).exists():
                user = User.objects.create_user(
                    username=emp_data['username'],
                    first_name=emp_data['first_name'],
                    last_name=emp_data['last_name'],
                    email=emp_data['email'],
                    password=emp_data['password']
                )
                UserProfile.objects.create(user=user, role='employer')
                EmployerProfile.objects.create(
                    user=user,
                    company_name=emp_data['company_name'],
                    industry=emp_data['industry'],
                    company_size=emp_data['company_size'],
                    headquarters=emp_data['headquarters'],
                    company_description=emp_data['company_description'],
                    founded_year=emp_data['founded_year'],
                )
                employer_users.append(user)
            else:
                employer_users.append(User.objects.get(username=emp_data['username']))

        self.stdout.write(self.style.SUCCESS(f'✅ {len(EMPLOYERS_DATA)} employer accounts created'))

        # Create job seekers
        seeker_users = []
        for sk_data in SEEKERS_DATA:
            if not User.objects.filter(username=sk_data['username']).exists():
                user = User.objects.create_user(
                    username=sk_data['username'],
                    first_name=sk_data['first_name'],
                    last_name=sk_data['last_name'],
                    email=sk_data['email'],
                    password=sk_data['password']
                )
                UserProfile.objects.create(user=user, role='jobseeker')
                JobSeekerProfile.objects.create(
                    user=user,
                    job_title=sk_data['job_title'],
                    experience_years=sk_data['experience_years'],
                    skills=sk_data['skills'],
                    education=sk_data['education'],
                    current_company=sk_data['current_company'],
                    expected_salary=sk_data['expected_salary'],
                )
                seeker_users.append(user)
            else:
                seeker_users.append(User.objects.get(username=sk_data['username']))

        self.stdout.write(self.style.SUCCESS(f'✅ {len(SEEKERS_DATA)} job seeker accounts created'))

        # Create jobs
        for job_data in JOBS_DATA:
            employer = employer_users[job_data['employer_idx']]
            category = category_objects.get(job_data['category'])
            if not Job.objects.filter(title=job_data['title'], employer=employer).exists():
                Job.objects.create(
                    employer=employer,
                    category=category,
                    title=job_data['title'],
                    description=job_data['description'],
                    requirements=job_data['requirements'],
                    responsibilities=job_data.get('responsibilities', ''),
                    skills_required=job_data['skills_required'],
                    location=job_data['location'],
                    job_type=job_data['job_type'],
                    experience_level=job_data['experience_level'],
                    salary_min=job_data.get('salary_min'),
                    salary_max=job_data.get('salary_max'),
                    openings=job_data['openings'],
                    is_featured=job_data.get('is_featured', False),
                    is_active=True,
                )

        self.stdout.write(self.style.SUCCESS(f'✅ {len(JOBS_DATA)} jobs created'))

        # Create some sample applications
        if seeker_users and Job.objects.exists():
            jobs = list(Job.objects.all()[:4])
            statuses = ['applied', 'reviewing', 'shortlisted', 'selected']
            for i, (seeker, status) in enumerate(zip(seeker_users, statuses)):
                if i < len(jobs):
                    Application.objects.get_or_create(
                        job=jobs[i],
                        applicant=seeker,
                        defaults={
                            'cover_letter': f'I am very interested in the {jobs[i].title} position at your company. My background in software development aligns well with your requirements.',
                            'status': status,
                        }
                    )
            self.stdout.write(self.style.SUCCESS('✅ Sample applications created'))

        self.stdout.write(self.style.SUCCESS('\n🎉 Demo data seeding complete!'))
        self.stdout.write(self.style.WARNING('\nDemo Login Credentials:'))
        self.stdout.write('  Admin:    admin / admin123')
        self.stdout.write('  Employer: infosys_hr / demo1234')
        self.stdout.write('  Employer: zoho_hr / demo1234')
        self.stdout.write('  Seeker:   arjun_dev / demo1234')
        self.stdout.write('  Seeker:   karthik_fresher / demo1234')
