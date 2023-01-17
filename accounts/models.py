import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


def custom_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = '{}.{}'.format(uuid.uuid4().hex[:10], ext)
    return filename


class UserInfo(AbstractUser):
    phone = models.IntegerField(unique=True, verbose_name='电话', null=True, blank=True)
    photo = models.ImageField(blank=True, upload_to=custom_path, verbose_name='照片', null=True)
    contact = models.CharField(max_length=50, default='', verbose_name='联系方式', blank=True)

    user_type = models.CharField(
        choices=(('Candidate', '求职者'), ('Employer', '企业'), ('Manager', '管理员'),),
        max_length=50, default='Candidate',
        verbose_name='用户类型',

    )

    class Meta:
        ordering = ['id']


class Resume(models.Model):
    username = models.ForeignKey(UserInfo, on_delete=models.CASCADE, related_name='学生姓名')
    university = models.CharField(blank=True, max_length=200, verbose_name='在读院校')
    education = models.CharField(max_length=250, blank=False, verbose_name='学历')
    education_major = models.CharField(max_length=250, blank=False, verbose_name='专业')
    current_location = models.CharField(max_length=250, blank=True, verbose_name='现居住地')
    image = models.ImageField(upload_to='candidate/%Y/%m/%d', blank=True, verbose_name='图片')
    detail = models.TextField(verbose_name='工作经历/能力简述', blank=True)
    is_active = models.BooleanField(default=True)

# class
