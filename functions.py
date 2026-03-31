import json

FILE_NAME = "data.json"

def load_data():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except:
        return []

def save_data(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f)

def add_item(data, item):
    data.append(item)
    save_data(data)

def remove_item(data, index):
    if 0 <= index < len(data):
        item = data.pop(index)
        save_data(data)
        return item
    return None