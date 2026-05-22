import json, os

class ArtifactManager:
    def __init__(self, filepath="artifacts.json"):
        self.filepath = filepath
        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump([], f)

    def load_artifacts(self):
        try:
            with open(self.filepath, "r") as f:
                data = f.read().strip()
                if not data:
                    return []
                return json.loads(data)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def get_all_artifacts(self):
        return self.load_artifacts()

    def save_artifact(self, artifact):
        artifacts = self.load_artifacts()
        artifacts.append(artifact)
        with open(self.filepath, "w") as f:
            json.dump(artifacts, f, indent=4)

    def create_artifact(self, artifact):
        self.save_artifact(artifact)
