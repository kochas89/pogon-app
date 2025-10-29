from django.shortcuts import render, get_object_or_404
from .models import Players, Stats

def home(request):
    return render(request, 'home.html')

def teamB(request):
    return render(request, 'teamB.html')

def u19(request):
    return render(request, 'u19.html')

def u17(request):
    return render(request, 'u17.html')

def u15(request):
    return render(request, 'u15.html')

def u14(request):
    return render(request, 'u14.html')

def players_list_bteam(request):
    players_bteam = Players.objects.filter(team="B").order_by('lastname').prefetch_related('stats')
    return render(request, 'teamB.html', {'players': players_bteam})

def player_profile (request, pk):
    player = get_object_or_404(Players, pk=pk)
    stats = Stats.objects.all().filter(player_id=pk)
    return render(request, 'player_profile.html', {'player': player, 'stats': stats})