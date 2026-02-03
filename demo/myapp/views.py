from django.shortcuts import render, HttpResponse
from .models import TaskItem
# Create your views here.
def home(request):
    return render(request, "base.html")

def tasks(request):
    items = TaskItem.objects.all()
    return render(request, "task.html", {"tasks": items})