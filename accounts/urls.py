from django.urls import path

import accounts.my_views.base_views.base_view
# 基础方法
import accounts.my_views.base_views.base_view as base_view
# 视图类
import accounts.my_views.create_views.create_view as create_view
import accounts.my_views.delete_views.delete_view as delete_view
import accounts.my_views.detail_views.detail_view as detail_view
import accounts.my_views.list_views.list_view as list_view
import accounts.my_views.update_views.update_view as update_view
from accounts import views

app_name = 'accounts'
# routers = routers.DefaultRouter()
# routers.register('', views.BookView, basename='book')
urlpatterns = [
    path('register/', accounts.my_views.base_views.base_view.register, name='register'),
    #
    path('login/', base_view.user_login, name='login'),
    # path('login/', views.LoginUser, name='login'),
    path('logout/', base_view.user_logout, name='logout'),
    #
    path('info_index/<int:pk>/', base_view.info_index, name='info_index'),

    #
    path('change_password/', base_view.change_password, name='change_password'),
    # path('candidate_list/', list_view.ManageCandidateListandidate_list.as_view(), name='candidate_list'),
    path('candidate/<int:id>/', detail_view.CandidateDetail.as_view(), name='candidate'),

    path('resume_list/', list_view.ResumeList.as_view(), name='resume_list'),
    path('resume_detail/<int:id>', detail_view.ResumeDetail.as_view(), name='resume_detail'),

    path('create_resume/', create_view.CreateResume.as_view(), name='create_resume'),
    path('create_job/', create_view.CreateJob.as_view(), name='create_job'),

    path('employer/<int:id>/', detail_view.EmployerDetail.as_view(), name='employer'),
    path('job_list/', list_view.JobList.as_view(), name='job_list'),
    path('job_detail/<int:id>', detail_view.JobDetail.as_view(), name='job_detail'),

    path('update_candidate/<int:id>/', update_view.UpdateCandidateView.as_view(), name='update_candidate'),
    path('update_employer/<int:id>/', update_view.UpdateEmployerView.as_view(), name='update_employer'),
    path('update_job/<int:id>/', update_view.JobUpdateView.as_view(), name='update_job'),
    path('update_img/', update_view.UploadImageView.as_view(), name='update_img'),
    path('update_resume/<int:id>/', update_view.ResumeUpdateView.as_view(), name='update_resume'),

    # 投递简历
    path('send_resume/', views.resume_send, name='send_resume'),
    path('send_list/', views.send_list, name='send_list'),
    path('delete_send/<int:pk>/', views.DeleteSendView.as_view(), name='delete_send'),
    # 返回商家接收到的简历
    path('receive_list/', views.receive_list, name='receive_list'),

    # 消息
    path('message_list/', views.message_list, name='message_list'),
    path('message_detail/<int:id>/', views.message_detail, name='message_detail'),
    path('add_message/<int:id>/', views.add_message, name='add_message'),

    # 管理员
    path('manager_candidate_list/', list_view.ManageCandidateList.as_view(), name='manager_candidate_list'),
    path('manage_candidate_update/<int:id>/', update_view.ManageCandidateUpdateView.as_view(),
         name='manage_candidate_update'),

    path('manager_employer_list/', list_view.ManageEmployerList.as_view(), name='manager_employer_list'),
    path('manage_employer_update/<int:id>/', update_view.ManageEmployerUpdateView.as_view(),
         name='manage_employer_update'),

    path('manager_resume_list/', list_view.ResumeList.as_view(), name='manager_resume_list'),
    path('manage_resume_update/<int:id>/', update_view.ManageResumeUpdateView.as_view(), name='manage_resume_update'),

    # 公告栏
    path('notice_detail/<int:id>/', detail_view.NoticeDetail.as_view(), name='notice_detail'),
    path('manager_notice_list/', list_view.NoticeList.as_view(), name='manager_notice_list'),
    path('manager_create_notice/', create_view.CreateNotice.as_view(), name='manager_create_notice'),
    path('manager_update_notice/<int:id>/', update_view.UpdateNotice.as_view(), name='manager_update_notice'),

    path('manager_job_list/', list_view.JobList.as_view(), name='manager_job_list'),
    path('manage_job_update/<int:id>/', update_view.ManageJobUpdateView.as_view(), name='manage_job_update'),

    path('delete_user/<int:pk>/', delete_view.DeleteUserView.as_view(), name='delete_user'),
    path('delete_resume/<int:pk>/', delete_view.DeleteResumeView.as_view(), name='delete_resume'),
    path('delete_job/<int:pk>/', delete_view.DeleteJobView.as_view(), name='delete_job'),
    path('delete_contact/<int:pk>/', delete_view.DeleteContactView.as_view(), name='delete_contact'),
    path('delete_notice/<int:pk>/', delete_view.DeleteNoticeView.as_view(), name='delete_notice'),

    path('', base_view.index, name='index'),

]
# urlpatterns += routers.urls
