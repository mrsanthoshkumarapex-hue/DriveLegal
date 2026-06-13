import json
import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA_PATH = os.path.join(BASE_DIR, "data")

def calculate_challan(violations):

    file_path = os.path.join(DATA_PATH, "challans.json")

    with open(file_path, "r", encoding="utf-8") as file:
        challans = json.load(file)

    total_fine = 0
    details = []

    for violation in violations:

        if violation in challans:

            fine = challans[violation]["fine"]
            section = challans[violation]["section"]

            total_fine += fine

            details.append({
                "Violation": violation,
                "Fine": fine,
                "Section": section
            })

    return total_fine, details