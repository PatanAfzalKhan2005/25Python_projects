import json

def load_users(file):
    try:
        with open(file, "r") as f:
            return json.load(f)
    except:
        return {}

def save_users(file, data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)