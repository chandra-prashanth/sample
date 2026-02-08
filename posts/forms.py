from django import forms
from .models import Post


# class Postcreationform(forms.Form):
#     title = forms.CharField(max_length=225)
#     content = forms.CharField(max_length=500)
#     author = forms.CharField(max_length=255)

class Postcreationform(forms.ModelForm):


    class Meta:
        model = Post
        fields = '__all__'
    