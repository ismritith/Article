from django.shortcuts import render,redirect,resolve_url
from home.models import Article,Author
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.mail import send_mail
from django.conf import settings

from django.utils.http import url_has_allowed_host_and_scheme


def index(req):
    articles = Article.objects.all()
    context = {
        'articles':articles
    }
    return render(req,'index.html',context)

@login_required
def detail(request,slug):
    article = Article.objects.get(slug = slug)
    context = {
        'article':article
    }
    return render(request,'detail.html',context)

@login_required
def create(request):
    if request.method=="POST":
        title = request.POST.get('title','default title')
        content = request.POST.get('content')
        email = request.POST.get('email')
        author = Author.objects.get(id = request.POST.get('author'))
        editor = Author.objects.get(id = request.POST.get('editor'))
        Article.objects.create(
            title = title,
            content = content,
            author_email = email,
            author = author,
            editor = editor,
        )

        return redirect('home')

    authors = Author.objects.all()
    context = {
        'authors':authors
    }
    return render(request,'create.html',context)

@login_required
def update(request,id):
    article = Article.objects.get(id=id)
    if request.method=="POST":
        article.title = request.POST.get('title','default title')
        article.content = request.POST.get('content')
        article.author_email = request.POST.get('email')
        article.author = Author.objects.get(id = request.POST.get('author'))
        article.editor = Author.objects.get(id = request.POST.get('editor'))
        article.save()
        return redirect('home')

    authors = Author.objects.all()
    context = {
        'authors':authors,
        'article':article
    }
    return render(request,'create.html',context)

@login_required
def delete(request,id):
    if request.method == "POST":
        Article.objects.get(id = id).delete()
    return redirect('home')


# @login_required
# def admin_login(request):
#     try:
#         if request.user.is_authenticated:
#             return redirect('/dashboard/')

#         if request.method == 'POST':
#             username = request.POST.get('username')
#             password = request.POST.get('password')

#             user_exists = User.objects.filter(username=username).exists()
#             if not user_exists:
#                 messages.info(request, 'Account not found')
#                 return redirect('/admin-login/')

#             user_obj = authenticate(username=username, password=password)

#             if user_obj and user_obj.is_staff:  # Allow staff/admin
#                 login(request, user_obj)
#                 return redirect('/dashboard/')
            
#             messages.info(request, 'Invalid credentials')
#             return redirect('/admin-login/')

#         return render(request, 'login.html')
    
#     except Exception as e:
#         print(e)
#         messages.error(request, 'Something went wrong!')
#         return redirect('/admin-login/')
    

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)

                # Get next URL
                next_url = request.GET.get('next')

                # Validate the URL to prevent open redirect
                if next_url and url_has_allowed_host_and_scheme(
                    url=next_url,
                    allowed_hosts={request.get_host()},
                    require_https=request.is_secure(),
                ):
                    
                    send_mail(
                        subject='Welcome to My Site!',
                        message='Thanks for signing up.',
                        from_email=settings.DEFAULT_FROM_EMAIL,
                        recipient_list=[user.email],
                        fail_silently=False,
                    )
                    return redirect(next_url)
                
                # Fallback to home safely
                return redirect(resolve_url('home'))
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})


def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        # validation
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        # create user
        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()

        messages.success(request, "Account created successfully! Please login.")
        return redirect('login')

    return render(request, 'register.html')



def logout_view(request):
    if request.method == "POST":
        logout(request)
    
    return redirect('home')



