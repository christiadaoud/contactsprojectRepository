from django.contrib import admin
from django.urls import path
from contactlist import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('add/', views.add_contact, name='contact_create'),
    path('update/<int:id>/', views.update_contact, name='contact_update'),
    path('delete/<int:id>/', views.delete_contact, name='contact_delete'),
]

