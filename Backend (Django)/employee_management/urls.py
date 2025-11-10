"""
Main URL configuration for employee_management project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
    path('api/dashboard/', include('dashboard.urls')),  # Day 4: Dashboard & Day 6: Tasks/Projects
    path('api/notifications/', include('notifications.urls')),  # Day 7: Notifications
    path('api/leaves/', include('leaves.urls')),  # Day 8: Leave Management
    path('api/attendance/', include('attendance.urls')),  # Day 10: Attendance Management
    path('api/chat/', include('chat.urls')),  # Day 12: Chat System
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
