from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Tag, University, Lab, User, Career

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


class CareerForm(forms.ModelForm):
    class Meta:
        model = Career
        fields = ['company', 'rate']

class UserRegisterForm(UserCreationForm):
    university = forms.ModelChoiceField(queryset=University.objects.all(), label="大学名", empty_label="大学を選択")
    lab = forms.ModelChoiceField(queryset=Lab.objects.all(), label="研究室名", empty_label="研究室を選択")
    email = forms.EmailField(label="メールアドレス")
    academic_degree = forms.ChoiceField(choices=[
        ('BACHELOR', '学士'),
        ('MASTER', '修士'),
        ('DOCTOR', '博士'),
        ('POSTDOC', 'ポスドク'),
        ('OTHER', 'その他'),
    ], label="学歴", required=False)
    major = forms.CharField(label="専攻", max_length=100, required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'academic_degree', 'major', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Django 5.x系で追加されるusable_passwordフィールドを削除
        if 'usable_password' in self.fields:
            del self.fields['usable_password']
    
    def save(self, commit=True):
        user = super().save(commit=False)
        # パスワード認証を強制的に有効化
        user.set_password(self.cleaned_data["password1"])
        # usable_passwordを常にTrueに設定
        user.usable_password = True
        if commit:
            user.save()
        return user



class LoginForm(forms.Form):
    email = forms.EmailField(label="メールアドレス")
    password = forms.CharField(label="パスワード", widget=forms.PasswordInput)
