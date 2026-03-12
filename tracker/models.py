from django.db import models
#Grabbed from the "Riot Data Dragon" static data service and implemented them into my models, saved me TONS of time of integrating champion names/icons/items.
"""
This file has the database structure 

Each class in this file represents a database table that Django will
create in SQLite.

Tables here:
-Champion: stores information about League champions
-Item: stores information about League items
-CommonBuild: stores a default build for each champion
-CustomBuild: stores builds created by users
"""
#stores information about the champion (ID via riot, name of champion, image of champion
class Champion(models.Model):
    riot_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    image_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

#stores similar information as a champion (ID, name, image) but for items
class Item(models.Model):
    riot_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    image_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

#Currently, empty and null, requires my manual documentation of builds in the admin page.
#Saves any combination of 6 items to a character, then outputs it on the character page.
class CommonBuild(models.Model):
    champion = models.OneToOneField(Champion, on_delete=models.CASCADE)
    item1 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item1')
    item2 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item2')
    item3 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item3')
    item4 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item4')
    item5 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item5')
    item6 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='common_item6')

    def __str__(self):
        return f"Common Build - {self.champion.name}"

#Allows the user to create their own personal builds for a character, and have them appear in a saved tab.
class CustomBuild(models.Model):
    build_name = models.CharField(max_length=100)
    champion = models.ForeignKey(Champion, on_delete=models.CASCADE)
    item1 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item1')
    item2 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item2')
    item3 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item3')
    item4 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item4')
    item5 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item5')
    item6 = models.ForeignKey(Item, on_delete=models.SET_NULL, null=True, related_name='custom_item6')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.build_name} - {self.champion.name}"