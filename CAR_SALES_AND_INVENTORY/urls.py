"""
URL configuration for CAR_SALES_AND_INVENTORY project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from INVENTORY import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('blog/', views.blog, name='blog'),
    path('blog-single/', views.blog_single, name='blog_single'),
    path('contact/', views.contact, name='contact'),
    path('services/', views.services, name='services'),
    path('car/', views.car, name='car'),
    path('car_single/', views.car_single, name='car_single'),
    path('pricing/', views.pricing, name='pricing'),
    path ('signup/', views.signup, name='signup'),
    path ('login/', views.user_login, name='login'),
    path ('logout/', views.user_logout, name='logout'),
    path('accounts/login/', views.user_login, name='login'),

    path('booking-success/', views.booking_success, name='booking_success'),
    path("rent-car/", views.rent_car, name="rent_car"),
    path("car/car_single/", views.car_single, name="car_single"),
    
    #payment
    path('option/', views.option, name='option'),
    path("payment/", views.pay_view, name="payment"),
    path('upi/', views.upi, name='upi'),
    path('cod_success/', views.cod_success, name='cod_success'),
    path("payt/", views.payment, name="payt"),
    path("payconfirm/", views.payconfirm, name="payconfirm"),
    path('upi/', views.upi, name='upi'),
    path('callback/', views.callback, name='callback'),



]

