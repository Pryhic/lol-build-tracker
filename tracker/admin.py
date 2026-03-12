from django.contrib import admin
from .models import Champion, Item, CommonBuild, CustomBuild

admin.site.register(Champion)
admin.site.register(Item)
admin.site.register(CommonBuild)
admin.site.register(CustomBuild)