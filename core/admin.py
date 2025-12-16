# core/admin.py
from django.contrib import admin
from .models import ParentProfile, Child, AgeGuide, ContentCategory, ContentItem, Opportunity, ParentTask, TaskProgress

admin.site.register(ParentProfile)
admin.site.register(Child)
admin.site.register(AgeGuide)
admin.site.register(ContentCategory)
admin.site.register(ContentItem)
admin.site.register(Opportunity)
admin.site.register(ParentTask)
admin.site.register(TaskProgress)



