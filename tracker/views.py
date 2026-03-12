from django.shortcuts import render, get_object_or_404, redirect
from .models import Champion, CommonBuild, CustomBuild
from .forms import CustomBuildForm


def home(request):
    return render(request, 'tracker/home.html')


def champion_list(request):
    champions = Champion.objects.all().order_by('name')
    return render(request, 'tracker/champion_list.html', {'champions': champions})


def champion_detail(request, champion_id):
    champion = get_object_or_404(Champion, id=champion_id)
    common_build = CommonBuild.objects.filter(champion=champion).first()

    return render(request, 'tracker/champion_detail.html', {
        'champion': champion,
        'common_build': common_build,
    })


def create_build(request):
    if request.method == 'POST':
        form = CustomBuildForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('saved_builds')
    else:
        form = CustomBuildForm()

    return render(request, 'tracker/create_build.html', {'form': form})


def saved_builds(request):
    builds = CustomBuild.objects.all().order_by('-created_at')
    return render(request, 'tracker/saved_builds.html', {'builds': builds})