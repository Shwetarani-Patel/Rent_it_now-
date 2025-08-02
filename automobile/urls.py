from django.contrib import admin
from django.urls import path
from . import views
urlpatterns = [
    path('',views.indexpage,name="index"),
    path('login',views.loginpage,name="login"),
    path('about', views.aboutpage, name="about"),
    path('booking', views.bookingpage, name="booking"),
    path('car', views.carpage, name="car"),
    path('contact', views.contactpage, name="contact"),
    path('detail', views.detailpage, name="detail"),
    path('service', views.servicepage, name="service"),
    path('team', views.teampage, name="team"),
    path('testimonial', views.testimonialpage, name="testimonial"),
    path('signup', views.signuppage, name="signup"),
    path('addvehicle', views.addvehiclepage, name="addvehicle"),
    path('fetchvehicle', views.fetchvehicle, name="fetchvehicle"),
    path('fetchlogin',views.fetchlogin,name="fetchlogin"),
    path('fetchcontact', views.fetchcontact, name="fetchcontact"),
    path('fetchregister',views.fetchreg,name="fetchreg"),
    path('checklogin',views.checklogin,name="checklogin"),
    path('logout',views.logout,name="logout"),
    path('singlevehicle/<int:pid>',views.singlevehicle,name="singlevehicle")
]
