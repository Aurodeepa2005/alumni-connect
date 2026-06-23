from django.urls import path, include

urlpatterns = [
    path('users/', include('apps.users.urls')),
    # path('auth/',include('apps.authentication.urls')),
    # path('mentorship/', include('apps.mentorship.urls')),
    # path('groups/', include('apps.groups.urls')),
    # path('feeds/', include('apps.feeds.urls')),
]