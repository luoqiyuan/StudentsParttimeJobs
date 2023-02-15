from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import UpdateView

from accounts.forms import UpdateEmployerForm, \
    UploadImageForm, UpdateCandidateForm, UpdateResumeForm, UpdateJobForm, ManagerUpdateJobForm,ManagerUpdateResumeForm
from accounts.models import UserInfo, Resume, Job, Notice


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
        # return reverse_lazy('accounts:index')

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
            message = '更新成功'
        else:
            message = '更新失败'
        return render(request, 'accounts/update_done.html', locals())


class UpdateEmployerView(UpdateView):
    model = UserInfo
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    form_class = UpdateEmployerForm

    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        print(obj, type(obj))
        if obj != self.request.user:
            raise PermissionDenied()  # or Http404
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:update_employer', kwargs={'id': self.kwargs['id']})


class JobUpdateView(UpdateView):
    form_class = UpdateJobForm
    model = Job
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"

    # fields = [ 'title', 'content', 'salary', 'requirement']

    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


class ResumeUpdateView(UpdateView):
    model = Resume

    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    form_class = UpdateResumeForm

    # fields = '__all__'

    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:resume_list')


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


class ManageResumeUpdateView(UpdateView):
    model = Resume
    form_class = ManagerUpdateResumeForm
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"


    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


class ManageJobUpdateView(UpdateView):
    model = Job
    form_class = ManagerUpdateJobForm

    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"

    # fields = '__all__'

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:index')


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


class UpdateNotice(UpdateView):
    # form_class = UpdateCandidateForm
    model = Notice
    slug_field = 'id'  # 需要查询的字段
    slug_url_kwarg = 'id'  # 为url中具体的值，/post/a/b， 则b为slug
    template_name = "accounts/update.html"
    fields = ['title', 'content']

    # fields = '__all__'
    # 限制修改权限
    def get_object(self, *args, **kwargs):
        obj = super().get_object(*args, **kwargs)
        return obj

    def get_success_url(self):
        return reverse_lazy('accounts:manager_notice_list')
