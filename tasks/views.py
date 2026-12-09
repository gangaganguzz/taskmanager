from django.shortcuts import render
from .forms import TaskForm


def home(request):
    return render(request, 'home.html')


def create_task(request):
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            cleaned_title = form.cleaned_data['title']

            return render(request, 'create_task.html', {
                'form': form,
                'success': f'Task "{cleaned_title}" submitted successfully!'
            })

    return render(request, 'create_task.html', {'form': form})