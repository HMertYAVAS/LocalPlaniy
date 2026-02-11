"""Kategori veri modeli"""

import json
import os
from constants import CAT_FILE, DEFAULT_CATEGORIES


class CategoryModel:
    @staticmethod
    def save(categories):
        with open(CAT_FILE, "w", encoding="utf-8") as f:
            json.dump(categories, f, ensure_ascii=False, indent=4)

    @staticmethod
    def load():
        if os.path.exists(CAT_FILE):
            try:
                with open(CAT_FILE, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    return loaded if loaded else DEFAULT_CATEGORIES
            except (json.JSONDecodeError, IOError):
                return DEFAULT_CATEGORIES
        return DEFAULT_CATEGORIES