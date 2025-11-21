from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q
from .models import Room, Message, UserStatus
from django.utils.text import slugify

def register_view(request):
    if request.user.is_authenticated:
        return redirect('chat_home')
    
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            UserStatus.objects.create(user=user)
            return redirect('chat_home')
    else:
        form = UserCreationForm()
    
    return render(request, 'chat/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('chat_home')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('chat_home')
    else:
        form = AuthenticationForm()
    
    return render(request, 'chat/login.html', {'form': form})

@login_required
def chat_home(request):
    # Get or create private rooms for this user
    user_rooms = Room.objects.filter(members=request.user)
    
    # Get all users except current user
    all_users = User.objects.exclude(id=request.user.id)
    
    # Get user statuses
    user_statuses = {status.user_id: status.is_online 
                     for status in UserStatus.objects.all()}
    
    context = {
        'rooms': user_rooms,
        'all_users': all_users,
        'user_statuses': user_statuses,
    }
    
    return render(request, 'chat/chat.html', context)

@login_required
def get_or_create_private_room(request, user_id):
    """Get or create a private chat room between two users"""
    other_user = get_object_or_404(User, id=user_id)
    
    # Check if room already exists
    room = Room.objects.filter(
        is_group=False,
        members=request.user
    ).filter(
        members=other_user
    ).first()
    
    if not room:
        # Create new private room
        room_name = f"chat_{min(request.user.id, other_user.id)}_{max(request.user.id, other_user.id)}"
        room = Room.objects.create(
            name=room_name,
            slug=slugify(room_name),
            is_group=False,
            created_by=request.user
        )
        room.members.add(request.user, other_user)
    
    return redirect('chat_room', room_slug=room.slug)

@login_required
def chat_room(request, room_slug):
    room = get_object_or_404(Room, slug=room_slug)
    
    # Verify user is member
    if request.user not in room.members.all():
        return redirect('chat_home')
    
    # Get messages
    messages = room.messages.all().select_related('sender')
    
    # Get all users except current user
    all_users = User.objects.exclude(id=request.user.id)
    
    # Get user rooms
    user_rooms = Room.objects.filter(members=request.user)
    
    # Get user statuses
    user_statuses = {status.user_id: status.is_online 
                     for status in UserStatus.objects.all()}
    
    context = {
        'room': room,
        'messages': messages,
        'rooms': user_rooms,
        'all_users': all_users,
        'user_statuses': user_statuses,
    }
    
    return render(request, 'chat/chat.html', context)

@login_required
def create_group(request):
    if request.method == 'POST':
        group_name = request.POST.get('group_name')
        member_ids = request.POST.getlist('members')
        
        if group_name:
            room = Room.objects.create(
                name=group_name,
                slug=slugify(group_name),
                is_group=True,
                created_by=request.user
            )
            room.members.add(request.user)
            
            for user_id in member_ids:
                user = User.objects.get(id=user_id)
                room.members.add(user)
            
            return redirect('chat_room', room_slug=room.slug)
    
    return redirect('chat_home')