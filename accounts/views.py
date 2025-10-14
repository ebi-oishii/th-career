from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, ListView, FormView, DetailView, TemplateView
from django.urls import reverse_lazy
from .models import Tag, University, Lab, User, Career
from .forms import AddTagForm, UniversityForm, LabForm, UserRegisterForm, LoginForm, CareerForm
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
        self.request.user.user_tags.add(new_tag)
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
        # ユーザーを保存（フォームのsaveメソッドでcommit=Trueで保存される）
        user = form.save()
        
        # タグの取得または作成（get_or_createを使用）
        university_obj = form.cleaned_data.get('university')
        lab_obj = form.cleaned_data.get('lab')
        major_name = form.cleaned_data.get('major')
        
        # ユーザーのuniversityとlabを設定
        if university_obj:
            user.university = university_obj
            univ_tag, _ = Tag.objects.get_or_create(name=university_obj.name)
            user.user_tags.add(univ_tag)
        
        if lab_obj:
            user.lab = lab_obj
            lab_tag, _ = Tag.objects.get_or_create(name=lab_obj.name)
            user.user_tags.add(lab_tag)
        
        if major_name:
            major_tag, _ = Tag.objects.get_or_create(name=major_name)
            user.user_tags.add(major_tag)
        
        # 変更を保存
        user.save()

        # self.objectを設定
        self.object = user
        
        login(self.request, user)
        
        return super().form_valid(form)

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
    form_class = CareerForm
    
    def get_success_url(self):
        from django.urls import reverse
        return reverse('accounts:user_page')
    
    def form_valid(self, form):
        if not self.request.POST.get("confirm"):
            # 確認画面を表示
            context = self.get_context_data(form=form)
            return render(self.request, "accounts/confirm_add_career.html", context)
        
        # 確認ボタンが押された場合の保存処理
        career = form.save(commit=False)
        career.user = self.request.user  # 現在のユーザーを設定
        career.save()
        
        # ManyToMany関係を保存
        form.save_m2m()
        
        # 成功後のリダイレクト
        from django.http import HttpResponseRedirect
        return HttpResponseRedirect(self.get_success_url())

add_career_view = AddCareerView.as_view()


class UniversityDetailView(DetailView):
    model = University
    template_name = 'accounts/university_detail.html'

university_detail_view = UniversityDetailView.as_view()


class LabDetailView(DetailView):
    model = Lab
    template_name = 'accounts/lab_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        lab = self.get_object()
        
        # 研究室に属するユーザーのキャリアを取得
        careers = Career.objects.filter(user__lab=lab)
        context['careers'] = careers
        context['career_count'] = careers.count()
        
        return context

lab_detail_view = LabDetailView.as_view()