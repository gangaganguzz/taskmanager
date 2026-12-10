
from django.shortcuts import render, redirect
from .forms import TaskForm


def home(request):
    return render(request, 'home.html')


def create_task(request):
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = {
                'title': form.cleaned_data['title'],
                'description': form.cleaned_data['description'],
                'is_completed': False
            }

            tasks = request.session.get('tasks', [])
            tasks.append(task)

            request.session['tasks'] = tasks

            return redirect('task_list')

    return render(request, 'create_task.html', {'form': form})


def task_list(request):
    tasks = request.session.get('tasks', [])

    return render(request, 'task_list.html', {
        'tasks': tasks
    })


def complete_task(request, task_index):
    if request.method == 'POST':
        tasks = request.session.get('tasks', [])

        if 0 <= task_index < len(tasks):
            current_status = tasks[task_index]['is_completed']
            tasks[task_index]['is_completed'] = not current_status

        request.session['tasks'] = tasks

    return redirect('task_list')


def edit_task(request, task_index):
    tasks = request.session.get('tasks', [])

    if 0 <= task_index < len(tasks):
        task = tasks[task_index]

        form = TaskForm(initial={
            'title': task['title'],
            'description': task['description']
        })

        if request.method == 'POST':
            form = TaskForm(request.POST)

            if form.is_valid():
                task['title'] = form.cleaned_data['title']
                task['description'] = form.cleaned_data['description']

                request.session['tasks'] = tasks

                return redirect('task_list')

        return render(request, 'edit_task.html', {
            'form': form,
            'task': task
        })

    return redirect('task_list')


def delete_task(request, task_index):
    if request.method == 'POST':
        tasks = request.session.get('tasks', [])

        if 0 <= task_index < len(tasks):
            tasks.pop(task_index)

        request.session['tasks'] = tasks

    return redirect('task_list')
