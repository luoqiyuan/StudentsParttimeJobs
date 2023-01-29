from django.core.exceptions import PermissionDenied
from django.urls import reverse_lazy
from django.views.generic import DetailView, ListView, UpdateView

from accounts.forms import UpdateCandidateForm
from accounts.models import UserInfo, Resume, Job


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
