from django.contrib.auth import logout, authenticate, login
from django.shortcuts import render, redirect
from django.urls import reverse

from accounts import models
from accounts.forms import LoginForm, UserRegistrationForm, ChangePasswordForm
from accounts.models import UserInfo, Notice


def index(request):
    if request.method == 'GET':
        qs1 = models.Job.objects.filter(status='Pass').order_by('-id')[:3]
        qs2 = models.Job.objects.filter(status='Pass').order_by('-id')[3:6]
        qs2_imgs = []
        for qs in qs2:
            qs2_imgs.append(UserInfo.objects.get(id=qs.employer_id).image)

        notice_rqs = Notice.objects.all().order_by('-id')[:4]

        return render(request, 'accounts/index.html', {'list1': qs1, 'list2': qs2, 'notice_list': notice_rqs})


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


# 根据用户分发不同的页面
def info_index(request, pk):
    user_type = UserInfo.objects.filter(id=pk).first().user_type

    if user_type == 'Candidate':

        return redirect(reverse("accounts:candidate", args=[request.user.id]))

    elif user_type == 'Employer':
        return redirect(reverse("accounts:employer", args=[request.user.id]))
    elif user_type == 'Manager':
        return redirect(reverse("accounts:manager_job_list"))
