from django import forms
from .models import Volunteer, Sponsor, ContactMessage

class VolunteerForm(forms.ModelForm):
    class Meta:
        model = Volunteer
        fields = ['name','email','phone','message']
        widgets = {
            'message': forms.Textarea(attrs={'rows':3})
        }

class SponsorForm(forms.ModelForm):
    class Meta:
        model = Sponsor
        fields = ['name','email','amount','message']
        widgets = {'message': forms.Textarea(attrs={'rows':3})}

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name','email','subject','message']
        widgets = {'message': forms.Textarea(attrs={'rows':4})}
