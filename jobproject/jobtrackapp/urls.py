
from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_job, name='add_job'),

    path('list/', views.job_list, name='job_list'),

    path('edit/<int:pk>/', views.edit_job, name='edit_job'),

    path('delete/<int:pk>/', views.delete_job, name='delete_job'),

    path(
        'interview/<int:pk>/',
        views.add_interview,
        name='add_interview'
    ),
]
