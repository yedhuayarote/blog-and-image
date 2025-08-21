from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, AuthenticationForm
from .models import User, Post, Comment


class UserRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(required=True)
    contact_number = forms.CharField(max_length=15, required=False)
    profile_pic = forms.ImageField(required=False)

    class Meta:
        model = User
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "contact_number",
            "profile_pic",
            "password1",
            "password2",
        ]



class UserLoginForm(AuthenticationForm):
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"class": "form-control"}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control"}))



class UserUpdateForm(UserChangeForm):
    password = None  # hide password field
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "email",
            "contact_number",
            "profile_pic",
        ]


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "image"]



class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'profile_pic']
