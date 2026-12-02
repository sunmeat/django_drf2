from django.core.management.base import BaseCommand
from django.db import transaction
from api.models import Track, Album, Artist, Genre


class Command(BaseCommand):
    help = "Очищення музичної бази даних"

    @transaction.atomic
    def handle(self, *args, **kwargs):

        Track.objects.all().delete()
        Album.objects.all().delete()
        Artist.objects.all().delete()
        Genre.objects.all().delete()

        self.stdout.write(
            self.style.SUCCESS("Базу даних очищено!")
        )
