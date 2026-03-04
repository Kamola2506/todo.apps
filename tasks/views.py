from django.shortcuts import render
from .models import ToDo
def todo(request):
    posts = ToDo.objects.all()
    return render(request, 'ToDo.html', {'posts': posts})
# Create your views here.
