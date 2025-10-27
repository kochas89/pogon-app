from django.contrib import admin
from .models import Players, Stats
from import_export.admin import ImportExportModelAdmin

@admin.register(Players)
class PlayersAdmin(ImportExportModelAdmin):
    pass

@admin.register(Stats)
class StatsAdmin(ImportExportModelAdmin):
    pass