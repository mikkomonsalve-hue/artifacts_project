import uuid
import random
import string
from django.db import models
from django.contrib.auth.models import User

# --- Random generators ---
def random_power():
    return random.randint(1, 100)

def random_code(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def random_rarity():
    return random.choice(["Common", "Uncommon", "Rare", "Epic", "Legendary"])

# --- Artifact model ---
class Artifact(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    origin = models.CharField(max_length=100, blank=True)
    discovered_at = models.DateField(null=True, blank=True)
    power = models.IntegerField(default=random_power)   # auto random
    code = models.CharField(max_length=6, default=random_code, unique=True)
    rarity = models.CharField(max_length=20, default=random_rarity)

    def __str__(self):
        return f"{self.name} ({self.rarity})"

# --- ActivityLog model ---
class ActivityLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)
    artifact = models.ForeignKey(Artifact, on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.action} at {self.timestamp}"
