from django.contrib.auth import logout, authenticate, login
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView
from django.views.generic import DetailView, ListView, UpdateView

from accounts.forms import LoginForm, UserRegistrationForm, ChangePasswordForm, UpdateEmployer, \
    UploadImageForm, CreateResumeForm
from accounts.forms import UpdateCandidateForm
from accounts.models import UserInfo, Resume, Job, Contact


# import view_class.user_views
# import view_class.user_views

# Create your view_class here.
class Index(ListView):
    model = Resume

    template_name = "accounts/index.html"

    slug_field = 'id'
    slug_url_kwarg = 'id'

    def get_queryset(self):
        # user_id = self.request.user.id

        # u_qs = UserInfo.objects.filter(id=user_id).first()

        r_qs = Resume.objects.all()[:3]

        # return r_qs
        print(r_qs)
        return r_qs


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


# def candidate(request):
#     user_detail = {}
#
#     return render(request, 'accounts/candidate/information.html')

# class ResetPasswordView(PasswordResetView):
#     """重置密码视图"""
#     template_name = 'accounts/reset_password.html'
#     form_class = ChangePasswordForm
#     success_url = reverse_lazy("accounts:login")
# 重置密码
def change_password(request):
    if request.method == "GET":  # 此部分是当每次点击侧边导航栏的“修改密码”选项时，显示该界面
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


#
# class Index(ListView):
#     model = Resume
#
#     template_name = "accounts/index.html"
#
#     slug_field = 'id'
#     slug_url_kwarg = 'id'
#
#     def get_queryset(self):
#         # user_id = self.request.user.id
#
#         # u_qs = UserInfo.objects.filter(id=user_id).first()
#
#         r_qs = Resume.objects.all()[:3]
#
#         # return r_qs
#         print(r_qs)
#         return r_qs
#
#     def get_context_data(self, **kwargs):
#         # 公告栏额外信息
#         # context['info'] = UserProfile.objects.get(username=username)....
#
#         return super(Index, self).get_context_data(**kwargs)


class UpdateCandidateView(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    form_class = UpdateCandidateForm

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super(UpdateCandidateView, self).get_object(*args, **kwargs)
        print(obj, type(obj))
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
        qs = UserInfo.objects.filter(id=request.user.id).first()
        form = UploadImageForm(data=request.POST, files=request.FILES, instance=request.user)
        if form.is_valid():
            print(form.cleaned_data)
            form.save()
            return JsonResponse({"status": "success"})
        else:
            return JsonResponse({"status": "fail"})

    # qs = UserInfo.objects.filter(id=pk).first()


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
    template_name = 'accounts/candidate/create_resume.html'
    success_url = reverse_lazy('accounts:resume_list')


class ResumeList(ListView):
    model = Resume
    template_name = "accounts/candidate/resume_list.html"
    paginate_by = 5

    def get_queryset(self):
        user_id = self.request.user.id

        u_qs = UserInfo.objects.filter(id=user_id).first()

        r_qs = Resume.objects.filter(username_id=u_qs).all()

        return r_qs

    def get_context_data(self, **kwargs):
        return super(ResumeList, self).get_context_data(**kwargs)


class JobList(ListView):
    model = Job
    template_name = "accounts/employer/job_list.html"
    paginate_by = 5

    def get_queryset(self):
        user_id = self.request.user.id

        r_qs = Job.objects.filter(employer_id=user_id).all()
        # r_qs = Job.objects.all()

        # return r_qs
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class ResumeDetail(DetailView):
    model = Resume
    template_name = "accounts/candidate/resume_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class JobDetail(DetailView):
    model = Job
    template_name = "accounts/employer/job_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['resume'] = Resume.objects.filter(username_id=self.request.user.id).first()
        print(context)
        return context


class CandidateDetail(DetailView):
    model = UserInfo
    template_name = "accounts/candidate/information.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class UpdateCandidate(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/candidate/../templates/accounts/update.html"
    form_class = UpdateCandidateForm

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super(UpdateCandidate, self).get_object(*args, **kwargs)
        print(obj, type(obj))
        if obj != self.request.user:
            raise PermissionDenied()  # or Http404
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:candidate', kwargs={'id': self.kwargs['id']})


class EmployerDetail(DetailView):
    model = UserInfo
    template_name = "accounts/employer/information.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


def resume_send(request, ):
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
    template_name = "accounts/manager/list/candidate_list.html"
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
    fields = '__all__'

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


class ManageEmployerList(ListView):
    model = UserInfo
    template_name = "accounts/employer/job_list.html"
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


class ManageResumeList(ResumeList):
    # model = Resume
    # template_name = "accounts/employer/job_list.html"
    # paginate_by = 5

    def get_queryset(self):
        r_qs = Resume.objects.all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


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


class ManageJobList(ListView):
    model = Job
    template_name = "accounts/employer/job_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = Job.objects.all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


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
    template_name = 'accounts/manager/detail/templates/accounts/manager/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteResumeView(DeleteView):
    model = Resume
    template_name = 'accounts/manager/detail/templates/accounts/manager/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteJobView(DeleteView):
    model = Job
    template_name = 'accounts/manager/detail/templates/accounts/manager/delete.html'

    success_url = reverse_lazy('accounts:index')


class DeleteContactView(DeleteView):
    model = Contact
    template_name = 'accounts/manager/detail/templates/accounts/manager/delete.html'

    success_url = reverse_lazy('accounts:index')
