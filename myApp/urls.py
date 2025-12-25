from django.contrib import admin
from django.urls import path
from myApp.views import *

urlpatterns = [
    
    path('', studentPage, name='student'),
    path('teacher', teacherPage, name='teacher'),
]
