"""Uygulama sabitleri"""

APP_ID = "com.mert.planlayici"
APP_TITLE = "Ubuntu Planlayıcı"
DEFAULT_SIZE = (1200, 800)

DATA_FILE = "advanced_tasks.json"
CAT_FILE = "categories.json"

DEFAULT_CATEGORIES = ["İş", "Kişisel", "Alışveriş", "Eğitim"]

STATUS_COLORS = {
    "Başlamadı": "#9ca3af",
    "Yapılıyor": "#3b82f6",
    "Bitti": "#22c55e",
    "İptal": "#ef4444"
}

STATUS_ICONS = {
    "Başlamadı": "radio-symbolic",
    "Yapılıyor": "timer-symbolic",
    "Bitti": "emblem-ok-symbolic",
    "İptal": "window-close-symbolic"
}

STATUSES = ["Başlamadı", "Yapılıyor", "Bitti", "İptal"]