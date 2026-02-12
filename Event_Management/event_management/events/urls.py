# events/urls.py
from django.urls import path
from . import views
from django.views.generic import TemplateView



urlpatterns = [
    path('', views.home, name='home'),
    path('event/<str:event_slug>/book/', views.book_event, name='book_event'),
    path('payment/success/', views.payment_success, name='payment_success'),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('about/', views.about, name='about'),  # Add this line
    path('contact/', views.contact, name='contact'),
    path('event/birthday/', views.birthday_detail, name='birthday_detail'),
    path('wedding/event/', views.wedding_detail, name='wedding_detail'),
    path('naming/event/', views.naming, name='naming'),
    path('conference/event/', views.conference, name='conference'),
    path('party/event/', views.party, name='party'),
    path('bachpart/event/', views.bachpart, name='bachpart'),
    path('confirmation/', TemplateView.as_view(template_name='confirmation.html'), name='confirmation'),
    #path('send-email/', views.send_email_view, name='send_email'),
]