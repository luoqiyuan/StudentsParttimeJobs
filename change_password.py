import os

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')
# from django.contrib.auth.models import UserInfo
django.setup()
from accounts.models import UserInfo

username = 'a11115'
user = UserInfo.objects.filter(username=username).first()
print(user,type(user))

result = user.set_password('123')
# result.save()
print(result)
user.save()
