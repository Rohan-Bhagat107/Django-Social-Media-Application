from django.db import models

# Create your models here.
class Userinfo(models.Model):
    first_name=models.CharField(max_length=25,blank=True)
    last_name=models.CharField(max_length=25,blank=True)
    dob=models.DateField(blank=True,null=True)
    username=models.CharField(max_length=20,unique=True)
    email=models.EmailField(max_length=25,unique=True)
    mobile_no=models.CharField(max_length=15,blank=True)
    password=models.CharField(max_length=25)


    class Meta:
        db_table="UserInfo"
    def __str__(self):
        return self.username

class Reports(models.Model):
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)
    total_reports=models.IntegerField(default=0)

    class Meta:
        db_table="Reports"
    
    def __str__(self):
        return self.username
    

