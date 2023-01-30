from django.urls import path

from accounts import views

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

    path('employer/<int:id>/', views.EmployerDetail.as_view(), name='employer'),
    path('update_employer/<int:id>/', views.UpdateEmployerView.as_view(), name='update_employer'),
    path('job_list/', views.JobList.as_view(), name='job_list'),
    path('job_detail/<int:id>', views.JobDetail.as_view(), name='job_detail'),
    path('users/send/',views.user_send,name=' user_send'),
    # path('manager/<int:id>/', views.MangerDetail.as_view(), name='manager'),

    # path('job_list/', views.JobList.as_view(), name='job_list'),
    # path('job_detail/<int:id>', views.JobDetail.as_view(), name='job_detail'),
    # path('booklist/', views.BookListView.as_view(), name='book_list'),
    # path('index/', views.BookListView.as_view(), name='index'),
    # # 默认
    # path('show/', views.show, name='show'),
    path('', views.Index.as_view(), name='index'),
    # path("<int:ISBN>/", views.BookDetailView.as_view(), name='book_detail'),
    # path('reader/<int:id>', views.ReaderDetailView.as_view(), name='reader_detail')
    # path('', views.BookView.as_view({'get': 'list', 'post': 'create', }), name='book_view'),
    # path("<id>/", views.BookView.as_view({
    #     'get': 'retrieve', 'put': 'update', 'delete': 'destroy'
    # }), name='book_detail'),

    # re_path('(?P<id>\d+)', views.BookDetailView.as_view(), name='book_detail'),

    # path('about/', views.about'), name='about'),
    # path('show/', views.Show.as_view(), name='show'),
    # path('book_list/', views.BookList.as_view(), name='book_list'),
    # path('collect_book_list/', views.CollectBookList.as_view(), name='collect_book_list'),
    #
    # path('search/', views.SearchBook.as_view(), name='search'),
    # path('collect', views.Collect.as_view(), name='collect'),
    # path('book_detail/<int:ISBN>/', views.BookDetail.as_view(), name='book_detail'),
    #

    # # path('search_book/', views.SearchBook.as_view(), name='search_book'),
    # path('register/', views.Register.as_view(), name='register'),
    # path('borrow_book/', views.BorrowBook.as_view(), name='borrow_book'),
    # path('renew_book/', views.RenewBook.as_view(), name='renew_book'),
    # path('return_book/', views.ReturnBook.as_view(), name='return_book'),
    # path('borrow_record/', views.BorrowRecord.as_view(), name='borrow_record'),
    # path('borrow_record_history/', views.BorrowRecordHistory.as_view(), name='borrow_record_history'),
    # path('change_password/', views.ChangePassword.as_view(), name='change_password'),
    #
    # path('manager_information/', views.ManagerInformation.as_view(), name='manager_information'),
    # path('manage_user/', views.ManageUser.as_view(), name='manage_user'),
    # path('manage_book/', views.ManageBook.as_view(), name='manage_book'),
    # path('manage_borrow/', views.ManageBorrow.as_view(), name='manage_borrow'),
    # path('manage_password/', views.ManagePassword.as_view(), name='manage_password'),
]
# urlpatterns += routers.urls
