from django.contrib.auth import logout, authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse

from accounts.forms import LoginForm, UserRegistrationForm, UpdateCandidateForm, ChangePasswordForm
from .view_class.resume import *


# import view_class.user_views
# import view_class.user_views

# Create your view_class here.

def user_logout(request):
    logout(request)
    return redirect("/login/")


def user_login(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request,
                                username=cd['username'],
                                password=cd['password'])
            print(user, cd)
            if user is None:

                return render(request, 'accounts/login.html', {'form': form, 'message': '用户或密码不正确'})
            else:

                login(request, user)

                print(request.user)
                if request.user.is_authenticated:
                    user_type = UserInfo.objects.filter(username=cd['username']).first().user_type
                    if user_type == 'Candidate':

                        return redirect(reverse("accounts:candidate", args=[request.user.id]))
                        # return HttpResponse('普通登录成功')

                    elif user_type == 'Employer':
                        return redirect(reverse("accounts:employer", args=[request.user.id]))
                    elif user_type == 'Manager':
                        return HttpResponse('管理员登录成功')

                # return render(request, 'accounts/login.html', {'form': form})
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
        return HttpResponse('管理员登录成功')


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

def change_password(request):  # 修改密码

    if request.method == "GET":  # 此部分是当每次点击侧边导航栏的“修改密码”选项时，显示该界面
        password_form = ChangePasswordForm()
        return render(request, 'accounts/reset_password.html', {'password_form': password_form})

    else:  # 此部分是在change_password.html页面中点击保存按钮时完成修改密码的操作
        result = UserInfo.objects.filter(id=request.user.id).first()
        password_form = ChangePasswordForm(request.POST)
        if password_form.is_valid():
            username = request.POST.get("username")
            newPassword = request.POST.get("new_password")
            reNewPassword = request.POST.get("password2")  # 以下是先判断输入的旧密码是否正确，并且两次输入的密码是否一致且都不为空
            if newPassword == reNewPassword:
                # UserInfo.objects.filter(id=result.id).update(password=newPassword)  # 更新该用户的密码
                print(password_form.cleaned_data['new_password'], result)
                result.set_password(request, password_form['new_password'])
            return redirect(reverse("accounts:index"))


#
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

    def get_context_data(self, **kwargs):
        # 公告栏额外信息
        # context['info'] = UserProfile.objects.get(username=username)....

        return super(Index, self).get_context_data(**kwargs)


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
    template_name = "accounts/candidate/update.html"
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


class ResumeList(ListView):
    model = Resume
    template_name = "accounts/candidate/resume_list.html"

    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_queryset(self):
        user_id = self.request.user.id
        print(user_id, 'd2')
        u_qs = UserInfo.objects.filter(id=user_id).first()
        print(u_qs)
        r_qs = Resume.objects.filter(username_id=u_qs).all()
        print(r_qs)
        # return r_qs
        return r_qs

    def get_context_data(self, **kwargs):
        return super(ResumeList, self).get_context_data(**kwargs)


class ResumeDetail(DetailView):
    model = Resume
    template_name = "accounts/candidate/resume_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class JobList(ListView):
    model = Job
    template_name = "accounts/employer/job_list.html"

    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_queryset(self):
        user_id = self.request.user.id

        u_qs = UserInfo.objects.filter(id=user_id).first()

        r_qs = Resume.objects.filter(username_id=u_qs).all()

        # return r_qs
        return r_qs

    def get_context_data(self, **kwargs):
        return super(JobList, self).get_context_data(**kwargs)


class JobDetail(DetailView):
    model = Job
    template_name = "accounts/employer/job_detail.html"
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context
