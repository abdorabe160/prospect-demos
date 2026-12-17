# -*- coding: utf-8 -*-
"""Shared, language-independent facts about Levant Frozen."""

from importlib import import_module

LANGS = ["en", "ar", "ru"]

SITE_URL = "https://www.levantfrozen.com"   # canonical base, change here when the site moves
SITE_NAME = "Levant Frozen"

PHONE_DISPLAY = "+20 100 054 0959"
PHONE_TEL = "+201000540959"
WHATSAPP = "https://wa.me/201000540959"
EMAIL = "info@levantfrozen.com"
MWASEM_URL = "https://www.levantmwasem.com/"
ADDRESS = {
    "en": "Second Industrial Zone, Al Salhia Al Gedida, Al Sharkia, Egypt",
    "ar": "المنطقة الصناعية الثانية، الصالحية الجديدة، الشرقية، مصر",
    "ru": "Вторая промышленная зона, Эс-Салихия-эль-Гедида, Эш-Шаркия, Египет",
}

# slug, image basename, category, names
PRODUCTS = [
    ("okra", "okra-fresh", "veg", {"en": "Okra", "ar": "بامية", "ru": "Бамия"}),
    ("mango", "mango", "fruit", {"en": "Mango", "ar": "مانجو", "ru": "Манго"}),
    ("peas", "peas-frozen-bag", "veg", {"en": "Green peas", "ar": "بازلاء", "ru": "Зелёный горошек"}),
    ("molokhia", "molokhia-leaves", "veg", {"en": "Molokhia", "ar": "ملوخية", "ru": "Молокия"}),
    ("beans", "green-beans", "veg", {"en": "Green beans", "ar": "فاصوليا خضراء", "ru": "Зелёная фасоль"}),
    ("peas-carrots", "peas-carrots", "veg", {"en": "Peas & carrots", "ar": "بازلاء وجزر", "ru": "Горошек с морковью"}),
    ("cauliflower", "cauliflower", "veg", {"en": "Cauliflower", "ar": "قرنبيط", "ru": "Цветная капуста"}),
    ("artichoke", "artichoke", "veg", {"en": "Artichoke", "ar": "أرضي شوكي", "ru": "Артишок"}),
    ("mixed", "hero-frozen-mix", "veg", {"en": "Mixed vegetables", "ar": "خضار مشكلة", "ru": "Овощная смесь"}),
    ("strawberry", "strawberry-frozen", "fruit", {"en": "Strawberry", "ar": "فراولة", "ru": "Клубника"}),
]
FEATURED = {"okra", "mango"}

LANG_LABEL = {"en": "English", "ar": "العربية", "ru": "Русский"}
LANG_SHORT = {"en": "EN", "ar": "AR", "ru": "RU"}
# path of each language from site root
LANG_PATH = {"en": "", "ar": "ar/", "ru": "ru/"}


def load(lang):
    return import_module(f"content.{lang}").DATA
