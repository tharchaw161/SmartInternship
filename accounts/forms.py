
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, InternshipRequest


class CustomUserCreationForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        label="Email Address"
    )

    student_id = forms.CharField(
        required=True,
        label="Student ID"
    )

    faculty = forms.CharField(
        required=True,
        label="Faculty"
    )

    class Meta:
        model = CustomUser
        fields = [
            'username',
            'email',
            'student_id',
            'faculty',
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'STUDENT'

        if commit:
            user.save()

        return user


class InternshipRequestForm(forms.ModelForm):

    class Meta:
        model = InternshipRequest
        fields = [
            'company_name',
            'internship_position',
            'description',
        ]

        widgets = {
            'description': forms.Textarea(attrs={
                'rows': 5
            }),
        }
