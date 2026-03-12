from django.core.management.base import BaseCommand
from tracker.models import Champion, Item
import requests


class Command(BaseCommand):
    help = "Import champions and items from Riot Data Dragon"

    def handle(self, *args, **kwargs):
        version_url = "https://ddragon.leagueoflegends.com/api/versions.json"
        versions = requests.get(version_url).json()
        latest_version = versions[0]

        champion_url = f"https://ddragon.leagueoflegends.com/cdn/{latest_version}/data/en_US/champion.json"
        item_url = f"https://ddragon.leagueoflegends.com/cdn/{latest_version}/data/en_US/item.json"

        champion_data = requests.get(champion_url).json()["data"]
        item_data = requests.get(item_url).json()["data"]

        Champion.objects.all().delete()
        Item.objects.all().delete()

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

        self.stdout.write(self.style.SUCCESS(f"Imported {Champion.objects.count()} champions"))
        self.stdout.write(self.style.SUCCESS(f"Imported {Item.objects.count()} items"))
        self.stdout.write(self.style.SUCCESS(f"Data Dragon version used: {latest_version}"))