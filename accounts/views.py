from django.contrib.auth import logout, authenticate, login
from django.core.exceptions import PermissionDenied
from django.db.models import Q
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView
from django.views.generic import DetailView, ListView, UpdateView

from accounts import models
from accounts.forms import LoginForm, UserRegistrationForm, ChangePasswordForm, UpdateEmployer, \
    UploadImageForm, CreateResumeForm, UpdateCandidateForm, CreateJobForm, AddMessage
from accounts.models import UserInfo, Resume, Job, Contact, Notice, Messages, MessagesDetail


class Index(ListView):
    model = Resume

    template_name = "accounts/index.html"

    slug_field = 'id'
    slug_url_kwarg = 'id'

    def get_queryset(self):
        r_qs = Job.objects.all()[:3]

        print(r_qs)
        return r_qs


def index(request):
    if request.method == 'GET':
        qs1 = models.Job.objects.all()[:3]
        qs2 = models.Job.objects.all()[3:6]
        return render(request, 'accounts/index.html', {'list1': qs1, 'list2': qs2})


def user_logout(request):
    logout(request)
    return redirect("/login/")


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data

            print(cd)
            user = authenticate(request,
                                username=cd['username'],
                                password=cd['password'])

            if user is None:
                print(user)
                return render(request, 'accounts/login.html', {'form': form, 'message': '用户或密码不正确'})
            else:

                login(request, user)

                if request.user.is_authenticated:
                    return redirect(reverse('accounts:info_index', args=[request.user.id]))
    else:
        form = LoginForm()
        return render(request, 'accounts/login.html', {'form': form})


# 根据用户分发不同的页面
def info_index(request, pk):
    user_type = UserInfo.objects.filter(id=pk).first().user_type
    print('123')
    if user_type == 'Candidate':

        return redirect(reverse("accounts:candidate", args=[request.user.id]))

    elif user_type == 'Employer':
        return redirect(reverse("accounts:employer", args=[request.user.id]))
    elif user_type == 'Manager':
        return redirect(reverse("accounts:manager_job_list"))


def register(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)

        if user_form.is_valid():
            new_user = user_form.save(commit=False)

            new_user.set_password(
                user_form.cleaned_data['password'])

            new_user.save()

            return render(request, 'accounts/register_done.html', {'new_user': new_user})
    else:
        user_form = UserRegistrationForm()

    return render(request, 'accounts/register.html', {'user_form': user_form})


def change_password(request):
    # 此部分是当每次点击侧边导航栏的“修改密码”选项时，显示该界面

    if request.method == "GET":
        password_form = ChangePasswordForm()
        return render(request, 'accounts/reset_password.html', {'password_form': password_form})

    else:  # 此部分是在change_password.html页面中点击保存按钮时完成修改密码的操作
        qs = UserInfo.objects.filter(id=request.user.id).first()
        password_form = ChangePasswordForm(request.POST)
        if password_form.is_valid():

            new_password = password_form.cleaned_data['new_password']
            password2 = password_form.cleaned_data['password2']
            if new_password == password2:
                qs.set_password(new_password)
                qs.save()

            return redirect(reverse("accounts:login"))


class UpdateCandidateView(UpdateView):
    form_class = UpdateCandidateForm
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"

    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super(UpdateCandidateView, self).get_object(*args, **kwargs)

        if obj != self.request.user:
            raise PermissionDenied()  # or Http404
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:candidate', kwargs={'id': self.kwargs['id']})


class UploadImageView(View):
    def get(self, request):
        form = UploadImageView()
        return render(request, 'accounts/update_img.html', {'form': form})

    def post(self, request):

        form = UploadImageForm(data=request.POST, files=request.FILES, instance=request.user)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
            return JsonResponse({"status": "success"})
        else:
            return JsonResponse({"status": "fail"})


