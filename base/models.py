from django.db import models

class Players (models.Model):
    name = models.CharField(max_length=100)
    lastname = models.CharField(max_length=100)
    birth_date = models.IntegerField(null=True, blank=True)
    team = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} {self.lastname}"
    

class Stats (models.Model):
    player_id = models.ForeignKey(Players, on_delete=models.CASCADE, related_name='stats')
    minutes = models.IntegerField(null=True, blank=True)
    goals = models.IntegerField(null=True, blank=True)
    assists = models.IntegerField(null=True, blank=True)
    key_passes = models.IntegerField(null=True, blank=True)
    key_packing = models.IntegerField(null=True, blank=True)
    key_behind = models.IntegerField(null=True, blank=True)
    dribbles = models.IntegerField(null=True, blank=True)
    dribbles_won = models.IntegerField(null=True, blank=True)
    shots = models.IntegerField(null=True, blank=True)
    drive_the_ball = models.IntegerField(null=True, blank=True)
    block_shots = models.IntegerField(null=True, blank=True)
    block_crosses = models.IntegerField(null=True, blank=True)
    ball_regain = models.IntegerField(null=True, blank=True)
    active_pressing = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"Stats for {self.player_id.name} {self.player_id.lastname}"


