from django.urls import path
from apps.authentication import views, admin_views

urlpatterns = [
    path('signup/student/', views.student_signup, name='student-signup'),
    path('signup/alumni/', views.alumni_signup, name='alumni-signup'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),
    path('me/', views.get_current_user, name='current-user'),
    
    # Admin endpoints
    path('admin/alumni/pending/', admin_views.get_pending_alumni, name='pending-alumni'),
    path('admin/alumni/<int:user_id>/verify/', admin_views.verify_alumni, name='verify-alumni'),
    path('admin/alumni/<int:user_id>/reject/', admin_views.reject_alumni, name='reject-alumni'),
    path('admin/users/', admin_views.get_all_users, name='all-users'),
]
