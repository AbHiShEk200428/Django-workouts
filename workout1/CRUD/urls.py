from django.urls import path,include
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('addrecord/', views.addrecord, name='addrecord'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('editrecord/<int:id>/', views.editrecord, name='editrecord'),
    path('students/', include('students.urls')),
]