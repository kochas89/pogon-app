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
    latest_stat = Stats.objects.filter(player_id=pk).order_by('-id').first()
    players = Players.objects.all().order_by('lastname', 'name')
    radar_data = {
        'minutes': latest_stat.minutes,
        'goals': latest_stat.goals,
        'assists': latest_stat.assists,
        'key_passes': latest_stat.key_passes,
        'key_packing': latest_stat.key_packing,
        'key_behind': latest_stat.key_behind,
        'dribbles': latest_stat.dribbles,
        'dribbles_won': latest_stat.dribbles_won,
        'shots': latest_stat.shots,
        'drive_the_ball': latest_stat.drive_the_ball,
        'block_shots': latest_stat.block_shots,
        'block_crosses': latest_stat.block_crosses,
        'ball_regain': latest_stat.ball_regain,
        'active_pressing': latest_stat.active_pressing,
    }

    return render(
        request,
        'player_profile.html',
        {
            'player': player,
            'players': players,
            'stats': stats,
            'radar_data': radar_data,
            'latest_stat': latest_stat,
        },
    )
