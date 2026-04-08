from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.utils import timezone

from .models import (UserProfile, JobSeekerProfile, EmployerProfile,
                     Job, JobCategory, Application, SavedJob, Notification)
from .forms import (UserRegistrationForm, UserProfileUpdateForm, JobSeekerProfileForm,
                    EmployerProfileForm, JobPostForm, ApplicationForm, JobSearchForm)


def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    featured_jobs = Job.objects.filter(is_active=True, is_featured=True).select_related(
        'employer__employer_profile', 'category')[:6]
    latest_jobs = Job.objects.filter(is_active=True).select_related(
        'employer__employer_profile', 'category')[:8]
    categories = JobCategory.objects.annotate(job_count=Count('jobs')).order_by('-job_count')[:8]
    stats = {
        'total_jobs': Job.objects.filter(is_active=True).count(),
        'total_companies': EmployerProfile.objects.count(),
        'total_seekers': JobSeekerProfile.objects.count(),
        'total_placements': Application.objects.filter(status='selected').count(),
    }
    return render(request, 'recruitment/home.html', {
        'featured_jobs': featured_jobs, 'latest_jobs': latest_jobs,
        'categories': categories, 'stats': stats, 'search_form': JobSearchForm(),
    })


def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to TalentBridge, {user.first_name}!')
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'recruitment/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect(request.GET.get('next', 'dashboard'))
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    return render(request, 'recruitment/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, 'Logged out successfully.')
    return redirect('home')


@login_required
def dashboard(request):
    profile = request.user.profile
    context = {'profile': profile}
    if profile.is_employer:
        posted_jobs = Job.objects.filter(employer=request.user).order_by('-created_at')
        recent_applications = Application.objects.filter(
            job__employer=request.user).select_related('applicant', 'job').order_by('-applied_at')[:5]
        context.update({
            'posted_jobs': posted_jobs[:5],
            'total_jobs': posted_jobs.count(),
            'total_applications': Application.objects.filter(job__employer=request.user).count(),
            'shortlisted': Application.objects.filter(job__employer=request.user, status='shortlisted').count(),
            'selected': Application.objects.filter(job__employer=request.user, status='selected').count(),
            'recent_applications': recent_applications,
        })
    else:
        my_applications = Application.objects.filter(applicant=request.user).select_related('job').order_by('-applied_at')
        saved = SavedJob.objects.filter(user=request.user).select_related('job')[:5]
        recommended_jobs = Job.objects.filter(is_active=True).order_by('-created_at')[:6]
        if hasattr(request.user, 'jobseeker_profile') and request.user.jobseeker_profile.skills:
            skills = request.user.jobseeker_profile.get_skills_list()
            if skills:
                skill_q = Q()
                for skill in skills[:3]:
                    skill_q |= Q(skills_required__icontains=skill)
                recommended_jobs = Job.objects.filter(is_active=True).filter(skill_q).order_by('-created_at')[:6]
        context.update({
            'my_applications': my_applications[:5],
            'total_applications': my_applications.count(),
            'saved_jobs': saved,
            'under_review': my_applications.filter(status='reviewing').count(),
            'shortlisted': my_applications.filter(status='shortlisted').count(),
            'recommended_jobs': recommended_jobs,
        })
    context['unread_notifications'] = Notification.objects.filter(user=request.user, is_read=False).count()
    return render(request, 'recruitment/dashboard.html', context)


def job_list(request):
    jobs = Job.objects.filter(is_active=True).select_related('employer__employer_profile', 'category')
    form = JobSearchForm(request.GET)
    if form.is_valid():
        query = form.cleaned_data.get('query')
        location = form.cleaned_data.get('location')
        job_type = form.cleaned_data.get('job_type')
        experience = form.cleaned_data.get('experience')
        if query:
            jobs = jobs.filter(Q(title__icontains=query) | Q(skills_required__icontains=query) |
                               Q(employer__employer_profile__company_name__icontains=query))
        if location:
            jobs = jobs.filter(location__icontains=location)
        if job_type:
            jobs = jobs.filter(job_type=job_type)
        if experience:
            jobs = jobs.filter(experience_level=experience)
    category_filter = request.GET.get('category')
    if category_filter:
        jobs = jobs.filter(category__name__icontains=category_filter)
    categories = JobCategory.objects.annotate(job_count=Count('jobs')).order_by('-job_count')
    paginator = Paginator(jobs, 10)
    jobs_page = paginator.get_page(request.GET.get('page'))
    return render(request, 'recruitment/job_list.html', {
        'jobs': jobs_page, 'form': form, 'categories': categories, 'total_count': jobs.count(),
    })


def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    job.views += 1
    job.save(update_fields=['views'])
    has_applied = is_saved = False
    if request.user.is_authenticated:
        has_applied = Application.objects.filter(job=job, applicant=request.user).exists()
        is_saved = SavedJob.objects.filter(job=job, user=request.user).exists()
    similar_jobs = Job.objects.filter(is_active=True, category=job.category).exclude(pk=job.pk)[:4]
    return render(request, 'recruitment/job_detail.html', {
        'job': job, 'has_applied': has_applied, 'is_saved': is_saved,
        'similar_jobs': similar_jobs, 'skills': job.get_skills_list(),
    })


@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if request.user.profile.is_employer:
        messages.error(request, 'Employers cannot apply for jobs.')
        return redirect('job_detail', pk=pk)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, 'You have already applied for this job.')
        return redirect('job_detail', pk=pk)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES, user=request.user)
        if form.is_valid():
            application = form.save(commit=False)
            application.job = job
            application.applicant = request.user
            if not application.resume and hasattr(request.user, 'jobseeker_profile'):
                application.resume = request.user.jobseeker_profile.resume
            application.save()
            Notification.objects.create(
                user=job.employer, title='New Application Received',
                message=f'{request.user.get_full_name()} applied for {job.title}',
                notification_type='application',
            )
            messages.success(request, f'Application submitted for {job.title}!')
            return redirect('my_applications')
    else:
        form = ApplicationForm(user=request.user)
    return render(request, 'recruitment/apply_job.html', {'form': form, 'job': job})


