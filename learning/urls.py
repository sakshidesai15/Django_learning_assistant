from django.urls import path, include
from . import views

urlpatterns = [
    # Dashboard views (HTML pages)
    path('', views.dashboard_view, name='home'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('subjects/', views.subjects_view, name='subjects'),
    path('topics/', views.topics_view, name='topics'),
    path('resources/', views.resources_view, name='resources'),
    
    # API endpoints
    path('api/', include('learning.api_urls')),
]