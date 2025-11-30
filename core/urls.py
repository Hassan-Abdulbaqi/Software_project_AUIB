from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.intro, name='intro'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('service/<str:service_name>/', views.service_detail, name='service_detail'),
    path('order/<int:order_id>/location/', views.location_view, name='location'),
    path('order/<int:order_id>/checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_list, name='orders'),
    path('orders/<int:order_id>/track/', views.order_tracking, name='order_tracking'),
    path('profile/', views.profile, name='profile'),
]
