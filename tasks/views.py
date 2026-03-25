from django.shortcuts import render, redirect
from .models import Task

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import TaskSerializer


# UI VIEWS

def index(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        Task.objects.create(title=title)

    tasks = Task.objects.all()
    return render(request, 'tasks/index.html', {'tasks': tasks})


def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')


def toggle_task(request, id):
    if request.method == 'POST':
        task = Task.objects.get(id=id)
        task.completed = not task.completed
        task.save()
    return redirect('/')


def edit_task(request, id):
    task = Task.objects.get(id=id)

    if request.method == 'POST':
        new_title = request.POST.get('title')
        task.title = new_title
        task.save()

    return redirect('/')


# API VIEWS

@api_view(['GET', 'POST'])
def api_tasks(request):
    if request.method == 'GET':
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PUT', 'DELETE'])
def api_task_detail(request, id):
    try:
        task = Task.objects.get(id=id)
    except Task.DoesNotExist:
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'PUT':
        serializer = TaskSerializer(task, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        task.delete()
        return Response({"message": "Deleted"}, status=status.HTTP_204_NO_CONTENT)