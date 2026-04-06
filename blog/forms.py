from django import forms
from .models import  Comments
class CommentsForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = '__all__'
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': '3',
                'placeholder': 'izoh qoldiring...'
            }),
        }