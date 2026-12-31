from django import forms
from .models import JobApplication, Interview


class JobApplicationForm(forms.ModelForm):
    class Meta:
        model = JobApplication
        exclude = ['application_date']


class InterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = '__all__'