class UpdateEmployerView(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    form_class = UpdateEmployer

    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        print(obj, type(obj))
        if obj != self.request.user:
            raise PermissionDenied()  # or Http404
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:update_employer', kwargs={'id': self.kwargs['id']})


class CreateResume(CreateView):
    form_class = CreateResumeForm
    model = Resume
    template_name = 'accounts/create/create_resume.html'
    success_url = reverse_lazy('accounts:resume_list')

    def form_valid(self, form):
        form.instance.username = self.request.user
        return super().form_valid(form)


class CreateJob(CreateView):
    form_class = CreateJobForm
    model = Job
    template_name = 'accounts/create/create_job.html'
    success_url = reverse_lazy('accounts:job_list')

    def form_valid(self, form):
        form.instance.employer = self.request.user
        return super().form_valid(form)


class ResumeList(ListView):
    model = Resume
    template_name = "accounts/list/resume_list.html"
    paginate_by = 3

    def get_queryset(self):
        user_id = self.request.user.id
        user_type = UserInfo.objects.filter(id=user_id).first().user_type
        wd = self.request.GET.dict().get('wd')
        if wd:

            if user_type != 'Manager':

                # 多字段查询
                r_qs = Resume.objects.filter(
                    Q(education_major__icontains=wd) | Q(detail__icontains=wd), username_id=user_id).all()
                return r_qs
            elif user_type == 'Manager':

                wd = self.request.GET.dict().get('wd')
                # 多字段查询
                r_qs = Resume.objects.filter(
                    Q(education_major__icontains=wd) | Q(detail__icontains=wd)).all()
                return r_qs
        else:
            if user_type != 'Manager':
                r_qs = Resume.objects.filter(username_id=user_id).all()
            else:
                r_qs = Resume.objects.all()
            return r_qs

    def get_context_data(self, **kwargs):
        return super(ResumeList, self).get_context_data(**kwargs)


class JobList(ListView):
    model = Job
    template_name = "accounts/list/job_list.html"
    paginate_by = 5

    # wd 为搜索关键字 word
    def get_queryset(self):
        user_id = self.request.user.id
        user_type = UserInfo.objects.filter(id=user_id).first().user_type
        wd = self.request.GET.dict().get('wd')

        if wd:
            r_qs = None
            if user_type != 'Manager':

                # 多字段查询
                r_qs = Job.objects.filter(
                    Q(title__icontains=wd) | Q(content__icontains=wd) | Q(requirement__icontains=wd)
                    | Q(employer_id=user_id)).all()
                # return r_qs
            elif user_type == 'Manager':

                wd = self.request.GET.dict().get('wd')
                # 多字段查询
                r_qs = Job.objects.filter(
                    Q(title__icontains=wd) | Q(content__icontains=wd) | Q(requirement__icontains=wd)).all()

            return r_qs
        else:
            if user_type != 'Manager':
                r_qs = Job.objects.all()
                # r_qs = Job.objects.filter(employer_id=user_id).all()
            else:
                r_qs = Job.objects.all()
            return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class ResumeDetail(DetailView):
    model = Resume
    template_name = "accounts/detail/resume_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class JobDetail(DetailView):
    model = Job
    template_name = "accounts/detail/job_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['resume'] = Resume.objects.filter(username_id=self.request.user.id).first()

        return context


class CandidateDetail(DetailView):
    model = UserInfo
    template_name = "accounts/detail/candidate_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class EmployerDetail(DetailView):
    model = UserInfo
    template_name = "accounts/detail/employer_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


def resume_send(request):
    resume = Resume.objects.filter(username_id=request.user.id).first().id
    print(resume)
    job = request.POST.get('job')
    if resume and job:
        try:
            Contact.objects.get_or_create(user_from_resume_id=resume, user_to_job_id=job)
            return JsonResponse({'status': 'ok'})
        except Contact.DoesNotExist:
            return JsonResponse({'status': 'ko'})
    return JsonResponse({'status': 'ko'})


# 通用删除视图


# 分割线 ------------------------------
# manager
class ManageCandidateList(ListView):
    model = UserInfo
    template_name = "accounts/list/candidate_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = UserInfo.objects.filter(user_type='Candidate').all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class ManageCandidateUpdateView(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    fields = ['username']

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


class ManageEmployerList(ListView):
    model = UserInfo
    template_name = "accounts/list/employer_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = UserInfo.objects.filter(user_type='Employer').all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class ManageEmployerUpdateView(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    fields = '__all__'

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


# class ManageResumeList(ResumeList):
#     model = Resume
#     template_name = "accounts/list/resume_list.html"
#     paginate_by = 5
#
#     def get_queryset(self):
#         r_qs = Resume.objects.all()
#         return r_qs
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         return context


class ManageResumeUpdateView(UpdateView):
    model = Resume
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    fields = '__all__'

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


# class ManageJobList(ListView):
#     model = Job
#     template_name = "accounts/list/job_list.html"
#     paginate_by = 5
#
#     def get_queryset(self):
#         r_qs = Job.objects.all()
#         return r_qs
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         return context

class CreateNotice(CreateView):
    models = Notice


class ManageJobUpdateView(UpdateView):
    model = Job
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    fields = '__all__'

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


class DeleteUserView(DeleteView):
    model = UserInfo
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteResumeView(DeleteView):
    model = Resume
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteJobView(DeleteView):
    model = Job
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteContactView(DeleteView):
    model = Contact
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:index')


# 测试
# def index(request):
#     if request.method == 'GET':
#         qs1 = models.Job.objects.all()[:3]
#         qs2 = models.Job.objects.all()[3:6]
#         return render(request, 'accounts/index.html', {'list1': qs1, 'list2': qs2})

# 给我一个ID 还你一个聊天记录
def message_detail(request, id):
    user_form = UserInfo.objects.filter(id=request.user.id).first()
    user_to = UserInfo.objects.filter(id=id).first()

    message_qs = Messages.objects.update_or_create(user_form=user_form, user_to=user_to)
    if message_qs[1]:
        messages_id = message_qs[0].id
    else:

        messages_id = Messages.objects.filter(user_to=id).first().id

    def get_detail(user_id, user2_id):

        user = UserInfo.objects.get(id=user_id)
        user2 = UserInfo.objects.get(id=user2_id)

        # 双方对话分为 a->b 和 b->a
        user_qs = Messages.objects.filter(user_form_id=user, user_to_id=user2).first()
        user_to_qs = Messages.objects.filter(user_form_id=user2, user_to_id=user).first()

        # 这个是备用 如果双方对话没有创建则创建一个 刷新后可以获取
        # m1 = Messages.objects.get_or_create(user_form=user, user_to=user2)
        # m2 = Messages.objects.get_or_create(user_form=user2, user_to=user)
        # 获取双方对话
        user_detail = MessagesDetail.objects.filter(messages_id=user_qs.id).all()
        user_to_detail = MessagesDetail.objects.filter(messages_id=user_to_qs.id).all()
        # 合并对话按照时间排序 筛选字段并转为lists
        messages_all_qs = user_to_detail.union(user_detail).order_by('created')
        messages_list = list(messages_all_qs.values('messages_id', 'content', 'created'))
        # 根据信息ID与方向匹配 新建方向字段 写入字典内用于模版判断方向

        for i in messages_list:

            if i['messages_id'] == user_qs.id:
                i.update({'forward': True})
            else:
                i.update({'forward': False})

        return messages_list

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
