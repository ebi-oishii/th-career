from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser
from careers.models import Company, Career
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


class UserCareer(models.Model):
    career = models.ForeignKey(Career, on_delete=models.CASCADE, verbose_name="キャリア")
    #評価項目を入れる
    rate = models.IntegerField(verbose_name="評価")


class User(AbstractUser):
    user_id = models.UUIDField(verbose_name="ユーザーID", default=uuid.uuid4, editable=False, primary_key=True)
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE, verbose_name="研究室", blank=True, null=True)
    academic_degree = models.CharField(verbose_name="学歴", choices=ACADEMIC_DEGREE_CHOICES, max_length=100, blank=True, null=True)
    major = models.CharField(verbose_name="専攻", max_length=100, blank=True, null=True)
    is_graduated = models.BooleanField(verbose_name="卒業済み", default=False)
    job_finding_status = models.CharField(verbose_name="就職活動状況", choices=JOB_FINDING_STATUS_CHOICES, max_length=100, blank=True, null=True)
    employment_company = models.ForeignKey(Company, blank=True, verbose_name="就職先")
    
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="タグ")
    careers = models.ManyToManyField(UserCareer, blank=True, verbose_name="登録キャリア")

    is_authorized_editor = models.BooleanField(verbose_name="承認済みエディター", default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
