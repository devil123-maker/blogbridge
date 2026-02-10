from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    path('',views.signup,name='signup-page'),
    path('loginn/', views.loginn, name='login-page'),
    path('home/',views.home,name="home-page"),
    path('mypost/',views.myPost,name='mypost-page'),
    path('newpost/',views.newPost,name='newpost-page'),
    path('signout/',views.signout,name='singout-btn'),
    path('post/<int:pk>/edit/',views.post_edit,name='post_edit'),
    path('post/<int:pk>/delete/',views.post_delete,name='post_delete'),
    path('search/',views.user_search,name='user_search'),
    path('user/<str:username>/',views.user_posts,name='user_posts')

]