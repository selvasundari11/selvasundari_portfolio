from django.contrib import messages
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ContactForm
from .models import Experience, Project, SkillGroup


def home(request):
    """Single-page portfolio. Also handles the contact form."""
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Silently drop the message if the hidden honeypot field was filled.
            if not form.cleaned_data.get("website"):
                form.save()
            messages.success(request, "Thank you. Your message has been sent.")
            return redirect(f"{reverse('home')}#contact")
    else:
        form = ContactForm()

    context = {
        "skill_groups": SkillGroup.objects.all(),
        "experiences": Experience.objects.all(),
        "projects": Project.objects.all(),
        "form": form,
    }
    return render(request, "portfolio/home.html", context)
