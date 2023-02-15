import django
import os
import random

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')
django.setup()
from accounts.models import UserInfo, Resume, Job
from faker import Factory, Faker

fake = Factory.create('zh_CN')


def rest_img(amount):
    # user = UserInfo.objects.get(id=user_id)
    # user2 = UserInfo.objects.get(id=user2_id)
    #
    # m1_qs = Messages.objects.filter(user_form_id=user, user_to_id=user2).first()
    # m2_qs = Messages.objects.filter(user_form_id=user2, user_to_id=user).first()
    #
    # m1_detail = MessagesDetail.objects.filter(messages_id=m1_qs.id).all()
    # m2_detail = MessagesDetail.objects.filter(messages_id=m2_qs.id).all()
    #
    # m3 = m2_detail.union(m1_detail).order_by('created')
    # m3_v = m3.values('messages_id', 'content', 'created')
    # lists = list(m3_v)
    users_qs = UserInfo.objects.all()
    for user in users_qs:
        num = str(random.choice(range(0, 51)))
        image_ = f'user_img/{num}.jpg'
        id = user.id
        UserInfo.objects.filter(id=id).update(image=image_)

        # user_qs = UserInfo.objects.filter(id=user.id).first()
        # user.image=image
        # UserInfo.objects.update(id=user.id, image=image_)
        # print(user_qs.image)
        # print(type(user), user.__dict__)


rest_img(111)
