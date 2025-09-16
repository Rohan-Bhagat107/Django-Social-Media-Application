from django.db import models
from AdminApp.models import Userinfo
# Create your models here.
import datetime

class MyPosts(models.Model):
    post_img=models.ImageField(default="abc.jpg",upload_to="Images",blank=True,null=True)
    caption=models.CharField(max_length=60,blank=True)
    Likes=models.IntegerField(blank=True,default=0)
    Comments=models.CharField(max_length=60,blank=True,default=0)
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)

    class Meta:
        db_table="MyPosts"
class MyProfile(models.Model):
    profile_img=models.ImageField(default="abc.jpg",upload_to="Images",blank=True,null=True)
    bio=models.CharField(max_length=150,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    total_Friends=models.IntegerField(blank=True,null=True,default=0)
    # following=models.IntegerField(blank=True,null=True,default=0)
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)

    class Meta:
        db_table="MyProfile"

class Friends(models.Model):
    friends_username=models.CharField(max_length=20)
    friends_profile=models.ForeignKey(MyProfile,on_delete=models.CASCADE,blank=True,null=True)
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)
    
    class Meta:
        db_table="Friends"

class MyLikes(models.Model):
    post_id=models.IntegerField(blank=True,null=True)
    like=models.IntegerField(blank=True,default=0)
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)

    class Meta:
        db_table="MyLikes"

class MyComments(models.Model):
    post_id=models.IntegerField(blank=True,null=True)   
    comment=models.CharField(max_length=60,blank=True)
    username=models.ForeignKey(Userinfo,on_delete=models.CASCADE)


    class Meta:
        db_table="MyComments"


