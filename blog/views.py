from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from .models import Post
from . import models
from django.contrib.auth.decorators import login_required
from django.db.models import Q

# Create your views here.
def signup(request):
    if request.method == 'POST':
        name = request.POST.get('uname')
        email = request.POST.get('uemail')
        password = request.POST.get('upassword')
        newUser = User.objects.create_user(username=name,email=email,password=password)
        newUser.save()
        return redirect('/loginn')
    return render(request,'blog/signup.html')

def loginn(request):
    if request.method == 'POST':
        name = request.POST.get('uname')
        password = request.POST.get('upassword')
        user = authenticate(request,username = name , password = password)
        if user is not None:
            login(request,user)
            return redirect('/home')
        else:
            return redirect('/login')
    return render(request,'blog/login.html')

def home(request):
    context = {
        'posts' : Post.objects.all()
    }
    return render(request,'blog/home.html',context)

def newPost(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        author = request.user
        npost = models.Post(title=title, content=content, author = request.user)
        npost.save()
        return redirect('/home')
    return render(request,'blog/newpost.html')

def myPost(request):
    context = {
        'posts' : Post.objects.filter(author = request.user)
    }
    return render(request,'blog/mypost.html',context)

def signout(request):
    logout(request)
    return redirect('/loginn')

@login_required
def post_edit(request,pk):
    post = get_object_or_404(Post,pk=pk,author=request.user)
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        return redirect('/mypost')
    return render(request,'blog/post_edit.html',{'post':post})

@login_required
def post_delete(request,pk):
    post = get_object_or_404(Post,pk=pk,author=request.user)
    if request.method == 'POST':
        post.delete()
        return redirect('/mypost')
    return render(request,'blog/post_delete.html',{'post':post})

@login_required
def user_search(request):
    query = request.GET.get('q')
    users = []

    if query:
        users = User.objects.filter(
            Q(username__icontains=query) )
        
    context = {
        "users": users,
        "query": query
    }
    return render(request,'blog/user_search.html',context)

@login_required
def user_posts(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user)

    return render(request, "blog/user_posts.html", {
        "user": user,
        "posts": posts
    })