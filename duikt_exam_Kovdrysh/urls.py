"""
URL configuration for duikt_exam_Kovdrysh project.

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
from django.contrib import admin
from django.urls import path
from duikt_task_Kovdrysh.views import install_demo_data, cars_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('install/', install_demo_data),
    path('duikt_page_Kovdrysh/', cars_page),
]
