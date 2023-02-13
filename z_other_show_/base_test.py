# 测试用法 没有实际作用

import os

import random

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')

django.setup()
from accounts.models import UserInfo, Resume, Job, Messages, MessagesDetail
from faker import Factory, Faker

fake = Factory.create('zh_CN')


def t1():
    user_id = 5
    u_qs = UserInfo.objects.filter(id=user_id).first()

    r_qs = Job.objects.filter(employer_id=u_qs).all()
    print(r_qs)


def get_detail(user_id, user2_id):
    user = UserInfo.objects.get(id=user_id)
    user2 = UserInfo.objects.get(id=user2_id)

    m1_qs = Messages.objects.filter(user_form_id=user, user_to_id=user2).first()
    m2_qs = Messages.objects.filter(user_form_id=user2, user_to_id=user).first()

    m1_detail = MessagesDetail.objects.filter(messages_id=m1_qs.id).all()
    m2_detail = MessagesDetail.objects.filter(messages_id=m2_qs.id).all()

    m3 = m2_detail.union(m1_detail).order_by('created')
    m3_v = m3.values('messages_id', 'content', 'created')
    lists = list(m3_v)

    for i in lists:
        print(i)


if __name__ == '__main__':
    get_detail(2, 5)
