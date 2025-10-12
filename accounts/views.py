from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView, FormView, DetailView, TemplateView
from django.urls import reverse_lazy
from .models import Tag, University, Lab, User
from .forms import AddTagForm, UniversityForm, LabForm, UserRegisterForm, LoginForm, UserCareerForm
from django.contrib.auth import logout
from django.views import View
from django.contrib.auth import login

from django.db.models import Q
# Create your views here.

class AddTagView(FormView):
    model = Tag
    form_class = AddTagForm
    template_name = 'accounts/add_tag.html'
    success_url = reverse_lazy('accounts:user_page')

    def form_valid(self, form):
        response = super().form_valid(form)
        new_tag, _ = Tag.objects.get_or_create(name=form.cleaned_data.get('name'))
        self.request.user.tags.add(new_tag)
        return response

add_tag_view = AddTagView.as_view()


class RegisterUniversityView(CreateView):
    model = University
    form_class = UniversityForm
    template_name = 'accounts/register_university.html'
    success_url = reverse_lazy('accounts:user_page')

register_university_view = RegisterUniversityView.as_view()


class RegisterLabView(CreateView):
    model = Lab
    form_class = LabForm
    template_name = 'accounts/register_lab.html'
    success_url = reverse_lazy('accounts:user_page')

register_lab_view = RegisterLabView.as_view()


class UserRegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'accounts/user_register.html'
    success_url = reverse_lazy('accounts:user_page')

    def form_valid(self, form):
        # UserCreationFormは自動的にパスワードをハッシュ化して保存
        response = super().form_valid(form)

        # タグの取得または作成（get_or_createを使用）
        university_obj = form.cleaned_data.get('university')
        lab_obj = form.cleaned_data.get('lab')
        major_name = form.cleaned_data.get('major')
        
        univ_tag, _ = Tag.objects.get_or_create(name=university_obj.name)
        lab_tag, _ = Tag.objects.get_or_create(name=lab_obj.name)
        major_tag, _ = Tag.objects.get_or_create(name=major_name)
        
        # ユーザーが保存された後にタグを追加
        self.object.tags.add(univ_tag)
        self.object.tags.add(lab_tag)
        self.object.tags.add(major_tag)
        
        return response

user_register_view = UserRegisterView.as_view()


class LoginView(FormView):
    form_class = LoginForm
    template_name = 'accounts/login.html'
    
    def form_valid(self, form):
        email = form.cleaned_data.get('email')
        password = form.cleaned_data.get('password')
        
        try:
            user = User.objects.get(email=email)
            if user.check_password(password):
                login(self.request, user)
                return super().form_valid(form)
            else:
                form.add_error('password', 'パスワードが正しくありません。')
                return super().form_invalid(form)
        except User.DoesNotExist:
            form.add_error('email', 'このメールアドレスは登録されていません。')
            return super().form_invalid(form)

    def get_success_url(self):
        return reverse_lazy('accounts:user_page')

login_view = LoginView.as_view()


class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('accounts:login')

logout_view = LogoutView.as_view()


class UserPageView(TemplateView):
    template_name = 'accounts/user_page.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user'] = self.request.user
        return context

user_page_view = UserPageView.as_view()


class AddCareerView(CreateView):
    template_name = 'accounts/add_career.html'
    form_class = UserCareerForm
    
    def form_valid(self, form):
        if not self.request.POST.get("confirm"):
            context = self.get_context_data(form=form)
            return render(self.request, "careers/confirm_add_career.html", context)
        
        super().form_valid(form)

add_career_view = AddCareerView.as_view()

