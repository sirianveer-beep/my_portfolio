from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import About, Education, Experience, Skill, Project, Contact

def home(request):
    about = About.objects.first()
    featured_projects = Project.objects.filter(is_featured=True)[:3]
    skills = Skill.objects.all()
    return render(request, 'portfolio/home.html', {
        'about': about,
        'featured_projects': featured_projects,
        'skills': skills,
    })

def about(request):
    about = About.objects.first()
    educations = list(Education.objects.all().order_by('-year_start'))
    experiences = list(Experience.objects.all().order_by('-year_start'))

    if not educations:
        class StaticEducation:
            def __init__(self, degree, institution, year_start, year_end=None, description=''):
                self.degree = degree
                self.institution = institution
                self.year_start = year_start
                self.year_end = year_end
                self.description = description

        educations = [
            StaticEducation(
                degree='BCA (Bachelor of Computer Applications)',
                institution='Sharanabasva University, Gulbarga',
                year_start=2022,
                year_end=None,
                description='Still Pursuing'
            ),
            StaticEducation(
                degree='PUC (Pre-University Course)',
                institution='Muktambika PUC College, Gulbarga',
                year_start=2020,
                year_end=2022,
                description='Percentage: 76%'
            ),
            StaticEducation(
                degree='10th — SSLC',
                institution='Govt. High School, Mangalagi',
                year_start=2019,
                year_end=2020,
                description='Percentage: 78.6%'
            ),
        ]

    if not experiences:
        class StaticExperience:
            def __init__(self, title, company, year_start, year_end=None, is_current=False, description=''):
                self.title = title
                self.company = company
                self.year_start = year_start
                self.year_end = year_end
                self.is_current = is_current
                self.description = description

        experiences = [
            StaticExperience(
                title='Web Development Intern',
                company='Digisnare Technologies, Gulbarga',
                year_start=2024,
                year_end=None,
                is_current=True,
                description='Completed 3 months of internship experience working on web development projects using Django and Python.'
            ),
        ]

    return render(request, 'portfolio/about.html', {
        'about': about,
        'educations': educations,
        'experiences': experiences,
    })

def projects(request):
    db_projects = list(Project.objects.all().order_by('-created_at'))
    if not db_projects:
        class StaticProject:
            def __init__(self, title, description, tech_stack, github_link='', live_link='', is_featured=False, emoji='💻'):
                self.title = title
                self.description = description
                self.tech_stack = tech_stack
                self.github_link = github_link
                self.live_link = live_link
                self.is_featured = is_featured
                self.emoji = emoji

        db_projects = [
            StaticProject(
                title='Course Recommendation System',
                description='A smart system that recommends personalized courses to students based on their interests, skills, and learning goals using machine learning algorithms.',
                tech_stack='Python Django Machine-Learning Scikit-learn HTML CSS Bootstrap',
                is_featured=True,
                emoji='🎓'
            ),
            StaticProject(
                title='E-Commerce Website',
                description='A fully functional e-commerce platform with product listings, shopping cart, user authentication, and order management.',
                tech_stack='Django Python Bootstrap JavaScript SQLite',
                emoji='🛒'
            ),
            StaticProject(
                title='Job Portal',
                description='A job portal connecting job seekers and recruiters. Features include job listings, resume upload, application tracking, and employer dashboard.',
                tech_stack='Django Python HTML CSS Bootstrap SQLite',
                emoji='💼'
            ),
            StaticProject(
                title='Personal Portfolio',
                description='A personal portfolio website built with Django showcasing projects, skills, experience and a contact form.',
                tech_stack='Django Python Bootstrap CSS JavaScript',
                emoji='🌐'
            ),
        ]
    return render(request, 'portfolio/projects.html', {'projects': db_projects})

def skills_view(request):
    frontend = list(Skill.objects.filter(category='frontend'))
    backend = list(Skill.objects.filter(category='backend'))
    database = list(Skill.objects.filter(category='database'))
    tools = list(Skill.objects.filter(category='tools'))

    if not frontend and not backend and not database and not tools:
        class StaticSkill:
            def __init__(self, name, proficiency):
                self.name = name
                self.proficiency = proficiency

        frontend = [
            StaticSkill('HTML', 90),
            StaticSkill('CSS', 85),
            StaticSkill('JavaScript', 75),
        ]
        backend = [
            StaticSkill('Python', 90),
            StaticSkill('Django', 85),
        ]
        database = [
            StaticSkill('SQLite', 80),
            StaticSkill('MongoDB', 70),
        ]
        tools = [
            StaticSkill('XAMPP', 75),
        ]

    return render(request, 'portfolio/skills.html', {
        'frontend': frontend, 'backend': backend,
        'database': database, 'tools': tools,
    })

def contact(request):
    about = About.objects.first()
    if request.method == 'POST':
        name    = request.POST.get('name')
        email   = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        # Save to database
        Contact.objects.create(
            name=name, email=email,
            subject=subject, message=message,
        )

        # Send email notification
        try:
            send_mail(
                subject=f'Portfolio Contact: {subject}',
                message=f'Name: {name}\nEmail: {email}\n\nMessage:\n{message}',
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
        except Exception:
            pass  # Still show success even if email fails

        messages.success(request, 'Your message has been sent successfully!')
        return redirect('contact')
    return render(request, 'portfolio/contact.html', {'about': about})