from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'specialization', 'city', 'hospital', 'phone', 'fee', 'rating']

