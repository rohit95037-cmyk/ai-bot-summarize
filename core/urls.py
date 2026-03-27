from django.contrib import admin
from django.urls import path
from summarizer.views import home # Import your view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'), # This makes it the landing page
]