"""
URL configuration for Learning_Site project.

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

from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('courses/', views.courses_list, name='courses_list'),
    path('courses/create/', views.course_create, name='course_create'),
    path('courses/edit/<int:id>/', views.course_edit, name='course_edit'),
    path('courses/delete/<int:id>/', views.course_delete, name='course_delete'),
    path('courses/add/', views.course_create, name='course_add'),
    path('courses/<int:id>/', views.course_detail, name='course_detail'),
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/create/', views.trainer_create, name='trainer_create'),
    path('trainers/edit/<int:id>/', views.trainer_edit, name='trainer_edit'),
    path('trainers/delete/<int:id>/', views.trainer_delete, name='trainer_delete'),
    path('trainers/add/', views.trainer_create, name='trainer_add'),
    path('trainers/<int:id>/', views.trainer_detail, name='trainer_detail'),
    path('announcements/', views.announcement_list, name='announcement_list'),
    path('announcements/create/', views.announcement_create, name='announcement_create'),
     path('announcements/edit/<int:id>/', views.announcement_edit, name='announcement_edit'),
    path('announcements/delete/<int:id>/', views.announcement_delete, name='announcement_delete'),
    path('announcements/add/', views.announcement_create, name='announcement_add'),
    path('announcements/<int:id>/', views.announcement_detail, name='announcement_detail'),
]
