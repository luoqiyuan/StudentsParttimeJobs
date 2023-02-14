from django.urls import reverse_lazy
from django.views.generic import CreateView

from accounts.forms import CreateResumeForm, CreateJobForm
from accounts.models import Resume, Job, Notice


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


class CreateNotice(CreateView):
    model = Notice
    fields = ['title', 'content']
    template_name = 'accounts/create/create_notice.html'
    success_url = reverse_lazy('accounts:manager_notice_list')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def form_invalid(self, form):  # 定义表对象没有添加失败后跳转到的页面。
        return HttpResponse("form is invalid.. this is just an HttpResponse object")
