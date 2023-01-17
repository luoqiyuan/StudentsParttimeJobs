#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import random

import django

from accounts.models import UserInfo, Resume

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')

django.setup()

from faker import Factory, Faker

fake = Factory.create('zh_CN')


# 'company'" '盟新信息有限公司',
def init_candidate_data(amount=50):
    for i in range(amount):
        fk = Faker(locale="zh-CN")
        info = fk.simple_profile()
        phone = fk.phone_number()
        contact = fk.address()
        education_major = fk.job()
        university = fk.city() + '大学'
        education = random.choice(['大专', '本科', '硕士', '博士'])
        # education_major = fk.
        detail = fk.profile(fields=None, sex=None)
        paragraphs = fk.paragraphs()
        new_user = UserInfo.objects.create_user(username=info['username'], password='123qwe', phone=phone,
                                                is_superuser=False, is_staff=False,
                                                user_type='Candidate',
                                                photo=f'{i}.jpg', contact=contact)
        new_resume = Resume.objects.create(username=new_user, university=university, education=education,
                                           education_major=education_major, detail=paragraphs)
        print(new_user, new_resume)


if __name__ == '__main__':
    init_candidate_data()
