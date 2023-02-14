import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models


def custom_path(instance, filename):
    ext = filename.split('.')[-1]
    filename = '{}.{}'.format(uuid.uuid4().hex[:10], ext)
    return filename


class UserInfo(AbstractUser):
    #  个人信息
    nickname = models.CharField(max_length=50, default='', verbose_name='中文名', blank=True)
    sex = models.CharField(
        choices=(('M', '男',), ('F', '女'),),
        verbose_name='性别', default='M', max_length=256)

    # 企业信息
    company = models.CharField(max_length=50, default='', verbose_name='公司名称', blank=True, null=True)
    city = models.CharField(max_length=50, default='', verbose_name='所在城市', blank=True, null=True)

    # 通用信息
    phone = models.IntegerField(unique=True, verbose_name='电话', null=True, blank=True)
    image = models.ImageField(upload_to="user_img/%Y/%m", default="default.jpg", verbose_name="用户头像")
    photo = models.ImageField(blank=True, upload_to=custom_path, verbose_name='照片', null=True)
    contact = models.CharField(max_length=50, default='', verbose_name='联系方式', blank=True)

    user_type = models.CharField(
        choices=(('Candidate', '求职者'), ('Employer', '企业'), ('Manager', '管理员'),),
        max_length=50, default='Candidate',
        verbose_name='用户类型',

    )

    def get_sex(self):
        return self.get_sex_display()

    class Meta:
        ordering = ['id']


class Resume(models.Model):
    username = models.ForeignKey(UserInfo, on_delete=models.CASCADE, related_name='学生姓名', blank=True, null=True)
    university = models.CharField(blank=True, max_length=200, verbose_name='在读院校')
    education = models.CharField(max_length=250, blank=False, verbose_name='学历')
    education_major = models.CharField(max_length=250, blank=False, verbose_name='专业')
    current_location = models.CharField(max_length=250, blank=True, verbose_name='现居住地')
    image = models.ImageField(upload_to='user_img/%Y/%m/%d', blank=True, verbose_name='图片')
    detail = models.TextField(verbose_name='工作经历/能力简述', blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['username']


class Job(models.Model):
    employer = models.ForeignKey(UserInfo, on_delete=models.CASCADE, related_name='企业名称', blank=True, null=True)
    title = models.CharField(max_length=250, blank=True, verbose_name='招聘标题')
    content = models.CharField(max_length=250, blank=True, verbose_name='工作内容')
    salary = models.CharField(max_length=250, blank=True, verbose_name='薪资')
    requirement = models.CharField(max_length=250, blank=True, verbose_name='岗位要求')
    status = models.CharField(
        choices=(('Pass', '通过'), ('Auditing', '审核中'), ('Failed', '未通过')),
        max_length=50, default='Auditing',
        verbose_name='审核状态',

    )

    class Meta:
        ordering = ['salary']


# 武汉盛青靖达信息咨询有限公司  公司性质  公司规模 公司地址 企业邮箱 公司官网 招聘职位 关键字 职位描述 工作内容 岗位要求

# 投递记录
class Contact(models.Model):
    user_from_resume = models.ForeignKey('Resume', related_name='投递简历', on_delete=models.CASCADE)
    user_to_job = models.ForeignKey('Job', related_name='投递职位', on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return f'{self.created}:{self.user_from_resume.education_major}投递给了{self.user_to_job.title}'

    class Meta:
        ordering = ['created']
        # 联合唯一
        # constraints = [
        #     models.UniqueConstraint(fields=['user_from_resume', 'user_to_job'], name='unique_attention_contact')]


# 公告栏
class Notice(models.Model):
    user = models.ForeignKey('UserInfo', related_name='发布人', on_delete=models.CASCADE)
    title = models.CharField(max_length=100, blank=True, null=True, verbose_name='标题')
    content = models.CharField(max_length=250, blank=True, null=True, verbose_name='内容')
    created = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='发布时间')

    class Meta:
        ordering = ['created']


class Messages(models.Model):
    user_form = models.ForeignKey("UserInfo", related_name='发送者', on_delete=models.CASCADE)
    user_to = models.ForeignKey("UserInfo", related_name='接收者', on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='首次对话时间')

    class Meta:
        ordering = ['created']
        # 联合唯一
        constraints = [models.UniqueConstraint(fields=['user_form', 'user_to'], name='unique_attention')]


class MessagesDetail(models.Model):
    messages = models.ForeignKey("Messages", related_name='消息对象表', on_delete=models.CASCADE)
    content = models.CharField(max_length=500, blank=True, null=True, verbose_name='内容')
    created = models.DateTimeField(auto_now_add=True, db_index=True, verbose_name='最新一条时间')
