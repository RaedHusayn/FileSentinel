
import hashlib
import json
from pathlib import Path


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def scan_folder(folder_path):
    results = {}
    folder = Path(folder_path)

    for file_path in folder.rglob("*"):
        if file_path.is_file():
            relative_path = str(file_path.relative_to(folder))
            results[relative_path] = calculate_hash(file_path)

    return results


def save_baseline(results):
    data_folder = Path("data")
    data_folder.mkdir(exist_ok=True)

    baseline_path = data_folder / "baseline.json"

    with open(baseline_path, "w") as file:
        json.dump(results, file, indent=4)


def load_baseline():
    baseline_path = Path("data/baseline.json")

    if not baseline_path.exists():
        return None

    with open(baseline_path, "r") as file:
        return json.load(file)


def compare_files(old_files, new_files):
    changes = {}

    for filename in old_files:
        if filename not in new_files:
            changes[filename] = "DELETED"

        elif old_files[filename] != new_files[filename]:
            changes[filename] = "MODIFIED"

        else:
            changes[filename] = "UNCHANGED"

    for filename in new_files:
        if filename not in old_files:
            changes[filename] = "ADDED"

    return changes
