from django.db.models import Q
from django.views.generic import ListView

from accounts.models import UserInfo, Resume, Job, Notice


class JobList(ListView):
    model = Job
    template_name = "accounts/list/job_list.html"
    paginate_by = 5

    # wd 为搜索关键字 word
    def get_queryset(self):
        user_id = self.request.user.id
        user_type = UserInfo.objects.filter(id=user_id).first().user_type
        wd = self.request.GET.dict().get('wd')

        if wd:
            r_qs = None
            wd = self.request.GET.dict().get('wd')
            if user_type == 'Employer':

                # 多字段查询
                r_qs = Job.objects.filter(
                    Q(title__icontains=wd) | Q(content__icontains=wd) | Q(requirement__icontains=wd)
                    , employer_id=user_id).all()
                print(wd, user_type)
                # return r_qs
            elif user_type == 'Candidate':
                r_qs = Job.objects.filter(
                    Q(title__icontains=wd) | Q(content__icontains=wd) | Q(requirement__icontains=wd)
                    | Q(employer_id=user_id), status='Pass').all()

            elif user_type == 'Manager':

                wd = self.request.GET.dict().get('wd')
                # 多字段查询
                r_qs = Job.objects.filter(
                    Q(title__icontains=wd) | Q(content__icontains=wd) | Q(requirement__icontains=wd)).all()

        else:
            if user_type == 'Employer':
                r_qs = Job.objects.filter(employer_id=user_id).order_by('status')

            elif user_type == 'Candidate':
                r_qs = Job.objects.filter(status='Pass').order_by('status')
            else:
                r_qs = Job.objects.all().order_by('status')
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        return context


class ResumeList(ListView):
    model = Resume
    template_name = "accounts/list/resume_list.html"
    paginate_by = 3

    def get_queryset(self):
        user_id = self.request.user.id
        user_type = UserInfo.objects.filter(id=user_id).first().user_type
        wd = self.request.GET.dict().get('wd')
        if wd:

            if user_type != 'Manager':

                # 多字段查询
                r_qs = Resume.objects.filter(
                    Q(education_major__icontains=wd) | Q(detail__icontains=wd), username_id=user_id).all()
                return r_qs
            elif user_type == 'Manager':

                wd = self.request.GET.dict().get('wd')
                # 多字段查询
                r_qs = Resume.objects.filter(
                    Q(education_major__icontains=wd) | Q(detail__icontains=wd)).all()
                return r_qs
        else:
            if user_type != 'Manager':
                r_qs = Resume.objects.filter(username_id=user_id).all()
            else:
                r_qs = Resume.objects.all()
            return r_qs

    def get_context_data(self, **kwargs):
        return super(ResumeList, self).get_context_data(**kwargs)


class ManageEmployerList(ListView):
    model = UserInfo
    template_name = "accounts/list/employer_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = UserInfo.objects.filter(user_type='Employer').all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class ManageCandidateList(ListView):
    model = UserInfo
    template_name = "accounts/list/candidate_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = UserInfo.objects.filter(user_type='Candidate').all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class NoticeList(ListView):
    model = Notice
    template_name = "accounts/list/notice_list.html"
    paginate_by = 5

    def get_queryset(self):
        r_qs = Notice.objects.all()
        return r_qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
