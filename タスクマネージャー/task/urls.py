from django.urls import path
from . import views

urlpatterns = [
    path('', views.task_list, name='task_list'),
    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),
    path('undo/<int:task_id>/', views.undo_task, name='undo_task'),
    path('completed/', views.completed_task, name='completed_task'),
    path('trash/', views.trash_bin, name='trash_bin'),
    path('trash/restore/<int:task_id>/', views.restore_from_trash, name='restore_from_trash'),
    path('trash/delete/<int:task_id>/', views.delete_forever, name='delete_forever'),
    path('trash/move/<int:task_id>/', views.move_to_trash, name='move_to_trash'),
]
