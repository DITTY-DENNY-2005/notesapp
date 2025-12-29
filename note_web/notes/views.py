from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password, check_password

from .models import Note


# ---------------- LANDING PAGE ----------------
def landing_page(request):
    user_type = request.GET.get('type', 'personal')

    captions = {
        'student': {
            'title': 'Meet Lofty Notes and Ace Your Exams',
            'subtitle': 'Be better prepared for your exams and score higher'
        },
        'teacher': {
            'title': 'A Dedicated Space for Teachers',
            'subtitle': 'Monitor student progress and organize academic workflows'
        },
        'personal': {
            'title': 'LOFTY NOTES ',
            'subtitle': 'Remember everything and tackle any project with your notes, tasks, and schedule all in one place.'
        }
    }

    context = captions.get(user_type, captions['personal'])
    return render(request, 'notes/landing.html', context)


# ---------------- AUTHENTICATION ----------------
def login_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/notes/')
        else:
            error = 'Invalid username or password'

    return render(request, 'notes/login.html', {'error': error})


def register_view(request):
    error = ''

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            error = 'Username already exists'
        else:
            User.objects.create_user(username=username, password=password)
            return redirect('/login/')

    return render(request, 'notes/register.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('/')


# ---------------- NOTES ----------------

@login_required
def note_list(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, "notes/note_list.html", {"notes": notes})



@login_required
def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
       # description = request.POST.get('description')
        content = request.POST.get('content')
        password = request.POST.get('password')

        note = Note(
            user=request.user,
            title=title,
          #  description=description,
            content=content
        )

        if password:
            note.is_locked = True
            note.password = make_password(password)

        note.save()
        return redirect('note_list')

    return render(request, 'notes/add_note.html')


@login_required
def view_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)

    if note.is_locked:
        unlocked = request.session.get(f"unlocked_note_{note.id}")
        if not unlocked:
            return redirect("unlock_note", note_id=note.id)

    return render(request, "notes/view_note.html", {"note": note})

@login_required
def unlock_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)

    if request.method == "POST":
        password = request.POST.get("password")

        if check_password(password, note.password):
            request.session[f"unlocked_note_{note.id}"] = True
            return redirect("view_note", note_id=note.id)
        else:
            return render(request, "notes/unlock_note.html", {
                "note": note,
                "error": "Incorrect password"
            })

    return render(request, "notes/unlock_note.html", {"note": note})