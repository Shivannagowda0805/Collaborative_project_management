from django.urls import path

from . import views

app_name = 'tasks'

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('create/', views.task_create, name='task_create'),
    path('<int:task_id>/', views.task_detail, name='task_detail'),
    path('<int:task_id>/edit/', views.task_edit, name='task_edit'),
    path('<int:task_id>/delete/', views.task_delete, name='task_delete'),
    path('<int:task_id>/comment/add/', views.task_add_comment, name='task_add_comment'),
    path('<int:task_id>/attachment/upload/', views.task_upload_attachment, name='task_upload_attachment'),

    # Progress + completion proof
    path('<int:task_id>/progress/update/', views.task_update_status, name='task_update_status'),
    path('<int:task_id>/completion/upload/', views.task_upload_completion_proof, name='task_upload_completion_proof'),
]

