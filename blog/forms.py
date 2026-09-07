from django import forms
from .models import Post

class PostForma(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['sarlavha', 'matn']  # muallif yo'q!
        # ... widgets va labels
        
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RoyxatdanOtishForma(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'Foydalanuvchi nomi',
            'email': 'Email',
        }
        
from .models import Post, Izoh


class IzohForma(forms.ModelForm):
    class Meta:
        model = Izoh
        fields = ['matn']

        widgets = {
            'matn': forms.Textarea(attrs={
                'class': 'forma-textarea',
                'placeholder': 'Izohingizni yozing...',
                'rows': 4
            })
        }

        labels = {
            'matn': '💬 Izoh'
        }