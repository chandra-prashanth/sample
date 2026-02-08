from django import forms
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth.models import User


"""
    signupform attributes
    username
    email
    password
    confrim

    LoginForm attributes
    username
    password
"""
# class signupform(forms.Form):
#     username = forms.TextInput(widget=forms.TextInput(attrs={"class":"form-control"}))
#     email = forms.EmailField(widget=forms.TextInput(attrs={"class":"form-control"}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control"}))
#     confirm = forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control"}))

class  signupform(UserCreationForm):
    def __init__(self, *args, **kwargs):
        super(UserCreationForm,self).__init__(*args, **kwargs)
        self.fields["username"].label = "Your Username"
        self.fields["username"].widget = forms.TextInput(attrs={"class":"form-control"})

        self.fields["email"].label = "Your Email"
        self.fields["email"].widget = forms.EmailInput(attrs={"class":"form-control"})
         
        self.fields["password1"].label = "Your password"
        self.fields["password1"].widget = forms.PasswordInput(attrs={"class":"form-control"})

        self.fields["password2"].label = "confirm your password"
        self.fields["password2"].widget = forms.PasswordInput(attrs={"class":"form-control"})

   
    class Meta:
        model = User
        fields = ["username","email","password1","password2"]


# class Loginform(forms.Form):
#     username = forms.CharField(widget=forms.TextInput(attrs={"class":"form-control"}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={"class":"form-control"}))

class Loginform(AuthenticationForm):
     def __init__(self, *args, **kwargs):
        super(Loginform,self).__init__(*args, **kwargs)
        self.fields["username"].label = "Username"
        self.fields["username"].widget = forms.TextInput(attrs={"class":"form-control"})

        self.fields["password"].label = "Password"
        self.fields["password"].widget = forms.PasswordInput(attrs={"class":"form-control"})


