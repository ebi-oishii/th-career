from django.db import models

import uuid

SECTOR_CHOICES = [
    ('IT', 'IT・ソフトウェア'),
    ('MANUFACTURING', '製造業'),
    ('FINANCE', '金融'),
    ('RETAIL', '小売'),
    ('HEALTHCARE', '医療・ヘルスケア'),
    ('EDUCATION', '教育'),
    ('CONSTRUCTION', '建設'),
    ('TRANSPORT', '運輸'),
    ('OTHER', 'その他'),
]

class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, verbose_name="タグ名")
    color = models.CharField(max_length=7, default="#007bff", verbose_name="色")  # HEX色コード
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "タグ"
        verbose_name_plural = "タグ"
        ordering = ['name']
    
    def __str__(self):
        return self.name

# Create your models here.

class Company(models.Model):
    company_id = models.UUIDField(verbose_name="会社ID", default=uuid.uuid4, editable=False, primary_key=True)
    name = models.CharField(max_length=100, verbose_name="会社名")
    sector = models.CharField(max_length=30, choices=SECTOR_CHOICES, verbose_name="業界", default='OTHER')
    description = models.TextField(verbose_name="会社説明", blank=True)
    tags = models.ManyToManyField(Tag, blank=True, verbose_name="タグ")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "会社"
        verbose_name_plural = "会社"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name

# class Career(models.Model):
#     career_id = models.UUIDField(verbose_name="キャリアID", default=uuid.uuid4, editable=False, primary_key=True)
#     title = models.CharField(max_length=200, verbose_name="求人タイトル")
#     location = models.CharField(max_length=100, verbose_name="勤務地")
#     salary_range = models.CharField(max_length=50, verbose_name="給与", blank=True)
#     job_description = models.TextField(verbose_name="仕事内容")
#     requirements = models.TextField(verbose_name="応募要件", blank=True)
    
#     company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name="会社")
#     created_at = models.DateTimeField(auto_now_add=True)
#     updated_at = models.DateTimeField(auto_now=True)