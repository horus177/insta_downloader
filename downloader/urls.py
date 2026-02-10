from . import views
from django.urls import path

app_name='downloader'
urlpatterns=[
    path('',views.download_reels,name='home')
]