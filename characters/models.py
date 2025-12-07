from django.db import models
from django.utils.translation import gettext as _


class Character(models.Model):
    class StatusChoices(models.TextChoices):
        ALIVE = "Alive", _("Alive")
        DEAD = "Dead", _("Dead")
        UNKNOWN = "unknown", _("Unknown")

    class GenderChoices(models.TextChoices):
        FEMALE = "Female", _("Female")
        MALE = "Male", _("Male")
        GENDERLESS = "Genderless", _("Genderless")
        UNKNOWN = "unknown", _("Unknown")

    api_id = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    status = models.CharField(
        max_length=100, choices=StatusChoices, default=StatusChoices.ALIVE
    )
    species = models.CharField(max_length=100)
    gender = models.CharField(
        max_length=11, choices=GenderChoices, default=GenderChoices.FEMALE
    )
    image = models.ImageField(upload_to="images/")

    def __str__(self):
        return self.name
