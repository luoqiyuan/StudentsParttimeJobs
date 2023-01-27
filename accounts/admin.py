from django.contrib import admin

from .models import UserInfo, Resume
from django.contrib.auth.admin import UserAdmin

# admin.site.register(UserAdmin)
# Register your models here.
admin.site.register(UserInfo)
admin.site.register(Resume)
# Register your models here.


from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

# User = get_user_model()


# class MyUserAdmin(UserAdmin):
#     list_display = ('username', 'is_active')
#     # 新增用户需要填写的字段
#     add_fieldsets = (
#         (None, {
#             'classes': ('wide',),
#             'fields': ('username', 'password1', 'password2', 'is_active', 'is_staff'),
#         }),
#     )


# admin.site.register(UserInfo, UserAdmin)
