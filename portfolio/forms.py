from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    # Hidden "honeypot" field: real visitors never fill it, spam bots often do.
    website = forms.CharField(required=False, widget=forms.TextInput(attrs={
        "tabindex": "-1", "autocomplete": "off",
    }))

    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@company.com", "autocomplete": "email"}),
            "message": forms.Textarea(attrs={"placeholder": "How can I help?", "rows": 5}),
        }