@login_required
def save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    saved, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved.delete()
        return JsonResponse({'saved': False})
    return JsonResponse({'saved': True})


@login_required
def post_job(request):
    if not request.user.profile.is_employer:
        messages.error(request, 'Only employers can post jobs.')
        return redirect('dashboard')
    if request.method == 'POST':
        form = JobPostForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.employer = request.user
            job.save()
            messages.success(request, f'Job "{job.title}" posted successfully!')
            return redirect('employer_jobs')
    else:
        form = JobPostForm()
    return render(request, 'recruitment/post_job.html', {'form': form})


@login_required
def edit_job(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    if request.method == 'POST':
        form = JobPostForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, 'Job updated successfully!')
            return redirect('employer_jobs')
    else:
        form = JobPostForm(instance=job)
    return render(request, 'recruitment/post_job.html', {'form': form, 'job': job, 'editing': True})


@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, employer=request.user)
    if request.method == 'POST':
        job.delete()
        messages.success(request, 'Job deleted.')
    return redirect('employer_jobs')


@login_required
def employer_jobs(request):
    if not request.user.profile.is_employer:
        return redirect('dashboard')
    jobs = Job.objects.filter(employer=request.user).annotate(app_count=Count('applications')).order_by('-created_at')
    return render(request, 'recruitment/employer_jobs.html', {'jobs': jobs})


@login_required
def my_applications(request):
    applications = Application.objects.filter(
        applicant=request.user).select_related('job__employer__employer_profile').order_by('-applied_at')
    status_filter = request.GET.get('status')
    if status_filter:
        applications = applications.filter(status=status_filter)
    return render(request, 'recruitment/my_applications.html', {
        'applications': applications, 'status_choices': Application.STATUS_CHOICES,
        'current_status': status_filter,
    })


@login_required
def application_detail(request, pk):
    if request.user.profile.is_employer:
        application = get_object_or_404(Application, pk=pk, job__employer=request.user)
    else:
        application = get_object_or_404(Application, pk=pk, applicant=request.user)
    return render(request, 'recruitment/application_detail.html', {'application': application})


@login_required
def manage_applications(request, job_pk):
    job = get_object_or_404(Job, pk=job_pk, employer=request.user)
    applications = Application.objects.filter(job=job).select_related(
        'applicant__profile', 'applicant__jobseeker_profile').order_by('-applied_at')
    status_filter = request.GET.get('status')
    if status_filter:
        applications = applications.filter(status=status_filter)
    return render(request, 'recruitment/manage_applications.html', {
        'job': job, 'applications': applications,
        'status_choices': Application.STATUS_CHOICES, 'current_status': status_filter,
    })


