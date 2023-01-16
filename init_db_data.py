#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'StudentsParttimeJobs.settings')

import django

django.setup()

from accounts.models import UserInfo
from faker import Factory, Faker

fake = Factory.create('zh_CN')


def init_reader_data(amount=50):
    for i in range(amount):
        fk = Faker(locale="zh-CN")
        info = fk.simple_profile()
        phone = fk.phone_number()
        contact = fk.address()


        new = UserInfo.objects.create_user(username=info['username'], password='123qwe', phone=phone,
                                           is_superuser=False, is_staff=False,
                                           user_type='Candidate',
                                           photo=f'{i}.jpg', contact=contact)
        print(new)


# def init_book_data():
#     with codecs.open('books.json', 'r', 'utf-8') as f:
#         books = json.load(f)
#
#     for b in books:
#         if 'content_description' in b and b['content_description']:
#             print(b)
#             try:
#                 B = Book.objects.get_or_create(ISBN=b['ISBN'], title=b['name'], author=b['author'], press=b['press'])[0]
#                 B.description = b['content_description']
#                 B.price = b['price']
#                 B.cover = b['cover']
#                 B.quantity = random.randint(0, 7)
#                 B.save()
#             except KeyError:
#                 continue
#
#
# def init_borrowing_data(amount=50):
#     for i in range(amount):
#         reader = random.choice(UserInfo.objects.all())
#         isbn = random.choice(Book.objects.all())
#         issued = datetime.date.today() + datetime.timedelta(random.randint(1, 30))
#         due_to_returned = issued + datetime.timedelta(30)
#         date_returned = issued + datetime.timedelta(random.randint(1, 40))
#         returned_flag = True
#         print(reader, isbn, issued, date_returned, due_to_returned)
#         if random.randint(1, 100) % 2 == 0:
#             returned_flag = False
#
#         if returned_flag:
#             if (date_returned - issued).days > 30:
#                 fine = ((date_returned - issued).days - 30) * 0.1
#             else:
#                 fine = 0
#
#             b = Borrowing.objects.create(
#                 reader=reader,
#                 ISBN=isbn,
#                 date_issued=issued,
#                 date_due_to_returned=due_to_returned,
#                 date_returned=date_returned,
#                 amount_of_fine=fine,
#             )
#             b.save()
#         else:
#
#             if reader.max_borrowing > 0 and isbn.quantity > 0:
#                 b = Borrowing.objects.create(
#                     reader=reader,
#                     ISBN=isbn,
#                     date_issued=issued,
#                     date_due_to_returned=due_to_returned
#                 )
#
#                 reader.max_borrowing -= 1
#                 isbn.quantity -= 1
#                 reader.save()
#                 isbn.save()
#                 b.save()
#
#
# def init_rbac():
#     perm_groups = {'user_group': '用户组', "manage_group": '管理组'}
#     permissions = {'add': '增', 'del': '删', 'update': '改', 'view': '查'}
#     roles = {'reader': '读者', 'manage': '管理员', 'superuser': '超级管理员'}
#     menu = ['用户菜单', '管理员菜单', '超管菜单']
#     for item in roles:
#         print(item, roles[item])
#         new = Role.objects.create(title=item)
#     for item in permissions:
#         print(item, permissions[item])
#         new = Permission.objects.create(title=permissions[item], url=item)
#     for item in perm_groups:
#         PermGroup.objects.create(title=item)
#     for item in menu:
#         Menu.objects.create(title=item)


if __name__ == '__main__':
    init_reader_data()
    # init_rbac()
    # init_book_data()
    # init_borrowing_data()
    # parser = argparse.ArgumentParser()
    # parser.add_argument("data", help=u"你要生成的数据")
    # args = parser.parse_args()
    #
    # if args.data == 'all':
    #     init_reader_data()
    #     init_book_data()
    #     init_borrowing_data()
    # elif args.data == 'book':
    #     init_book_data()
    # elif args.data == 'reader':
    #     init_reader_data()
    # elif args.data == 'borrowing':
    #     init_borrowing_data()
    # init_reader_data()
