from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('accounts.urls')),
    path('dashboard/', include('dashboard.urls')),
    path('customers/', include('customers.urls')),
    path('leads/', include('leads.urls')),
    path('employees/', include('employees.urls')),
    path('tasks/', include('tasks.urls')),
    path('sales/', include('sales.urls')),
    path('followups/', include('followups.urls')),
    path('reports/', include('crm_reports.urls')),
    path('notifications/', include('notifications.urls')),
]