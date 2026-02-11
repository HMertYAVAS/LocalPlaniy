"""Görev veri modeli"""

import json
import os
from constants import DATA_FILE


class TaskModel:
    @staticmethod
    def save(tasks):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks, f, ensure_ascii=False, indent=4)

    @staticmethod
    def load():
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    @staticmethod
    def create_task(title, category, status, date, description):
        return {
            "title": title,
            "category": category,
            "status": status,
            "date": date,
            "done": status == "Bitti",
            "description": description
        }