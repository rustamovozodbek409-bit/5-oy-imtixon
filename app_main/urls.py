from django.urls import path

from . import views


urlpatterns = [
    path('', views.home_page),
    path('records', views.record_page),
]
