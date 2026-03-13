from django.shortcuts import render, get_object_or_404, redirect
from .models import Champion, CommonBuild, CustomBuild
from .forms import CustomBuildForm

"""
This has the logic behind each webpage

-home: displays the homepage
-champion_list: shows all champions in a gallery
-champion_detail: shows a specific champion and its common build
-create_build: allows users to create their own custom build
-saved_builds: displays all custom builds saved by users
"""

def home(request):
    return render(request, 'tracker/home.html')

#orders all champions alphabetically, and displays a picture + link
def champion_list(request):
    champions = Champion.objects.all().order_by('name')
    return render(request, 'tracker/champion_list.html', {'champions': champions})

#a page showing a champions common and saved builds
def champion_detail(request, champion_id):
    champion = get_object_or_404(Champion, id=champion_id)
    common_build = CommonBuild.objects.filter(champion=champion).first()

    return render(request, 'tracker/champion_detail.html', {
        'champion': champion,
        'common_build': common_build,
    })

#menu allowing the creation of builds for characters
def create_build(request):
    if request.method == 'POST':
        form = CustomBuildForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('saved_builds')
    else:
        form = CustomBuildForm()

    return render(request, 'tracker/create_build.html', {'form': form})

#manu showing builds you have made for ANY character
def saved_builds(request):
    builds = CustomBuild.objects.all().order_by('-created_at')
    return render(request, 'tracker/saved_builds.html', {'builds': builds})

#allows deletion of a build
def delete_build(request, build_id):
    build = get_object_or_404(CustomBuild, id=build_id)
    build.delete()
    return redirect('saved_builds')