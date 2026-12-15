# Selvasundari - Django Portfolio

## Run it on your computer (Windows)

1. Install Python 3.10 or newer from python.org (tick "Add Python to PATH").
2. Open this folder in Visual Studio Code, then Terminal > New Terminal.
3. Create and activate a virtual environment:
       python -m venv venv
       venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
4. Install Django:
       pip install -r requirements.txt
5. Create the database tables and load the CV content:
       python manage.py migrate
       python manage.py seed_portfolio
6. Create your admin login (to read contact messages and edit content):
       python manage.py createsuperuser
7. Start the website:
       python manage.py runserver
8. Open http://127.0.0.1:8000/   (admin: http://127.0.0.1:8000/admin/)

## Where to change things

| What                          | File                                                  |
|-------------------------------|-------------------------------------------------------|
| Page order / layout           | portfolio/templates/portfolio/home.html               |
| Menu, fonts, footer           | portfolio/templates/portfolio/base.html               |
| Top banner, headline, photo   | portfolio/templates/portfolio/partials/hero.html      |
| About text                    | portfolio/templates/portfolio/partials/about.html     |
| Skills, Experience, Projects  | portfolio/management/commands/seed_portfolio.py (then run seed_portfolio again) or /admin/ |
| Education                     | portfolio/templates/portfolio/partials/education.html |
| Contact details and form      | portfolio/templates/portfolio/partials/contact.html   |
| Colours and fonts             | portfolio/static/portfolio/css/style.css (top :root block) |
| Photo                         | portfolio/static/portfolio/img/selvasundari.jpg       |
| Downloadable CV               | portfolio/static/portfolio/cv/Selvasundari_CV.pdf     |

## Add GitHub links to projects
Open /admin/ > Projects > paste each GitHub URL in the table > Save.

## Use MySQL instead of SQLite (optional)
    pip install mysqlclient
In config/settings.py replace DATABASES with:
    DATABASES = {"default": {"ENGINE": "django.db.backends.mysql", "NAME": "portfolio",
        "USER": "your_user", "PASSWORD": "your_password", "HOST": "localhost", "PORT": "3306"}}

## Deploy on PythonAnywhere
1. Upload the project (or git clone from GitHub), create a virtualenv, pip install -r requirements.txt.
2. Set environment variables: DJANGO_DEBUG=0, DJANGO_SECRET_KEY=<long random text>,
   DJANGO_ALLOWED_HOSTS=yourusername.pythonanywhere.com
3. python manage.py migrate && python manage.py seed_portfolio && python manage.py collectstatic
4. In the Web tab: set the WSGI file to use config.settings, and add a Static files entry:
   URL /static/  ->  <project folder>/staticfiles
