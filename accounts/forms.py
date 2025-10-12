from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Tag, University, Lab, User, UserCareer

class AddTagForm(forms.ModelForm):
    class Meta:
        model = Tag
        fields = ['name']

class UniversityForm(forms.ModelForm):
    class Meta:
        model = University
        fields = ['name']
        
class LabForm(forms.ModelForm):
    university = forms.ModelChoiceField(queryset=University.objects.all(), empty_label="大学を選択")
    class Meta:
        model = Lab
        fields = ['name', 'university']


class UserCareerForm(forms.ModelForm):
    class Meta:
        model = UserCareer
        fields = ['career', 'rate']

class UserRegisterForm(UserCreationForm):
    university = forms.ModelChoiceField(queryset=University.objects.all(), label="大学名", empty_label="大学を選択")
    lab = forms.ModelChoiceField(queryset=Lab.objects.all(), label="研究室名", empty_label="研究室を選択")
    usable_password = None
    class Meta:
        model = User
        fields = ['username', 'email', 'academic_degree', 'major']



class LoginForm(forms.Form):
    email = forms.EmailField(label="メールアドレス")
    password = forms.CharField(label="パスワード", widget=forms.PasswordInput)
