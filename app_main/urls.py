from django.urls import path

from . import views


urlpatterns = [
    path('', views.home_page),
    path('', views.record_page),
]
