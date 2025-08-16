from django.shortcuts import render

from .models import Worktables


def worktables_list(request):
    worktables = Worktables.objects.all()
    return render(request, 'worktables/worktables_list.html', {'worktables': worktables})