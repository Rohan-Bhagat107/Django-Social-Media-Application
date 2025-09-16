from django.urls import path
from . import views

urlpatterns = [
    path('', views.signIn),
    path('signup', views.signup),
    path('home', views.home),
    path('setupProfile', views.setupProfile),
    path('signOut', views.signOut),
    path('myprofile', views.myProfile),
    path('changeProfile', views.changeProfile),
    path('addpost', views.addPost),
    path('like/<pid>', views.myLikes),
    path('comment/<pid>', views.myComments),
    path('notification/<frnd_id>', views.addFriend),
    path('viewfriend/<frnd_id>', views.viewFriend),

    
]