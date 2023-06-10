from django import forms

from accounts.models import UserInfo, Resume, Job, MessagesDetail


# ---------------------------------BASE FORM---------------------------------------------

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

    user_type = forms.ChoiceField(widget=forms.RadioSelect(),
                                  label='',
                                  choices=(('Candidate', '求职者'), ('Employer', '企业'),
                                           # ('Manage', '管理员')
                                           ),
                                  initial='Candidate',

                                  )
    # widgets = {
    #     'username': forms.TextInput(attrs={'class': 'ssss'}),
    # }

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
    user_type = forms.ChoiceField(widget=forms.RadioSelect(), label='',
                                  choices=(('Candidate', '求职者'), ('Employer', '企业')),

                                  )

    class Meta:
        model = UserInfo
        fields = ('username', 'email', 'phone', 'user_type')

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password'] != cd['password2']:
            raise forms.ValidationError('两次密码不一致！')
        return cd['password2']


class ChangePasswordForm(forms.Form):
    new_password = forms.CharField(widget=forms.PasswordInput(), label='输入新的密码')
    password2 = forms.CharField(widget=forms.PasswordInput(), label='重新输入密码')


class AddMessage(forms.Form):
    class Meta:
        model = MessagesDetail
        fields = '__all__'


# -----------------------------END BASE FORM----------------------------------------------


class CreateResumeForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Resume
        fields = "__all__"
        widgets = {
            'username': forms.HiddenInput()
        }
        exclude = (['is_active', ])


class CreateJobForm(forms.ModelForm):
    initial = {'employer': 2}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Job
        fields = "__all__"
        exclude = ['status']
        widgets = {
            'employer': forms.HiddenInput(),
            'state': forms.HiddenInput()
        }


# -------------------------------------------------------------------------------------------
# 修改 用户头像
class UploadImageForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = UserInfo
        fields = ["image"]


class UpdateCandidateForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = UserInfo
        fields = ['phone', 'email', 'contact', 'nickname', 'sex']

        widgets = {
            # 'phone': forms.TextInput(attrs={'class': 'bg'})
            'phone': forms.TextInput()

        }

        # exclude = (['image'])


class UpdateEmployerForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = UserInfo
        fields = ['phone', 'email', 'contact', 'company', 'city']


class UpdateJobForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Job
        fields = '__all__'
        exclude = (['employer', 'status'])


class ManagerUpdateJobForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            if name == 'requirement':
                field.widget.attrs = {'type': 'textarea'}

            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Job
        fields = '__all__'

        # exclude = (['employer', 'status'])


class UpdateResumeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Resume
        fields = '__all__'
        widgets = {
            'username': forms.HiddenInput()
        }
        exclude = (['is_active', ])


# -------------------------------------------------------------------------------------------
class ManagerUpdateResumeForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():
            field.widget.attrs = {"class": "form-control"}

    class Meta:
        model = Resume
        fields = '__all__'
        exclude = (['is_active', ])
