from django.shortcuts import render,redirect
from django.http import HttpResponse
from AdminApp.models import Userinfo,Reports
from UserApp.models import *
from datetime import date
# Create your views here.

def home(request):
    if "uname" in request.session:
        user=Userinfo.objects.get(username=request.session["uname"])
        profile=MyProfile.objects.get(username=user)
        posts=MyPosts.objects.filter(username=user)
        ## Filtering posts----------
        # apply for loop for each post and get its Id
        for post in posts:
            # Calculate the number of likes for the current post
            like_count = MyLikes.objects.filter(post_id=post.id).count()
           
            post.like_count = like_count
            
        
        

        ## --------------Suggestions-----------------
        other_user=[]  ## For storing info of other user which are not in session

        profiles=[]  ## Storing their profiles 

        all_users=Userinfo.objects.all()  ## Fetching all users from Userinfo model

        other_profile=MyProfile.objects.all()  ## Fetching all users from MyProfile model

        logdin_user=MyProfile.objects.get(username=user) ## Fetching one user from MyProfile model which is in session
        
        for i in other_profile:
            if i.profile_img==logdin_user.profile_img:
                continue
            profiles.append(i)
            
            
        
        for one_user in other_profile:
            
            if one_user.username==logdin_user.username:
                continue
            other_user.append(one_user)
            
        

        #----------------------------Suggestions----------
            
            non_logdin=[]
            for one_user in all_users:
                if one_user.username==user.username:
                    continue
                else:
                    non_logdin.append(one_user)
            
            non_friends=[]
            myfriends=Friends.objects.all()
            for i in myfriends:
                for j in non_logdin:
                    
                    if i.username==j.username:
                        continue
                    else:
                        
                    
                        non_friends.append(j)
                break
       
            #------ TOtal Friends----------
        # all_friends=Friends.objects.filter(username=user)
        # count=0
        # for i in all_friends:
        #     count+=1
        friends_count =Friends.objects.filter(username=user).count()

        return render(request,"home.html",{"posts":posts,"profile":profile,"range":(1,2),"other_user":other_user,"profiles":profiles,"non_friends":non_friends,"friends_count":friends_count})
def signup(request):
    if request.method=="GET":
        return render(request,"signup.html",{})
    else:
        uname=request.POST["uname"]
        email=request.POST["email"]
        pwd=request.POST["pwd"]
        

        try:
            userinfo=Userinfo()
            userinfo.username=uname
            userinfo.email=email
            userinfo.password=pwd
            request.session["uname"]=uname
            request.session["email"]=email
            userinfo.save()
            
        except:
            return HttpResponse("This email is already exists!")
        else:
            
            return redirect(setupProfile)

def setupProfile(request):
    if request.method=="GET":
        if "uname" in request.session:
        # user=Userinfo.objects.get(username=request.session["uname"],email=request.session["email"])
            return render(request,"setupProfile.html")
        else:
            return redirect(signup)
    
    else:
        fname=request.POST["fname"]
        lname=request.POST["lname"]
        dob=request.POST["dob"]
        mob=request.POST["mob"]
        bio=request.POST["bio"]
        image_url=request.FILES["image_url"]
        
        if "uname" in request.session:
            # try:
            try:
                user=Userinfo.objects.get(username=request.session["uname"])
                user.first_name=fname
                user.last_name=lname
                user.dob=dob
                user.mobile_no=mob
                print("-----------------")
                myprofile=MyProfile(username=user)
                print("---------MyProfile done--------")

                # mypost=MyPosts(username=user)
                # print("---------MyPosts done--------")

                mycomments=MyComments(username=user)
                print("---------Comments done--------")

                mylike=MyLikes(username=user)
                print("---------Likes done--------")

                myfriend=Friends(username=user)
                print("---------Friends done--------")



            except:
                return HttpResponse("This username is already exists")
            else:
                user.save()
                myprofile.save()
                mypost.save()
                mycomments.save()
                mylike.save()
                myfriend.save()
                return redirect(home)
        else:
            return redirect(signIn)
