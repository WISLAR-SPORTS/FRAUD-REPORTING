from django.urls import path
from . import views




urlpatterns = [

    path('', views.login_view, name='login'),

    path('register/', views.register_view, name='register'),

    path('logout/', views.logout_view, name='logout'),
path('citizen/dashboard/', views.citizen_dashboard, name='citizen_dashboard'),
path( 'citizen/submit/', views.submit_complaint, name='submit_complaint' ),
 path( 'citizen/complaints/', views.my_complaints, name='my_complaints' ),
 path('citizen/profile/edit/', views.edit_profile, name='edit_profile'),
]