@login_required
def update_application_status(request, pk):
    application = get_object_or_404(Application, pk=pk, job__employer=request.user)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Application.STATUS_CHOICES):
            application.status = new_status
            application.employer_notes = request.POST.get('notes', '')
            interview_date = request.POST.get('interview_date')
            if interview_date:
                application.interview_date = interview_date
            application.save()
            status_display = dict(Application.STATUS_CHOICES)[new_status]
            Notification.objects.create(
                user=application.applicant,
                title=f'Application Status: {status_display}',
                message=f'Your application for {application.job.title} is now: {status_display}',
                notification_type='application',
            )
            messages.success(request, f'Status updated to {status_display}.')
    return redirect('manage_applications', job_pk=application.job.pk)


@login_required
def withdraw_application(request, pk):
    application = get_object_or_404(Application, pk=pk, applicant=request.user)
    if request.method == 'POST':
        application.status = 'withdrawn'
        application.save()
        messages.success(request, 'Application withdrawn.')
    return redirect('my_applications')


@login_required
def edit_profile(request):
    profile = request.user.profile
    if request.method == 'POST':
        user_form = UserProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if user_form.is_valid():
            user = request.user
            user.first_name = request.POST.get('first_name', user.first_name)
            user.last_name = request.POST.get('last_name', user.last_name)
            user.email = request.POST.get('email', user.email)
            user.save()
            user_form.save()
            if profile.is_jobseeker and hasattr(user, 'jobseeker_profile'):
                js_form = JobSeekerProfileForm(request.POST, request.FILES, instance=user.jobseeker_profile)
                if js_form.is_valid():
                    js_form.save()
            elif profile.is_employer and hasattr(user, 'employer_profile'):
                emp_form = EmployerProfileForm(request.POST, request.FILES, instance=user.employer_profile)
                if emp_form.is_valid():
                    emp_form.save()
            messages.success(request, 'Profile updated!')
            return redirect('edit_profile')
    else:
        user_form = UserProfileUpdateForm(instance=profile,
            initial={'first_name': request.user.first_name,
                     'last_name': request.user.last_name,
                     'email': request.user.email})
    extra_form = None
    if profile.is_jobseeker and hasattr(request.user, 'jobseeker_profile'):
        extra_form = JobSeekerProfileForm(instance=request.user.jobseeker_profile)
    elif profile.is_employer and hasattr(request.user, 'employer_profile'):
        extra_form = EmployerProfileForm(instance=request.user.employer_profile)
    return render(request, 'recruitment/edit_profile.html', {
        'user_form': user_form, 'extra_form': extra_form, 'profile': profile,
    })


def public_profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(UserProfile, user=user)
    return render(request, 'recruitment/public_profile.html', {'viewed_user': user, 'profile': profile})


@login_required
def notifications(request):
    notifs = Notification.objects.filter(user=request.user)
    notifs.filter(is_read=False).update(is_read=True)
    return render(request, 'recruitment/notifications.html', {'notifications': notifs})


@login_required
def saved_jobs(request):
    saved = SavedJob.objects.filter(user=request.user).select_related(
        'job__employer__employer_profile', 'job__category').order_by('-saved_at')
    return render(request, 'recruitment/saved_jobs.html', {'saved_jobs': saved})


def company_list(request):
    companies = EmployerProfile.objects.select_related('user').annotate(
        active_jobs=Count('user__posted_jobs', filter=Q(user__posted_jobs__is_active=True)))
    search = request.GET.get('search', '')
    if search:
        companies = companies.filter(Q(company_name__icontains=search) | Q(industry__icontains=search))
    return render(request, 'recruitment/company_list.html', {'companies': companies, 'search': search})


def company_detail(request, pk):
    employer = get_object_or_404(EmployerProfile, pk=pk)
    jobs = Job.objects.filter(employer=employer.user, is_active=True).order_by('-created_at')
    return render(request, 'recruitment/company_detail.html', {'employer': employer, 'jobs': jobs})


def about(request):
    features = [
        'Job Search', 'Resume Upload', 'Profile Management',
        'Application Tracking', 'Employer Dashboard', 'Notifications',
        'Company Profiles', 'Skill Matching'
    ]
    return render(request, 'recruitment/about.html', {'features': features})


def contact(request):
    if request.method == 'POST':
        messages.success(request, 'Thank you! We will get back to you soon.')
        return redirect('contact')
    return render(request, 'recruitment/contact.html')
