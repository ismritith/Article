#urls
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.urls import path
from django.views.generic import RedirectView
from .views import * 

urlpatterns = [
    path('',                            index,  name="home"),
    path('create/',                     create, name="create_article"),
    path('detail/<slug:slug>/',         detail, name="article_detail"),
    path('update/<int:id>/',            update, name="update_article"),
    path('delete/<int:id>/',            delete, name="delete_article"),
    path('accounts/login/',             login_view, name="login"),
    path('account/register/',           register_view, name='register'),
    path('accounts/logout/',            logout_view, name="logout"),

    path('forgot-password/', auth_views.PasswordResetView.as_view(
        template_name='password_reset.html'
    ), name='password_reset'),

    path('forgot-password/done/', auth_views.PasswordResetDoneView.as_view(
        template_name='password_reset_done.html'
    ), name='password_reset_done'),

    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(
        template_name='password_reset_confirm.html'
    ), name='password_reset_confirm'),

    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(
        template_name='password_reset_complete.html'
    ), name='password_reset_complete'),


]

    

    # path('admin/', include('customadmin.urls')),
    # path('dj-admin/', admin.site.urls),
    # path('', admin_login, name="admin-login")


