from django.db import models


class Champion(models.Model):
    riot_id = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=100)
    image_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Item(models.Model):
    riot_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    image_name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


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