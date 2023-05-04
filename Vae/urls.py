"""StudentsParttimeJobs URL Configuration

The `urlpatterns` list routes URLs to view_class. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function view_class
    1. Add an import:  from my_app import view_class
    2. Add a URL to urlpatterns:  path('', view_class.home, name='home')
Class-based view_class
    1. Add an import:  from other_app.view_class import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.contrib import admin
from django.urls import path, include, re_path
from django.views.static import serve
from rest_framework import routers

urlpatterns = [
    path('admin/', admin.site.urls),
    path('/old/', include('accounts.urls')),
    path('', include('Vae.urls')),
    re_path(r'media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),

]
