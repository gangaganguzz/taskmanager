from django.shortcuts import render
from .forms import TaskForm


def home(request):
    return render(request, 'home.html')


def create_task(request):
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            return render(request, 'create_task.html', {
                'form': form,
                'success': 'Task form submitted successfully!'
            })

    return render(request, 'create_task.html', {'form': form})