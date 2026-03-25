from django.urls import path
from .views import index, delete_task, toggle_task, edit_task, api_tasks, api_task_detail

urlpatterns = [
    path('', index),

    # UI routes
    path('delete/<int:id>/', delete_task),
    path('toggle/<int:id>/', toggle_task),
    path('edit/<int:id>/', edit_task),

    # API routes
    path('api/tasks/', api_tasks),
    path('api/tasks/<int:id>/', api_task_detail),
]