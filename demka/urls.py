"""
URL configuration for demka project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from korki import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('registraciya/', views.registraciya_view, name='registraciya'),
    path('login/', views.login_view, name='login'),
    path('vyhod/', views.vyhod_view, name='vyhod'),

    path('', views.my_kabinet_view, name='my_kabinet'),
    path('sozdat_zayavky', views.sozdat_zayavky_view, name='sozdat_zayavky'),
    path('dobavit_otziv/<int:zayavka_id>/', views.dobavit_otziv_view, name='dobavit_otziv'),
    path('adminka/', views.adminka_view, name='adminka')
]
