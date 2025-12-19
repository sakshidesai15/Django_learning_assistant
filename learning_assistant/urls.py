from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('advita/', admin.site.urls),
    path('', include('learning.urls')),  # This should point to learning.urls, not learning.api_urls
]