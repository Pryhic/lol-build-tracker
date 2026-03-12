from django import forms
from .models import CustomBuild, Champion, Item


class CustomBuildForm(forms.ModelForm):
    class Meta:
        model = CustomBuild
        fields = ['build_name', 'champion', 'item1', 'item2', 'item3', 'item4', 'item5', 'item6']

    champion = forms.ModelChoiceField(queryset=Champion.objects.all().order_by('name'))
    item1 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))
    item2 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))
    item3 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))
    item4 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))
    item5 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))
    item6 = forms.ModelChoiceField(queryset=Item.objects.all().order_by('name'))