from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser
from companies.models import Company
# Create your models here.

ACADEMIC_DEGREE_CHOICES = [
    ('BACHELOR', '学士'),
    ('MASTER', '修士'),
    ('DOCTOR', '博士'),
    ('POSTDOC', 'ポスドク'),
    ('OTHER', 'その他'),
]

JOB_FINDING_STATUS_CHOICES = [
    ('NOT_STARTED', '未着手'),
    ('IN_PROGRESS', '進行中'),
    ('GOT_OFFER', '内定'),
    ('COMPLETED', '終了'),
]

class Tag(models.Model):
    name = models.CharField(verbose_name="タグ名", max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "タグ"
        verbose_name_plural = "タグ"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class University(models.Model):
    university_id = models.UUIDField(verbose_name="大学ID", default=uuid.uuid4, editable=False, primary_key=True)
    name = models.CharField(verbose_name="大学名", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "大学"
        verbose_name_plural = "大学"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Lab(models.Model):
    lab_id = models.UUIDField(verbose_name="研究室ID", default=uuid.uuid4, editable=False, primary_key=True)
    name = models.CharField(verbose_name="研究室名", max_length=100)
    university = models.ForeignKey(University, on_delete=models.CASCADE, verbose_name="大学")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "研究室"
        verbose_name_plural = "研究室"
        ordering = ['name']
    
    def __str__(self):
        return self.name

class User(AbstractUser):
    user_id = models.UUIDField(verbose_name="ユーザーID", default=uuid.uuid4, editable=False, unique=True)
    university = models.ForeignKey(University, on_delete=models.CASCADE, verbose_name="大学", blank=True, null=True)
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE, verbose_name="研究室", blank=True, null=True)
    academic_degree = models.CharField(verbose_name="学歴", choices=ACADEMIC_DEGREE_CHOICES, max_length=100, blank=True, null=True)
    major = models.CharField(verbose_name="専攻", max_length=100, blank=True, null=True)
    is_graduated = models.BooleanField(verbose_name="卒業済み", default=False)
    job_finding_status = models.CharField(verbose_name="就職活動状況", choices=JOB_FINDING_STATUS_CHOICES, max_length=100, blank=True, null=True)
    employment_company = models.ForeignKey(Company, blank=True, null=True, verbose_name="就職先", on_delete=models.SET_NULL)
    
    user_tags = models.ManyToManyField(Tag, blank=True, verbose_name="ユーザータグ")

    is_authorized_editor = models.BooleanField(verbose_name="承認済みエディター", default=False)
    usable_password = models.BooleanField(verbose_name="パスワード認証有効", default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    

##########ここからキャリア関連#########
class CareerTag(models.Model):
    name = models.CharField(verbose_name="キャリアタグ名", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "キャリアタグ"
        verbose_name_plural = "キャリアタグ"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Career(models.Model):
    career_id = models.UUIDField(verbose_name="キャリアID", default=uuid.uuid4, editable=False, primary_key=True)
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name="会社")
    career_tags = models.ManyToManyField(CareerTag, blank=True, verbose_name="キャリアタグ")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="ユーザー")
    #評価項目を入れる
    is_accepted = models.BooleanField(verbose_name="内定", default=False)
    rate = models.IntegerField(verbose_name="評価")

##########ここまでキャリア関連#########


