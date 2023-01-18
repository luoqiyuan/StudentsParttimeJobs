from django.contrib.auth import logout, authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from django.views.generic import DetailView, ListView

from accounts.forms import LoginForm, UserRegistrationForm
from accounts.models import UserInfo, Resume


# Create your views here.
def user_logout(request):
    logout(request)
    return redirect("/login/")


def user_login(request):
    # if request.user.is_authenticated:
    #     return redirect(reverse("accounts:book_list"))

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
                        return HttpResponse('企业登录成功')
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


class CandidateDetail(DetailView):
    model = UserInfo
    template_name = "accounts/candidate/information.html"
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
    paginate_by = 5  # 每页记录个数
    context_object_name = 'resume_list'
    ordering = ("uid",)  # 排序字段列表
    def get_queryset(self):
        user_id = self.request.user.id
        print(user_id, 'd2')
        u_qs = UserInfo.objects.filter(id=user_id).first()
        print(u_qs)
        r_qs = Resume.objects.filter(user_id=u_qs).all()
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


# def resume_list(request):
#     return render(request, 'accounts/candidate/resume_list.html')
#
#
# def resume_detail(request):
#     return render(request, 'accounts/candidate/resume_detail.html')
