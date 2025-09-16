from django.contrib import admin
from AdminApp.models import Userinfo,Reports
# Register your models here.
class UserAdmin(admin.ModelAdmin):
    list_display=("first_name","last_name","dob","email","mobile_no","username","password")

class ReportAdmin(admin.ModelAdmin):
    list_display=("username","total_reports")

admin.site.register(Userinfo,UserAdmin)
admin.site.register(Reports,ReportAdmin)