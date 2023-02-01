from django import forms

from accounts.models import UserInfo, Resume, Job


# from library.models import Reader


# class RegisterForm(forms.Form):
#     is_manage = False
#     username = forms.CharField(min_length=4, label="姓名",
#                                error_messages={"min_length": "你太短了", "required": "该字段不能为空!"})
#     password = forms.CharField(
#         widget=forms.PasswordInput())
#     telephone = forms.CharField(label='电话')
#     email = forms.EmailField(label='邮箱')
#     addr = forms.CharField(label='地址')


class LoginForm(forms.Form):
    username = forms.CharField(min_length=4, label="姓名",
                               error_messages={"required": "该字段不能为空!"},
                               widget=forms.TextInput(attrs={'class': 'special'}))
    password = forms.CharField(widget=forms.PasswordInput(), label="密码")
    #     gender = forms.fields.ChoiceField(
    #     choices=((1, "男"), (2, "女"), (3, "保密")),
    #     label="性别",
    #     initial=3,
    #     widget=forms.RadioSelect()
    # )

    user_type = forms.ChoiceField(widget=forms.RadioSelect(), label='用户类型',
                                  choices=(('Candidate', '求职者'), ('Employer', '企业'), ('Manage', '管理员')),
                                  initial='Candidate',

                                  )
    widgets = {
        'username': forms.TextInput(attrs={'class': 'ssss'}),
    }

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)
    #
    #     for name, field in self.fields.items():
    #         field.widget.attrs = {'placeholder': field.label}
    #         if name == 'user_type':
    #             field.widget.attrs = {'selected': "selected"}


class UserRegistrationForm(forms.ModelForm):
    username = forms.CharField(min_length=4, label="姓名",
                               error_messages={"required": "该字段不能为空!"}, help_text='')
    password = forms.CharField(label='密码',
                               widget=forms.PasswordInput)
    password2 = forms.CharField(label='再次输入密码',
                                widget=forms.PasswordInput)
    phone = forms.CharField(label='手机号码',
                            )
    email = forms.EmailField(label='Email')
    user_type = forms.ChoiceField(widget=forms.RadioSelect(), label='用户类型',
                                  choices=(('Candidate', '求职者'), ('Employer', '企业'), ('Manage', '管理员')),

                                  )

    class Meta:
        model = UserInfo
        fields = ('username', 'email', 'phone', 'user_type')

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            raise forms.ValidationError('两次密码不一致！')
        return cd['password2']


class CreateResumeForm(forms.ModelForm):
    form_event = forms.CharField()

    class Meta:
        model = Resume
        fields = "__all__"


class UpdateCandidateForm(forms.ModelForm):
    class Meta:
        model = UserInfo
        fields = ['photo', 'phone', 'email', 'contact', 'nickname', 'sex']


class UpdateEmployer(forms.ModelForm):
    class Meta:
        model = UserInfo
        fields = ['phone', 'email', 'contact', 'company', 'city']


class UpdateJob(forms.ModelForm):
    class Meta:
        model = Job
        fields = '__all__'


class UpdateResume(forms.ModelForm):
    class Meta:
        model = Resume
        fields = '__all__'

# 修改 用户头像
class UploadImageForm(forms.ModelForm):
    class Meta:
        model = UserInfo
        fields = ["image"]


#
# class SearchForm(forms.Form):
#     book_name = forms.CharField(label='书籍名称')
#     type_id = forms.CharField(label='书籍类型')
#
#
class ChangePasswordForm(forms.Form):
    # username = forms.CharField()
    # old_password = forms.CharField(widget=forms.PasswordInput())
    new_password = forms.CharField(widget=forms.PasswordInput(), label='输入新的密码')
    password2 = forms.CharField(widget=forms.PasswordInput(), label='重新输入密码')
    # if new_password ==password2:
    #     UserInfo.objects.filter(id=requests.user.id)

# class BookEditForm(forms.Form):
#     ISBN = forms.CharField(max_length=20)  # 国际标准书号 主键
#     book_name = forms.CharField(max_length=20)  # 书名
#     book_author = forms.CharField(max_length=20)  # 作者
#     book_publisher = forms.CharField(max_length=20)  # 出版社
#     book_version = forms.CharField(max_length=20)  # 版本
#     book_price = forms.CharField(max_length=20)  # 价格
#     book_number = forms.IntegerField()  # 总库存数(馆藏数）
#     book_rest = forms.IntegerField()  # 可借数
#     book_place = forms.CharField(max_length=20)  # 所属书库
#     book_type = forms.CharField(max_length=20)  # 书籍类型
#     form_event = forms.CharField()
#
#
# class SearchUserForm(forms.Form):
#     username = forms.CharField(label='用户名')
#
#
# class UserEditForm(forms.Form):
#     username = forms.CharField(label='姓名')
#     telephone = forms.CharField(label='电话')
#     email = forms.EmailField(label='邮箱')
#     addr = forms.CharField(label='地址')
#
#
# # class BorrowEditForm(forms.Form):  # 借阅表
# #     reader_id = forms.CharField(max_length=20)  # 借书人学号
# #     reader_name = forms.CharField(max_length=20)  # 借书人姓名
# #     reader_tel = forms.CharField(max_length=20)  # 借书人联系方式
# #     book_id = forms.CharField(max_length=20)  # 书籍编号
# #     book_name = forms.CharField(max_length=20)  # 书名
# #     borrow_time = forms.DateTimeField()  # 借书时间
# #     expiration_date = forms.IntegerField()
# #     renew = forms.BooleanField()
# #     rest_time = forms.DateTimeField()
#
# class RestPasswordForm(forms.Form):
#     username = forms.CharField()
#     new_password = forms.CharField(widget=forms.PasswordInput())
#     password2 = forms.CharField(widget=forms.PasswordInput())
#
#
# class CreateBookForm(forms.ModelForm):
#     form_event = forms.CharField()
#
#     class Meta:
#         model = Book
#         fields = "__all__"
#
#
# class CreateBookPlaceForm(forms.Form):
#     new_book_place = forms.CharField()
#
#
# class CreateBookTypeForm(forms.Form):
#     new_book_type_id = forms.CharField()
#     new_book_type_name = forms.CharField()
#
#
# class LoginForm(forms.Form):
#     username = forms.CharField()
#     password = forms.CharField(widget=forms.PasswordInput)
#
#


#
# class UserEditForm(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = ('first_name', 'last_name', 'email')
