"""Fill the database with the portfolio content taken from the CV.

Run:  python manage.py seed_portfolio
Running it again resets Skills, Experience and Projects to this content.
To change text later, edit it here and run the command again, or use /admin/.
"""
from django.core.management.base import BaseCommand

from portfolio.models import Experience, Project, SkillGroup

SKILLS = [
    ("Frontend", "HTML, CSS, JavaScript, React.js, Angular"),
    ("Backend", "Python, Django, Node.js, REST APIs"),
    ("Databases", "MySQL, MSSQL, MongoDB, CRUD operations, schema design"),
    ("Tools", "Visual Studio Code, GitHub, PythonAnywhere"),
    ("Office", "MS Word, Excel, PowerPoint, Access"),
]

EXPERIENCE = [
    {
        "role": "Python Full-Stack Intern",
        "organisation": "Al Essa Company",
        "place": "Kuwait",
        "period": "6 months",
        "points": (
            "Built registration and user-management web pages with Django.\n"
            "Added validation to every registration field for reliable data handling.\n"
            "Created the full login flow: registration, login, welcome, profile and change-password pages.\n"
            "Set up SMTP email verification so only verified users can log in.\n"
            "Designed Administrator and User roles, with full CRUD for administrators.\n"
            "Deployed Django projects to PythonAnywhere with a MySQL backend."
        ),
    },
    {
        "role": "Certificate in Python Full Stack Development",
        "organisation": "Vetri Technology Solutions (ISO 9001:2015 certified)",
        "place": "Tenkasi, India",
        "period": "Jul 2025 - Jan 2026",
        "points": (
            "Completed a 7-month course with grade A+ (87.13%), including an internship period.\n"
            "Built responsive full-stack applications with HTML, CSS, JavaScript, Python, Django, React.js and MySQL.\n"
            "Implemented authentication, form validation and role-based access workflows.\n"
            "Configured RESTful API endpoints and relational database schemas."
        ),
    },
    {
        "role": "Software Developer",
        "organisation": "Origin Wave TechSoft Pvt. Ltd.",
        "place": "Chennai, India",
        "period": "Feb 2014 - Jul 2018",
        "points": (
            "Built web form pages for internal and client applications, connected to relational databases.\n"
            "Developed user management, registration and secure login for a finance website, with role-based access.\n"
            "Turned client requirements into responsive web screens together with senior developers.\n"
            "Maintained databases, optimised queries and scheduled automated newsletters by user role.\n"
            "Ran functional and cross-browser testing and fixed production bugs through root-cause analysis."
        ),
    },
]

PROJECTS = [
    {
        "title": "Kuwait National Day Events 2026",
        "description": "An events website for Kuwait National Day. A React.js frontend shows event listings from a Django backend and a MySQL database.",
        "stack": "React.js, Django, MySQL",
        "featured": True,
    },
    {
        "title": "Job Portal Website",
        "description": "A job portal with a React.js interface, Django backend and MySQL database for user accounts and job data.",
        "stack": "React.js, Django, MySQL",
    },
    {
        "title": "Wholesale Shop Website",
        "description": "A shop site with a product catalogue managed through full create, read, update and delete operations.",
        "stack": "Django, MySQL",
    },
    {
        "title": "User Registration Page",
        "description": "Registration with form validation, email verification and a secure login flow.",
        "stack": "Django, MySQL",
    },
    {
        "title": "Learning Website",
        "description": "A learning website built with Django and a relational MySQL database.",
        "stack": "Django, MySQL",
    },
]


class Command(BaseCommand):
    help = "Load the portfolio content (skills, experience, projects) from the CV."

    def handle(self, *args, **options):
        SkillGroup.objects.all().delete()
        Experience.objects.all().delete()
        Project.objects.all().delete()

        for order, (name, skills) in enumerate(SKILLS):
            SkillGroup.objects.create(name=name, skills=skills, order=order)
        for order, item in enumerate(EXPERIENCE):
            Experience.objects.create(order=order, **item)
        for order, item in enumerate(PROJECTS):
            Project.objects.create(order=order, **item)

        self.stdout.write(self.style.SUCCESS("Portfolio content loaded."))

GITHUB = "https://github.com/selvasundari11"

PROJECTS = [
    {
        "title": "Kuwait National Day Events 2026",
        "description": "An events website for Kuwait National Day. A React.js frontend shows event listings from a Django backend and a MySQL database.",
        "stack": "React.js, Django, MySQL",
        "live_url": "https://kuwait-national-day.netlify.app/",
        "github_url": GITHUB,
        "featured": True,
    },
    {
        "title": "Job Portal Website",
        "description": "A job portal with a React.js interface, Django backend and MySQL database for user accounts and job data.",
        "stack": "React.js, Django, MySQL",
        "live_url": "https://selvaproject.netlify.app/",
        "github_url": GITHUB,
    },
    {
        "title": "MSN Malligai Wholesale Shop",
        "description": "A shop site with a product catalogue managed through full create, read, update and delete operations.",
        "stack": "Django, MySQL",
        "live_url": "https://sharwin.pythonanywhere.com/",
        "github_url": GITHUB,
    },
    {
        "title": "User Registration Page",
        "description": "Registration with form validation, email verification and a secure login flow.",
        "stack": "Django, MySQL",
        "live_url": "https://selvasundari.pythonanywhere.com/",
        "github_url": GITHUB,
    },
    {
        "title": "Learning Website",
        "description": "A learning website built with Django and a relational MySQL database.",
        "stack": "Django, MySQL",
        "github_url": GITHUB,
    },
    {
        "title": "This Portfolio",
        "description": "The website you are viewing. Built with Django, with content managed from the Django admin and a contact form that saves messages to the database.",
        "stack": "Django, HTML, CSS, JavaScript",
        "github_url": GITHUB,
    },
]