from django.core.management.base import BaseCommand
from tracker.models import Champion, Item
import requests

"""
This file makes a command used to import League of Legends champion and item data from Riot's Data Dragon service.

This command downloads the latest patch version for the game, as well as champ and item info.

The data is then inserted into the database tables defined in models.py .

The command need to be run:
    python manage.py seed_data
"""

class Command(BaseCommand):
    help = "Import champions and items from Riot Data Dragon"

    def handle(self, *args, **kwargs):
        #retireve game vers -> download champ+item info -> clear records, and replace with new
        version_url = "https://ddragon.leagueoflegends.com/api/versions.json"
        versions = requests.get(version_url).json()
        latest_version = versions[0]

        #make urls for the champs and items
        champion_url = f"https://ddragon.leagueoflegends.com/cdn/{latest_version}/data/en_US/champion.json"
        item_url = f"https://ddragon.leagueoflegends.com/cdn/{latest_version}/data/en_US/item.json"
        #get the data from datadragon
        champion_data = requests.get(champion_url).json()["data"]
        item_data = requests.get(item_url).json()["data"]
        #clear current records
        Champion.objects.all().delete()
        Item.objects.all().delete()
        #make new records
        for champ_key, champ_info in champion_data.items():
            Champion.objects.create(
                riot_id=champ_info["id"],
                name=champ_info["name"],
                image_name=champ_info["image"]["full"]
            )

        for item_id, item_info in item_data.items():
            Item.objects.create(
                riot_id=item_id,
                name=item_info["name"],
                image_name=item_info["image"]["full"]
            )
        #confirmation stuff for the terminal
        self.stdout.write(self.style.SUCCESS(f"Imported {Champion.objects.count()} champions"))
        self.stdout.write(self.style.SUCCESS(f"Imported {Item.objects.count()} items"))
        self.stdout.write(self.style.SUCCESS(f"Data Dragon version used: {latest_version}"))