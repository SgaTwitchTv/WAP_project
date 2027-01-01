"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
# Include delegates URL resolution to another URL configuration file, and this allows us to keep application-specific routes inside their respective applications.

# When someone requests an address such as:
# http://127.0.0.1:8000/media/yachts/natali.jpg
# Django's development server will look for the corresponding file inside our media directory.

urlpatterns = [path('admin/', admin.site.urls), path('', include('rentals.urls')),]

# We use if settings.DEBUG because Django's built-in media serving mechanism is intended for development. A production deployment would typically delegate file serving to a web server or dedicated storage service.

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT,)
