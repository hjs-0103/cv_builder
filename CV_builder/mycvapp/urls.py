from django.contrib import admin
from django.urls import include, path
from . import views



urlpatterns = [
    path('admin/', admin.site.urls),
    path('form',views.form, name='accept'),
    path('resume/<int:id>/', views.resume, name='resume'),
    path('', views.dashboard, name='dashboard'),
    path('download_resume/<int:id>/', views.download_resume, name='download_resume'),
    path('delete_profile/<int:id>/',views.delete_profile,name='delete_profile'),
    path('edit/<int:id>/',views.edit_profile,name='edit_profile')
]