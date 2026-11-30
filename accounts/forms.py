from django import forms
from django.contrib.auth.models import User

class LoginForm(forms.Form):
    username = forms.CharField(max_length=50, label=False, widget=forms.TextInput(attrs={
        "placeholder": "Enter your username"
    }))
    password = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        "placeholder": "Enter your password"
    }))

class RegisterForm(forms.ModelForm):
    password = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        "placeholder": "Enter your Password"
    }))
    password2 = forms.CharField(label=False, widget=forms.PasswordInput(attrs={
        "placeholder": "Confirm Password"
    }))

    class Meta:
        model = User
        fields = ['username', 'email']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter your username'}),
            'email': forms.TextInput(attrs={'placeholder': 'Enter your email'})
        }
        labels = {
            'username': '',
            'email': ''
        }

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists!")
        return username

    def clean_email(self):
            email = self.cleaned_data['email']
    
            if User.objects.filter(email=email).exists():
                raise forms.ValidationError("Email already exists!")
            return email

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            raise forms.ValidationError("Passwords don't match!")
        else:
            return cd["password2"]