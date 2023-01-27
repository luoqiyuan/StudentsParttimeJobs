from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, UpdateView, DetailView, ListView

from accounts.forms import CreateResumeForm
from accounts.models import Resume, UserInfo, Job


class CreateResume(CreateView):
    form_class = CreateResumeForm
    model = Resume
    template_name = 'accounts/candidate/create_resume.html'
    success_url = reverse_lazy('accounts:resume_list')
