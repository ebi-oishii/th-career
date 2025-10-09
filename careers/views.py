from django.http import HttpResponse
from django.shortcuts import render
from .models import Career, Company
from django.views.generic import CreateView
from django.forms import ModelForm
from django import forms
import google.generativeai as genai
import os
from django.conf import settings
from .prompt_templates import COMPANY_DESCRIPTION_PROMPT_TEMPLATE, FALLBACK_COMPANY_DESCRIPTION_TEMPLATE, JOB_DESCRIPTION_PROMPT_TEMPLATE, FALLBACK_JOB_DESCRIPTION_TEMPLATE
# Create your views here.

class CompanyForm(ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'sector']

class CreateCompanyView(CreateView):
    model = Company
    form_class = CompanyForm
    template_name = 'careers/test_create_company.html'
    def get_success_url(self):
        # 成功後のリダイレクト先
        from django.urls import reverse
        return reverse('careers:create_company')
    
    def form_valid(self, form):
        if not self.request.POST.get("confirm"):
            # 確認画面を表示
            context = self.get_context_data(form=form)
            
            # Gemini APIを使ってcompany_descriptionを生成
            try:
                # Gemini APIの設定（環境変数からAPIキーを取得）
                api_key = os.getenv('GEMINI_API_KEY')
                if not api_key:
                    raise ValueError("GEMINI_API_KEY environment variable is not set")
                
                genai.configure(api_key=api_key)
                
                prompt = COMPANY_DESCRIPTION_PROMPT_TEMPLATE.format(
                    name = form.cleaned_data.get('name'),
                    sector = form.cleaned_data.get('sector'),
                )
                
                genai_model = genai.GenerativeModel('gemini-2.5-flash')
                response = genai_model.generate_content(prompt)
                generated_company_description = response.text if hasattr(response, "text") else ""
                
            except Exception as e:
                # API エラーの場合はデフォルト文章
                generated_company_description = FALLBACK_COMPANY_DESCRIPTION_TEMPLATE.format(
                    name=form.cleaned_data.get('name'),
                    sector=form.cleaned_data.get('sector')
                )
            
            context["generated_company_description"] = generated_company_description
            context["preview"] = True
            return render(self.request, "careers/test_confirm_company.html", context)
        # confirmがある場合は保存処理を行う
        # フォームを保存
        company = form.save(commit=False)
        # descriptionを手動で設定
        if self.request.POST.get("description"):
            company.description = self.request.POST.get("description")
        company.save()
        
        # 成功後のリダイレクト
        from django.http import HttpResponseRedirect
        return HttpResponseRedirect(self.get_success_url())
    
    def form_invalid(self, form):
        # フォームが無効な場合はエラーメッセージを表示
        return render(self.request, 'careers/test_create_company.html', {'form': form})



class CareerForm(ModelForm):
    class Meta:
        model = Career
        fields = ['title', 'location', 'salary_range', 'requirements']

class CreateCareerView(CreateView):
    model = Career
    form_class = CareerForm
    template_name = 'careers/test_create_career.html'
    def get_success_url(self):
        # 成功後のリダイレクト先
        from django.urls import reverse
        return reverse('careers:create_career')
    
    # フォーム入力後、処理を行い確認画面を表示し、確認ボタンが押された後に保存する
    def form_valid(self, form):
        if not self.request.POST.get("confirm"):
            # 確認画面を表示
            context = self.get_context_data(form=form)
            
            # Gemini APIを使ってjob_descriptionを生成
            try:
                # Gemini APIの設定（環境変数からAPIキーを取得）
                api_key = os.getenv('GEMINI_API_KEY')
                if not api_key:
                    raise ValueError("GEMINI_API_KEY environment variable is not set")
                
                genai.configure(api_key=api_key)
                
                prompt = JOB_DESCRIPTION_PROMPT_TEMPLATE.format(
                    title=form.cleaned_data.get('title'),
                    location=form.cleaned_data.get('location'),
                    salary_range=form.cleaned_data.get('salary_range', '未記載')
                )
                
                genai_model = genai.GenerativeModel('gemini-2.5-flash')
                response = genai_model.generate_content(prompt)
                generated_job_description = response.text if hasattr(response, "text") else ""
                
            except Exception as e:
                # API エラーの場合はデフォルト文章
                generated_job_description = FALLBACK_JOB_DESCRIPTION_TEMPLATE.format(
                    title=form.cleaned_data.get('title'),
                    location=form.cleaned_data.get('location')
                )
            
            context["generated_job_description"] = generated_job_description
            context["preview"] = True
            return render(self.request, "careers/test_confirm_career.html", context)
        # confirmがある場合は保存処理を行う
        # フォームを保存
        career = form.save(commit=False)
        # job_descriptionを手動で設定
        if self.request.POST.get("job_description"):
            career.job_description = self.request.POST.get("job_description")
        career.save()
        
        # 成功後のリダイレクト
        from django.http import HttpResponseRedirect
        return HttpResponseRedirect(self.get_success_url())