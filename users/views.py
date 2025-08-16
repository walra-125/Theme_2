from django.shortcuts import render
from .models import Users

def users_list(request):
    users = Users.objects.all()
    return render(request, 'users/users_list.html', {'users': users})
