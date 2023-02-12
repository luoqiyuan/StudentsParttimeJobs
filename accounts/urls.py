from django.urls import path, re_path

from accounts import views
from accounts.views import DeleteUserView, DeleteJobView, DeleteContactView, DeleteResumeView

app_name = 'accounts'
# routers = routers.DefaultRouter()
# routers.register('', views.BookView, basename='book')
urlpatterns = [
    path('register/', views.register, name='register'),
    #
    path('login/', views.user_login, name='login'),
    # path('login/', views.LoginUser, name='login'),
    path('logout/', views.user_logout, name='logout'),
    #
    path('info_index/<int:pk>/', views.info_index, name='info_index'),
    path('update_img/', views.UploadImageView.as_view(), name='update_img'),
    #
    path('change_password/', views.change_password, name='change_password'),

    path('candidate/<int:id>/', views.CandidateDetail.as_view(), name='candidate'),
    path('update_candidate/<int:id>/', views.UpdateCandidateView.as_view(), name='update_candidate'),

    path('resume_list/', views.ResumeList.as_view(), name='resume_list'),
    path('resume_detail/<int:id>', views.ResumeDetail.as_view(), name='resume_detail'),

    path('create_resume/', views.CreateResume.as_view(), name='create_resume'),
    path('create_job/', views.CreateJob.as_view(), name='create_job'),

    path('employer/<int:id>/', views.EmployerDetail.as_view(), name='employer'),
    path('update_employer/<int:id>/', views.UpdateEmployerView.as_view(), name='update_employer'),
    path('job_list/', views.JobList.as_view(), name='job_list'),
    path('job_detail/<int:id>', views.JobDetail.as_view(), name='job_detail'),
    # 投递简历
    path('resume_send/', views.resume_send, name='resume_send'),

    path('message_list/', views.message_list, name='message_list'),
    path('message_detail/<int:id>/', views.message_detail, name='message_detail'),
    path('add_message/<int:id>/', views.add_message, name='add_message'),

    # 管理员
    path('manager_candidate_list/', views.ManageCandidateList.as_view(), name='manager_candidate_list'),
    path('manage_candidate_update/<int:id>/', views.ManageCandidateUpdateView.as_view(),
         name='manage_candidate_update'),

    path('manager_employer_list/', views.ManageEmployerList.as_view(), name='manager_employer_list'),
    path('manage_employer_update/<int:id>/', views.ManageEmployerUpdateView.as_view(),
         name='manage_employer_update'),

    path('manager_resume_list/', views.ResumeList.as_view(), name='manager_resume_list'),
    path('manage_resume_update/<int:id>/', views.ManageResumeUpdateView.as_view(), name='manage_resume_update'),

    path('manager_job_list/', views.JobList.as_view(), name='manager_job_list'),
    path('manage_job_update/<int:id>/', views.ManageJobUpdateView.as_view(), name='manage_job_update'),

    # path('manager_candidate_list/', views.ManageCandidateList.as_view(), name='manager_candidate_list'),
    # path('manage_candidate_update/<int:id>/', views.ManageCandidateUpdateView.as_view(), name='manage_candidate_update'),
    #
    # path('manager_employer_list/', views.ManageEmployerList.as_view(), name='manager_employer_list'),
    # path('manage_employer_update/<int:id>/', views.ManageEmployerUpdateView.as_view(), name='manage_employer_update'),
    #
    # path('manager_resume_list/', views.ManageResumeList.as_view(), name='manager_resume_list'),
    # path('manage_resume_update/<int:id>/', views.ManageResumeUpdateView.as_view(), name='manage_resume_update'),
    #
    # path('manager_job_list/', views.ManageJobList.as_view(), name='manager_job_list'),
    # path('manage_job_update/<int:id>/', views.ManageJobUpdateView.as_view(), name='manage_job_update'),

    # path('', views.Index.as_view(), name='index'),
    path('', views.index, name='index'),

    path('delete_user/<int:pk>/', DeleteUserView.as_view(), name='delete_user'),
    path('delete_resume/<int:pk>/', DeleteResumeView.as_view(), name='delete_resume'),
    path('delete_job/<int:pk>/', DeleteJobView.as_view(), name='delete_job'),
    path('delete_contact/<int:pk>/', DeleteContactView.as_view(), name='delete_contact'),
    # path('manager/<int:id>/', views.MangerDetail.as_view(), name='manager'),

    # path('search_candidate/', views.post_search, name='post_search')
    # path('search/',views.post_search,name='post_search')
    # path('search/',views.post_search,name='post_search')
    # path('search/',views.post_search,name='post_search')
    # path('job_list/', views.JobList.as_view(), name='job_list'),
    # path('job_detail/<int:id>', views.JobDetail.as_view(), name='job_detail'),
    # path('booklist/', views.BookListView.as_view(), name='book_list'),
    # path('index/', views.BookListView.as_view(), name='index'),
    # # 默认
    # path('show/', views.show, name='show'),

    # path("<int:ISBN>/", views.BookDetailView.as_view(), name='book_detail'),
    # path('reader/<int:id>', views.ReaderDetailView.as_view(), name='reader_detail')
    # path('', views.BookView.as_view({'get': 'list', 'post': 'create', }), name='book_view'),
    # path("<id>/", views.BookView.as_view({
    #     'get': 'retrieve', 'put': 'update', 'delete': 'destroy'
    # }), name='book_detail'),

    #

]
# urlpatterns += routers.urls