def signIn(request):
    if request.method=="GET":
        return render(request,"SignIn.html")

    else:
        uname=request.POST["uname"]
        pwd=request.POST["pwd"]
        try:
            user=Userinfo.objects.get(username=uname,password=pwd)
        except:
            return redirect(signup)
        else:
            request.session["uname"]=uname
            return redirect(home)
def signOut(request):
    if request.method=="GET":
        request.session.clear()
        return redirect(signIn)
def myProfile(request):
    if request.method=="GET":
        user=Userinfo.objects.get(username=request.session["uname"])
        profile=MyProfile.objects.get(username=user)

        posts=MyPosts.objects.filter(username=user)
        friends_count =Friends.objects.filter(username=user).count()
        posts_count =MyPosts.objects.filter(username=user).count()

        return render(request,"profile.html",{"profile":profile,"posts":posts,"friends":friends_count,"total_posts":posts_count})

        

    else:
        uname=request.POST["uname"]
        pwd=request.POST["pwd"]
        try:
            user=Userinfo.objects.get(username=uname,password=pwd)
        except:
            return redirect(signup)
        else:
            pass
def changeProfile(request):
    user=Userinfo.objects.get(username=request.session["uname"])
    if request.method=="GET":
       ## Getting object of logged in user 
        profile=MyProfile.objects.get(username=user)
        ##creating object of MyPosts to check tottal number of posts
        posts=MyPosts.objects.filter(username=user)
        return render(request,"changeProfile.html",{"profile":profile})
    else:
        try:
            img=request.FILES["profile"]
            bio=request.POST["bio"]
            profile=MyProfile.objects.get(username=user)
        except:
            return redirect(myProfile)
        else:
            profile.profile_img=img
            profile.bio=bio
            profile.save()
        return redirect(myProfile)
    
def addPost(request):
    user=Userinfo.objects.get(username=request.session["uname"])
    if request.method=="GET":
        return render(request,"addpost.html")
    
    else:
        img=request.FILES["post"]
        caption=request.POST["caption"]

        post=MyPosts(username=user,post_img=img,caption=caption)
        post.save()
        return redirect(myProfile)
        
def myLikes(request,pid):
    if "uname" in request.session:
        user=Userinfo.objects.get(username=request.session["uname"])
        if request.method=="GET":
            try:
                ## Getting object related to that post and username
                old_like=MyLikes.objects.get(username=user,post_id=pid)
            except:
                ## We have to add new like
                new_like=MyLikes()
                new_like.post_id=pid
                new_like.username=user
                new_like.likes=1
                new_like.save()
                return redirect(home)
            else:
                ## we have to remove the like
                old_like.delete()
                return redirect(home)

def myComments(request,pid):
    if "uname" in request.session:
        user=Userinfo.objects.get(username=request.session["uname"])
        if request.method=="GET":
            old_comments=MyComments.objects.filter(post_id=pid)

            return render(request,"newComment.html",{"old_comments":old_comments,"user":user})
        else:
            comment=request.POST["comment"]
            ## Writting new comment 
            new_comment=MyComments()
            new_comment.username=user
            new_comment.post_id=pid
            new_comment.comment=comment
            new_comment.save()
            return redirect(home)


def addFriend(request,frnd_id):
    if "uname" in request.session:
        
        user=Userinfo.objects.get(username=request.session["uname"])

        frnd_info=MyProfile.objects.get(username=frnd_id)
       
        # print(frnd_info.username)
        myfriends=Friends()
        myfriends.friends_username=frnd_info.username
        myfriends.username=user
        
        myfriends.save()

        all_friends=Friends.objects.filter(username=user)
        count=0
        for i in all_friends:
            count+=1
        
        
        return redirect(home)


def viewFriend(request,frnd_id):
    if "uname" in request.session:
        user=Userinfo.objects.get(username=request.session["uname"])
        if request.method=="GET":
            friend_info=MyProfile.objects.get(username_id=frnd_id)
            frinds_posts=MyPosts.objects.filter(username_id=frnd_id)
            # print(friend_info.bio)
            friends_count =Friends.objects.filter(username=frnd_id).count()
            posts_count =MyPosts.objects.filter(username=frnd_id).count()
            return render(request,"view_friend.html",{"friend_info":friend_info,"frinds_posts":frinds_posts,"friends_count":friends_count,"posts_count":posts_count})