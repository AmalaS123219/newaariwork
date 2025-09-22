from django.urls import path
from . import views



urlpatterns = [
    path('', views.Home, name='home' ),
    path('aboutus', views.aboutus, name='aboutus'),
    path('contact_us', views.contactus, name='contact_us'), 
    path('gallery', views.gallery_view, name='gallery'),
    path('collection', views.collections, name='collection'),
    path('custom_orders', views.custom_orders, name='custom_orders' ),
    path('academy', views.svv_academy, name='academy'),
    path('enroll', views.enroll_view, name='enroll'),     

    path('signup', views.signup_view, name='signup'),
    path('login', views.login_view, name='login'),
    path('logout', views.logout_view, name='logout'),
]
