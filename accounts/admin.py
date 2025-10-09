from django.contrib import admin
from .models import Tag, University, Lab, User
    
# Register your models here.

admin.site.register(Tag)
admin.site.register(University)
admin.site.register(Lab)
admin.site.register(User)
