from django import forms
from .models import Movie, Category

class MovieForm(forms.ModelForm):
    class Meta:
        model = Movie
        fields = [
            'title', 'poster', 'description', 'release_date',
            'actors', 'rating', 'category', 'youtube_trailer'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter movie title'}),
            'poster': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Movie description'}),
            'release_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'actors': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Comma-separated names'}),
            'rating': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0 - 10'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'youtube_trailer': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'YouTube trailer URL'}),
        }


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name', 'slug']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Category name'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Unique slug name'}),
        }
