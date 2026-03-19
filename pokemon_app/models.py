from django.db import models

class Pokemon(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    height = models.IntegerField()
    weight = models.IntegerField()
    image = models.URLField()
    abilities = models.TextField(default="")
    moves = models.TextField(default="")
    hp = models.IntegerField(default=0)
    attack = models.IntegerField(default=0)
    defense = models.IntegerField(default=0)

    def __str__(self):
        return self.name
