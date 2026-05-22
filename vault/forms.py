from django import forms
from .models import Artifact

class ArtifactForm(forms.ModelForm):
    class Meta:
        model = Artifact
        fields = ["name", "description", "origin", "discovered_at", "power", "code"]
