from django.db.utils import OperationalError, ProgrammingError

from .models import Players


def players_list(request):
    """
    Expose a sorted list of players for UI components such as the navbar search.
    The try/except prevents errors during migration or when the table is missing.
    """
    try:
        players = Players.objects.all().order_by('lastname', 'name')
    except (OperationalError, ProgrammingError):
        players = Players.objects.none()

    return {'all_players': players}
