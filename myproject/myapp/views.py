from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.contrib.auth import authenticate, login, logout
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from .forms import TodoForm
from .models import Todo

# ---------------------- VIEWS ---------------------- #

@login_required
def home(request):
    return render(request, 'todos.html', {'page': 'home'})

def signupuser(request):
    if request.method == 'GET':
        return render(request, 'auth.html', {'page': 'signup', 'form': UserCreationForm()})
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(request.POST['username'], password=request.POST['password1'])
                user.save()
                login(request, user)
                return redirect('currenttodos')
            except IntegrityError:
                return render(request, 'auth.html', {'page': 'signup', 'form': UserCreationForm(), 'error': 'Username already exists'})
        else:
            return render(request, 'auth.html', {'page': 'signup', 'form': UserCreationForm(), 'error': 'Passwords do not match'})

def loginuser(request):
    if request.method == 'GET':
        return render(request, 'auth.html', {'page': 'login', 'form': AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user is None:
            return render(request, 'auth.html', {'page': 'login', 'form': AuthenticationForm(), 'error': 'Username or password incorrect'})
        else:
            login(request, user)
            return redirect('currenttodos')

@login_required
def logoutuser(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

@login_required
def currenttodos(request):
    todos = Todo.objects.filter(user=request.user, datecompleted__isnull=True)
    return render(request, 'todos.html', {'page': 'currenttodos', 'todos': todos})

@login_required
def completedtodos(request):
    todos = Todo.objects.filter(user=request.user, datecompleted__isnull=False).order_by('-datecompleted')
    return render(request, 'todos.html', {'page': 'completedtodos', 'todos': todos})

@login_required
def createtodo(request):
    if request.method == 'GET':
        return render(request, 'todos.html', {'page': 'createtodo', 'form': TodoForm()})
    else:
        try:
            form = TodoForm(request.POST)
            newtodo = form.save(commit=False)
            newtodo.user = request.user
            newtodo.save()
            return redirect('currenttodos')
        except ValueError:
            return render(request, 'todos.html', {'page': 'createtodo', 'form': TodoForm(), 'error': 'Invalid data, try again'})

@login_required
def viewtodo(request, todo_pk):
    todo = get_object_or_404(Todo, pk=todo_pk, user=request.user)
    if request.method == 'GET':
        form = TodoForm(instance=todo)
        return render(request, 'todos.html', {'page': 'viewtodo', 'todo': todo, 'form': form})
    else:
        try:
            form = TodoForm(request.POST, instance=todo)
            form.save()
            return redirect('currenttodos')
        except ValueError:
            return render(request, 'todos.html', {'page': 'viewtodo', 'todo': todo, 'form': form, 'error': 'Invalid data'})

@login_required
def completetodo(request, todo_pk):
    todo = get_object_or_404(Todo, pk=todo_pk, user=request.user)
    if request.method == 'POST':
        todo.datecompleted = timezone.now()
        todo.save()
        return redirect('currenttodos')

@login_required
def deletetodo(request, todo_pk):
    todo = get_object_or_404(Todo, pk=todo_pk, user=request.user)
    if request.method == 'POST':
        todo.delete()
        return redirect('currenttodos')