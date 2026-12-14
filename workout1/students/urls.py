from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("addstudent/", views.addstudent, name="addstudent"),
    path("search/", views.search, name="search"),
    path("edit/<int:id>/", views.edit, name="edit"),
    path("editrecord/<int:id>/", views.editrecord, name="editrecord"),
    path("filter_students/", views.filter_students, name="filter_students"),
    path("delete/<int:id>/", views.delete_student, name="delete_student"),
]