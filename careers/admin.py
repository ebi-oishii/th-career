from django.contrib import admin

# Register your models here.
from .models import Career, Company, Tag

class CareerAdmin(admin.ModelAdmin):
    list_display = (
        'career_id',
        'title',
        'location',
        'salary_range',
        'job_description',
        'requirements',
        'created_at',
        'updated_at',
    )
    search_fields = ('title', 'location', 'salary_range')
    list_filter = ('location', 'created_at', 'updated_at')

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'sector', 'created_at')
    list_filter = ('sector', 'created_at', 'tags')
    search_fields = ('name', 'sector', 'description')
    filter_horizontal = ('tags',)  # タグ選択を横並びで表示
    readonly_fields = ('company_id', 'created_at', 'updated_at')
    fieldsets = (
        ('基本情報', {
            'fields': ('company_id', 'name', 'sector')
        }),
        ('詳細情報', {
            'fields': ('description', 'tags')
        }),
        ('システム情報', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'color', 'created_at')
    search_fields = ('name',)
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)
    fieldsets = (
        ('基本情報', {
            'fields': ('name', 'color')
        }),
        ('システム情報', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

admin.site.register(Career, CareerAdmin)
