
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='accounts/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'profile/',
        views.profile_view,
        name='profile'
    ),

    path(
        'register/',
        views.register_view,
        name='register'
    ),
    path(
    'dashboard/',
    views.dashboard_view,
    name='dashboard'
    ),
    path(
    'submit-request/',
    views.submit_internship_request,
    name='submit_request'
    ),
    path(
    'my-requests/',
    views.my_requests_view,
    name='my_requests'
    ),
    path(
    'review-requests/',
    views.review_requests_view,
    name='review_requests'
    ),
]
