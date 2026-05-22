import json, os, random, string
from datetime import datetime

RARITIES = ["Common", "Uncommon", "Rare", "Epic", "Legendary"]

class ArtifactManager:
    def __init__(self, filename="artifacts.json"):
        self.filename = filename
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                json.dump({"artifacts": [], "logs": []}, f)

    def _load(self):
        with open(self.filename, "r") as f:
            return json.load(f)

    def _save(self, data):
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def _generate_random(self):
        rarity = random.choice(RARITIES)
        power = random.randint(1, 100)
        artifact_id = ''.join(random.choices(string.digits, k=6))
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        return rarity, power, artifact_id, code

    def get_all_artifacts(self):
        return self._load()["artifacts"]

    def get_artifact(self, index):
        try:
            return self._load()["artifacts"][index]
        except IndexError:
            return None

    def create_artifact(self, name, description, origin, discovered_at):
        data = self._load()

        # 🔎 Duplicate check by name
        for art in data["artifacts"]:
            if art["name"].strip().lower() == name.strip().lower():
                data["logs"].append({
                    "action": f"Duplicate prevented: Artifact '{name}' already exists",
                    "timestamp": datetime.now().isoformat()
                })
                self._save(data)
                return False

        rarity, power, artifact_id, code = self._generate_random()
        artifact = {
            "id": artifact_id,
            "name": name,
            "description": description,
            "origin": origin,
            "discovered_at": discovered_at,
            "rarity": rarity,
            "power": power,
            "code": code,
        }
        data["artifacts"].append(artifact)
        data["logs"].append({
            "action": f"Created artifact {name} ({rarity}, Power {power})",
            "timestamp": datetime.now().isoformat()
        })
        self._save(data)
        return True

    def update_artifact(self, index, origin, discovered_at):
        data = self._load()
        try:
            artifact = data["artifacts"][index]
            artifact["origin"] = origin
            artifact["discovered_at"] = discovered_at
            data["logs"].append({
                "action": f"Updated artifact {artifact['name']} origin/date",
                "timestamp": datetime.now().isoformat()
            })
            self._save(data)
        except IndexError:
            pass

    def delete_artifact(self, index):
        data = self._load()
        try:
            artifact = data["artifacts"].pop(index)
            data["logs"].append({
                "action": f"Deleted artifact {artifact['name']}",
                "timestamp": datetime.now().isoformat()
            })
            self._save(data)
        except IndexError:
            pass

    def get_logs(self):
        return self._load()["logs"]
