from django import forms
from .models import News, Category


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        # fields = ['title', 'description', 'image', 'video', 'category', 'published']
        exclude = ['views']
        labels = {"title": "Maqola ismi"}
        widgets = {
            'title': forms.TextInput(attrs={
                "style": "width: 300px; background-color: red; border-radius: 20px; padding: 10px;"
            }),
            "description": forms.Textarea(attrs={}),
        }