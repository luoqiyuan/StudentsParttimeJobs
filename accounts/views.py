from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.urls import reverse_lazy
from django.views.generic import DeleteView
from django.views.generic import DeleteView

from accounts.models import UserInfo, Resume, Contact, Messages, MessagesDetail, Job


# 投递简历----START---------------------------------------

def resume_send(request):
    if request.method == "POST":
        resume_id = request.POST.get('resume_id')
        job_id = request.POST.get('job_id')

        result = Contact.objects.get_or_create(user_from_resume_id=resume_id, user_to_job_id=job_id)
        print(resume_id, job_id, result)
        if result is None:
            message = '投递失败!'

        if result[1]:
            message = '投递成功!'

        else:
            message = '该简历已经投递过了哦!'
        return render(request, 'accounts/resume_done.html', locals())


def send_list(request):
    user = UserInfo.objects.filter(id=request.user.id).first()
    resume = Resume.objects.filter(username_id=request.user.id).first().id
    if request.method == 'GET':

        object_list_qs = Contact.objects.filter(user_from_resume_id=resume).all().order_by('-created')
        # for object in object_list_qs:
        #     print(object)
        return render(request, 'accounts/list/send_list.html', locals())

    else:
        return HttpResponse('异常')


def receive_list(request):
    user = UserInfo.objects.filter(id=request.user.id).first()
    jobs_qs = Job.objects.filter(employer_id=user.id).all()
    object_list_qs = Contact.objects.filter(user_to_job__employer_id=user).all()
    # resumes = Resume.objects.filter()
    print(object_list_qs.values())
    #
    # for job in jobs_qs:
    #     resume = Contact.objects.filter(user_to_job=job).all()
    #     if resume:
    #         print(type(resume))

    # print(jobs_qs)
    # if request.method == 'GET':
    #
    #     object_list_qs = Contact.objects.filter(user_from_resume_id=resume).all().order_by('-created')
    #     # for object in object_list_qs:
    #     #     print(object)
    return render(request, 'accounts/list/receive_list.html', locals())
    #


class DeleteSendView(DeleteView):
    model = Contact
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:send_list')


# 私信视图-START------------------------------------------------------------
#  这里出现过问题 没有正确的和用户进行会话
def message_detail(request, id):
    user_form = UserInfo.objects.filter(id=request.user.id).first()
    user_to = UserInfo.objects.filter(id=id).first()

    message_qs = Messages.objects.filter(Q(user_form=user_form) & Q(user_to=user_to)).first()
    messages_id = message_qs.id

    # message_qs = Messages.objects.update_or_create(user_form=user_form, user_to=user_to)
    # if message_qs[1]:
    #     messages_id = message_qs[0].id
    # else:
    #
    #     messages_id = Messages.objects.filter(user_to=id).first().id

    def get_detail(user_id, user2_id):

        user = UserInfo.objects.get(id=user_id)
        user2 = UserInfo.objects.get(id=user2_id)

        # 这个是备用 如果双方对话没有创建则创建一个 刷新后可以获取
        # m1 = Messages.objects.get_or_create(user_form=user, user_to=user2)
        # m2 = Messages.objects.get_or_create(user_form=user2, user_to=user)

        # 一个完整的对话分为 a->b 和 b->a 两个messages对象
        user_qs = Messages.objects.filter(user_form_id=user, user_to_id=user2).first()
        user_to_qs = Messages.objects.filter(user_form_id=user2, user_to_id=user).first()

        # 获取双方对话
        user_detail = MessagesDetail.objects.filter(messages_id=user_qs.id).all()
        user_to_detail = MessagesDetail.objects.filter(messages_id=user_to_qs.id).all()

        # 合并对话按照时间排序
        messages_all_qs = user_to_detail.union(user_detail).order_by('created')

        # 筛选字段并转为lists
        messages_list = list(messages_all_qs.values('messages_id', 'content', 'created'))

        # 根据信息ID与方向匹配 新建方向字段 写入字典内用于模版判断方向
        for i in messages_list:

            if i['messages_id'] == user_qs.id:
                i.update({'forward': True})
            else:
                i.update({'forward': False})

        return messages_list

    # 实例化
    object_list = get_detail(user_form.id, user_to.id)

    if request.method == 'POST':

        MessagesDetail.objects.create(messages_id=messages_id, content=request.POST.get('message'))

        return render(request, 'accounts/detail/message_detail.html', locals())

    else:

        return render(request, 'accounts/detail/message_detail.html', locals())


def message_list(request):
    user = UserInfo.objects.filter(id=request.user.id).first()
    print(user, type(user))
    if request.method == 'GET':

        object_list = Messages.objects.filter(user_form=user).all().order_by('-created')

        return render(request, 'accounts/list/message_list.html', locals())

    else:
        return HttpResponse('异常')


def add_message(request, id):
    if request.method == 'GET':
        user_form = UserInfo.objects.get(id=request.user.id)
        user_to = UserInfo.objects.get(id=id)
        m1 = Messages.objects.get_or_create(user_form=user_form, user_to=user_to)

        m2 = Messages.objects.get_or_create(user_form=user_to, user_to=user_form)
        print(m1, m2)
        return redirect(reverse('accounts:message_list'))

# def add_message_detail(request,messages_id):
#     if request.method == 'POST':
#
#         MessagesDetail.objects.create(messages_id=messages_id, content=request.POST.get('message'))
#
#         return redirect(reverse('accounts:message_detail' messages_id))
