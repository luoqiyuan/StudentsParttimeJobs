from django.contrib import admin

from .models import UserInfo, Resume,Job

admin.site.register(UserInfo)
admin.site.register(Resume)
admin.site.register(Job)
