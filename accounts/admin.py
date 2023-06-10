from django.contrib import admin

from .models import UserInfo, Resume, Job, Messages,MessagesDetail,Notice

admin.site.register(UserInfo)
admin.site.register(Resume)
admin.site.register(Job)
admin.site.register(Messages)
admin.site.register(MessagesDetail)
admin.site.register(Notice)