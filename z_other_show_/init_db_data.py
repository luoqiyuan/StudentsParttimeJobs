import os
import random

import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')
django.setup()
from accounts.models import UserInfo, Resume, Job
from faker import Factory, Faker

fake = Factory.create('zh_CN')

# ----------------------初始化数据以及部分测试----------------------------------



def init_candidate_data(amount=50):
    for i in range(amount):
        fk = Faker(locale="zh-CN")
        info = fk.simple_profile()
        phone = fk.phone_number()
        contact = fk.address()
        name = fk.name()
        education_major = fk.job()
        university = fk.city() + '大学'
        education = random.choice(['大专', '本科', '硕士', '博士'])
        # education_major = fk.
        detail = fk.profile(fields=None, sex=None)
        paragraphs = fk.paragraphs()
        new_user = UserInfo.objects.create_user(username=info['username'], password='123qwe', phone=phone,
                                                is_superuser=False, is_staff=False, nickname=name,
                                                user_type='Candidate',
                                                photo=f'{i}.jpg', contact=contact)
        new_resume = Resume.objects.create(username=new_user, university=university, education=education,
                                           education_major=education_major, detail=paragraphs,
                                           current_location=fk.city())
        print(new_user, new_resume)


def init_resume_data(amount=50):
    user_qs = UserInfo.objects.filter(id=2, user_type='Candidate').first()

    for i in range(0, amount):
        fk = Faker(locale="zh-CN")
        contact = fk.address()
        education_major = fk.job()

        university = fk.city() + '大学'
        education = random.choice(['大专', '本科', '硕士', '博士'])
        sex = random.choice(['F', 'M'])
        paragraphs = fk.paragraphs()
        print(sex, fk.name, university, education, education_major, contact)
        new_resume = Resume.objects.get_or_create(user=user_qs, university=university, education=education,

                                                  sex=sex, education_major=education_major, detail=paragraphs,
                                                  current_location=contact)

        print(new_resume)


def init_job_data(amount=30):
    user_qs = UserInfo.objects.filter(id=5, user_type='Employer').first()

    for i in range(0, amount):
        fk = Faker(locale="zh-CN")
        title = f'{i}: 招聘标题{i}'
        status = random.choice(['Auditing', 'Pass', 'Failed'])
        salary = random.choice([5000, 10000, 7000])
        requirement = fk.paragraphs()
        employer = user_qs
        new_resume = Job.objects.create(title=title, salary=salary, requirement=requirement, employer=employer,
                                        status=status)
        print(new_resume)


# def del_user():
#     u_qs = UserInfo.objects.filter(id=user_id).first()


if __name__ == '__main__':
    # init_candidate_data()
    # init_candidate_data(50)
    # init_resume_data(50)
    init_job_data()
    # t1()
