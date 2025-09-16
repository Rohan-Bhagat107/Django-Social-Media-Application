from django.forms import ModelForm
from AdminApp.models import UserInfo,Reports


class UserInfoForm(ModelForm):
    model=UserInfo
    fields="__all__"

class ReportsForm(ModelForm):
    model=Reports
    fields="__all__"