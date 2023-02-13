from django.urls import reverse_lazy
from django.views.generic import DeleteView

from accounts.models import UserInfo, Resume, Job, Contact, Notice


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


class DeleteNoticeView(DeleteView):
    model = Notice
    template_name = 'accounts/delete/delete.html'

    success_url = reverse_lazy('accounts:index')