# blog/forms.py
from django import forms
from .models import Comment


# 📧 Postni email orqali ulashish uchun forma
class EmailPostForm(forms.Form):
    name = forms.CharField(
        max_length=25,
        label="Ismingiz",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ismingiz'})
    )
    email = forms.EmailField(
        label="Sizning email",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Sizning email'})
    )
    to = forms.EmailField(
        label="Qabul qiluvchi email",
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Qabul qiluvchi email'})
    )
    comments = forms.CharField(
        required=False,
        label="Izoh",
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Izoh yozing (ixtiyoriy)'})
    )


# 💬 Izoh formasi
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['name', 'email', 'body']
        labels = {'name': 'Ismingiz', 'email': 'Email', 'body': 'Izoh'}
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ismingiz'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'body': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Izoh yozing'})
        }


# 🔍 Qidiruv formasi
class SearchForm(forms.Form):
    query = forms.CharField(
        max_length=100,
        label="Qidiruv",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Qidirish...'})
    )






