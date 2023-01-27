from django.contrib.auth import logout, authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import DetailView, ListView

from accounts.forms import LoginForm, UserRegistrationForm
from accounts.models import UserInfo, Resume, Job
from .view_class import user_views
# import view_class.user_views

from .view_class.user_views import *
from .view_class.resume import *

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
