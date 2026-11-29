# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Lennox Matzerath (GamingonTour1)

"""Built-in recipe catalog for Smart Meal Planner.

The catalog is generated from curated meal families, proteins and flavour profiles.
It is intentionally stored as structured recipe data so the integration remains useful
without any external service or API key.
"""
from __future__ import annotations

from typing import Any


PROTEINS: list[dict[str, Any]] = [
    {"key": "chicken", "name": "Hähnchen", "ingredient": "Hähnchenbrust", "tag": "meat"},
    {"key": "turkey", "name": "Pute", "ingredient": "Putenbrust", "tag": "meat"},
    {"key": "beef", "name": "Rind", "ingredient": "Rindergeschnetzeltes", "tag": "meat"},
    {"key": "mince", "name": "Hackfleisch", "ingredient": "Rinderhackfleisch", "tag": "meat"},
    {"key": "pork", "name": "Schweinefilet", "ingredient": "Schweinefilet", "tag": "meat"},
    {"key": "salmon", "name": "Lachs", "ingredient": "Lachsfilet", "tag": "fish"},
    {"key": "cod", "name": "Kabeljau", "ingredient": "Kabeljaufilet", "tag": "fish"},
    {"key": "shrimp", "name": "Garnelen", "ingredient": "Garnelen", "tag": "fish"},
    {"key": "tofu", "name": "Tofu", "ingredient": "Naturtofu", "tag": "vegetarian"},
    {"key": "chickpea", "name": "Kichererbsen", "ingredient": "Kichererbsen", "tag": "vegetarian"},
    {"key": "lentil", "name": "Linsen", "ingredient": "Linsen", "tag": "vegetarian"},
    {"key": "feta", "name": "Feta", "ingredient": "Feta", "tag": "vegetarian"},
    {"key": "halloumi", "name": "Halloumi", "ingredient": "Halloumi", "tag": "vegetarian"},
    {"key": "egg", "name": "Ei", "ingredient": "Eier", "tag": "vegetarian"},
]


FLAVOURS: list[dict[str, Any]] = [
    {
        "key": "tomato_herb",
        "name": "Tomate & Kräuter",
        "ingredients": ["Dosentomaten", "Zwiebeln", "Knoblauch", "italienische Kräuter"],
        "finish": "Mit Tomaten und Kräutern abschmecken und kurz einkochen lassen.",
        "special": False,
    },
    {
        "key": "paprika_cream",
        "name": "Paprika-Creme",
        "ingredients": ["Paprika", "Zwiebeln", "Sahne oder Kochcreme", "Paprikapulver"],
        "finish": "Paprika anschwitzen, mit Kochcreme ablöschen und cremig einkochen.",
        "special": False,
    },
    {
        "key": "lemon_garlic",
        "name": "Zitrone & Knoblauch",
        "ingredients": ["Zitrone", "Knoblauch", "Olivenöl", "Petersilie"],
        "finish": "Mit Zitronensaft, Knoblauch und Petersilie frisch abschmecken.",
        "special": False,
    },
    {
        "key": "honey_mustard",
        "name": "Honig-Senf",
        "ingredients": ["Senf", "Honig", "Zwiebeln", "Brühe"],
        "finish": "Senf, Honig und etwas Brühe verrühren und kurz glasieren lassen.",
        "special": False,
    },
    {
        "key": "teriyaki",
        "name": "Teriyaki & Sesam",
        "ingredients": ["Sojasoße", "Honig", "Sesam", "Frühlingszwiebeln"],
        "finish": "Mit Sojasoße und Honig glasieren, anschließend Sesam darübergeben.",
        "special": True,
    },
    {
        "key": "curry_coconut",
        "name": "Curry & Kokos",
        "ingredients": ["Kokosmilch", "Currypulver", "Zwiebeln", "Limette"],
        "finish": "Kokosmilch und Curry zugeben und bis zur gewünschten Konsistenz köcheln.",
        "special": True,
    },
    {
        "key": "pesto",
        "name": "Pesto",
        "ingredients": ["Pesto", "Cherrytomaten", "Parmesan", "Olivenöl"],
        "finish": "Pesto erst zum Schluss unterheben und mit Parmesan servieren.",
        "special": False,
    },
    {
        "key": "mediterranean",
        "name": "Mediterran",
        "ingredients": ["Zucchini", "Paprika", "Cherrytomaten", "Olivenöl", "Kräuter"],
        "finish": "Das Gemüse bissfest garen und kräftig mit mediterranen Kräutern würzen.",
        "special": False,
    },
    {
        "key": "mushroom_cream",
        "name": "Pilz-Rahm",
        "ingredients": ["Champignons", "Zwiebeln", "Sahne oder Kochcreme", "Brühe"],
        "finish": "Pilze kräftig anbraten, mit Brühe und Kochcreme ablöschen und einkochen.",
        "special": False,
    },
    {
        "key": "chili_lime",
        "name": "Chili & Limette",
        "ingredients": ["Limette", "Chili", "Paprika", "Frühlingszwiebeln"],
        "finish": "Mit Limettensaft und Chili abschmecken und mit Frühlingszwiebeln servieren.",
        "special": True,
    },
]


FAMILIES: list[dict[str, Any]] = [
    {
        "key": "pasta",
        "label": "Pasta",
        "title": "{protein}-Pasta – {flavour}",
        "base": ["Nudeln"],
        "tags": ["pasta"],
        "minutes": 30,
        "steps": [
            "Nudeln in Salzwasser al dente kochen und etwas Kochwasser auffangen.",
            "{protein_ingredient} vorbereiten, würzen und in einer großen Pfanne garen.",
            "Die Zutaten für {flavour} in die Pfanne geben. {finish}",
            "Nudeln unterheben, bei Bedarf mit etwas Kochwasser binden und direkt servieren.",
        ],
    },
    {
        "key": "rice_pan",
        "label": "Reispfanne",
        "title": "{protein}-Reispfanne – {flavour}",
        "base": ["Reis", "Gemüse nach Wahl"],
        "tags": ["rice"],
        "minutes": 35,
        "steps": [
            "Reis nach Packungsangabe garen.",
            "{protein_ingredient} und Gemüse in einer großen Pfanne anbraten.",
            "Die Komponenten für {flavour} zufügen. {finish}",
            "Reis unterheben, kurz durchschwenken und abschmecken.",
        ],
    },
    {
        "key": "potato_pan",
        "label": "Kartoffelpfanne",
        "title": "Kartoffelpfanne mit {protein} – {flavour}",
        "base": ["Kartoffeln", "Zwiebeln"],
        "tags": ["potatoes"],
        "minutes": 40,
        "steps": [
            "Kartoffeln in kleine Stücke schneiden und in wenig Öl goldbraun garen.",
            "Zwiebeln und {protein_ingredient} zugeben und fertig garen.",
            "Die Zutaten für {flavour} einarbeiten. {finish}",
            "Alles nochmals abschmecken und heiß servieren.",
        ],
    },
    {
        "key": "traybake",
        "label": "Ofengericht",
        "title": "Ofen-{protein} mit Gemüse – {flavour}",
        "base": ["Kartoffeln oder Ofengemüse", "Gemüse nach Wahl"],
        "tags": ["potatoes"],
        "minutes": 50,
        "steps": [
            "Backofen auf 200 °C Ober-/Unterhitze vorheizen.",
            "Gemüse und Kartoffeln schneiden, würzen und auf einem Blech verteilen.",
            "{protein_ingredient} sowie die Zutaten für {flavour} ergänzen.",
            "Alles garen, bis Gemüse und Hauptzutat durchgegart sind. {finish}",
        ],
    },
    {
        "key": "wraps",
        "label": "Wraps",
        "title": "Wraps mit {protein} – {flavour}",
        "base": ["Wrap-Tortillas", "Salat", "Tomaten"],
        "tags": [],
        "minutes": 25,
        "steps": [
            "{protein_ingredient} würzen und in der Pfanne garen.",
            "Salat und Gemüse klein schneiden und die Zutaten für {flavour} vorbereiten.",
            "Tortillas kurz erwärmen und mit allen Zutaten belegen.",
            "Wraps eng einrollen und direkt servieren.",
        ],
    },
    {
        "key": "bowl",
        "label": "Bowl",
        "title": "{protein}-Bowl – {flavour}",
        "base": ["Reis", "Gurke", "Möhre", "Salat"],
        "tags": ["rice"],
        "minutes": 35,
        "steps": [
            "Reis garen und das frische Gemüse vorbereiten.",
            "{protein_ingredient} würzen und passend garen.",
            "Die Zutaten für {flavour} zu einem Dressing oder Topping verarbeiten.",
            "Alles in Schalen anrichten. {finish}",
        ],
    },
    {
        "key": "noodle_wok",
        "label": "Nudel-Wok",
        "title": "Nudel-Wok mit {protein} – {flavour}",
        "base": ["Mie-Nudeln", "Wokgemüse"],
        "tags": ["pasta"],
        "minutes": 25,
        "steps": [
            "Nudeln nach Packungsangabe vorbereiten.",
            "{protein_ingredient} in einem heißen Wok oder einer großen Pfanne anbraten.",
            "Gemüse und die Zutaten für {flavour} hinzufügen. {finish}",
            "Nudeln untermischen und alles kurz bei hoher Hitze schwenken.",
        ],
    },
    {
        "key": "gnocchi",
        "label": "Gnocchi",
        "title": "Gnocchi mit {protein} – {flavour}",
        "base": ["Gnocchi"],
        "tags": [],
        "minutes": 30,
        "steps": [
            "Gnocchi in einer großen Pfanne goldbraun anbraten und herausnehmen.",
            "{protein_ingredient} in derselben Pfanne garen.",
            "Die Zutaten für {flavour} zugeben. {finish}",
            "Gnocchi wieder unterheben und kurz ziehen lassen.",
        ],
    },
    {
        "key": "casserole",
        "label": "Auflauf",
        "title": "{protein}-Auflauf – {flavour}",
        "base": ["Nudeln oder Kartoffeln", "Käse zum Überbacken"],
        "tags": [],
        "minutes": 55,
        "steps": [
            "Backofen auf 190 °C Ober-/Unterhitze vorheizen und die Basis vorgaren.",
            "{protein_ingredient} sowie die Zutaten für {flavour} vorbereiten.",
            "Alles in einer Auflaufform vermengen und mit Käse bestreuen.",
            "Backen, bis der Auflauf goldbraun ist und vollständig durchgegart ist.",
        ],
    },
    {
        "key": "soup",
        "label": "Suppe & Eintopf",
        "title": "Eintopf mit {protein} – {flavour}",
        "base": ["Brühe", "Möhren", "Zwiebeln", "Kartoffeln"],
        "tags": ["potatoes"],
        "minutes": 45,
        "steps": [
            "Gemüse klein schneiden und in einem großen Topf anschwitzen.",
            "{protein_ingredient} zugeben und kurz mitgaren.",
            "Mit Brühe auffüllen und die Zutaten für {flavour} ergänzen.",
            "Bei mittlerer Hitze garen, bis alles weich ist. {finish}",
        ],
    },
    {
        "key": "tacos",
        "label": "Tacos",
        "title": "Tacos mit {protein} – {flavour}",
        "base": ["Taco-Schalen oder kleine Tortillas", "Salat", "Tomaten"],
        "tags": [],
        "minutes": 30,
        "steps": [
            "{protein_ingredient} würzen und kräftig anbraten.",
            "Gemüse und die Komponenten für {flavour} vorbereiten.",
            "Tortillas oder Taco-Schalen erwärmen.",
            "Alles am Tisch füllen und mit dem vorbereiteten Topping servieren.",
        ],
    },
    {
        "key": "couscous",
        "label": "Couscous",
        "title": "Couscous mit {protein} – {flavour}",
        "base": ["Couscous", "Gemüse nach Wahl", "Brühe"],
        "tags": [],
        "minutes": 25,
        "steps": [
            "Couscous mit heißer Brühe übergießen und quellen lassen.",
            "{protein_ingredient} und Gemüse separat anbraten.",
            "Die Zutaten für {flavour} zufügen. {finish}",
            "Couscous auflockern, alles vermengen und abschmecken.",
        ],
    },
    {
        "key": "risotto",
        "label": "Risotto",
        "title": "Risotto mit {protein} – {flavour}",
        "base": ["Risottoreis", "Brühe", "Parmesan"],
        "tags": ["rice"],
        "minutes": 40,
        "steps": [
            "Risottoreis mit Zwiebeln glasig anschwitzen.",
            "Brühe portionsweise zugeben und unter Rühren einkochen lassen.",
            "{protein_ingredient} separat garen und zusammen mit {flavour} einarbeiten.",
            "Zum Schluss Parmesan unterheben und cremig servieren.",
        ],
    },
    {
        "key": "flatbread",
        "label": "Fladenbrot",
        "title": "Fladenbrot mit {protein} – {flavour}",
        "base": ["Fladenbrot", "Joghurt oder Creme", "Salat"],
        "tags": [],
        "minutes": 30,
        "steps": [
            "{protein_ingredient} würzen und garen.",
            "Gemüse und die Zutaten für {flavour} vorbereiten.",
            "Fladenbrot erwärmen und aufschneiden.",
            "Mit Creme, Gemüse und Hauptzutat füllen und sofort servieren.",
        ],
    },
    {
        "key": "frittata",
        "label": "Frittata",
        "title": "Frittata mit {protein} – {flavour}",
        "base": ["Eier", "Milch", "Käse"],
        "tags": [],
        "minutes": 35,
        "steps": [
            "Backofen auf 190 °C vorheizen und Eier mit etwas Milch verquirlen.",
            "{protein_ingredient} und weitere Zutaten in einer ofenfesten Pfanne vorgaren.",
            "Die Zutaten für {flavour} ergänzen und die Eiermasse darübergeben.",
            "Im Ofen stocken lassen und anschließend in Stücke schneiden.",
        ],
    },
    {
        "key": "salad",
        "label": "Salat",
        "title": "Großer Salat mit {protein} – {flavour}",
        "base": ["Blattsalat", "Gurke", "Tomaten"],
        "tags": [],
        "minutes": 20,
        "steps": [
            "Salat und Gemüse waschen, schneiden und in eine große Schüssel geben.",
            "{protein_ingredient} passend garen oder vorbereiten.",
            "Aus den Zutaten für {flavour} ein Dressing zubereiten.",
            "Alles kurz vor dem Servieren vermengen und abschmecken.",
        ],
    },
    {
        "key": "sandwich",
        "label": "Sandwich",
        "title": "Ofen-Sandwich mit {protein} – {flavour}",
        "base": ["Ciabatta oder Sandwichbrot", "Salat", "Käse"],
        "tags": [],
        "minutes": 20,
        "steps": [
            "{protein_ingredient} und die Zutaten für {flavour} vorbereiten.",
            "Brot aufschneiden und nach Wunsch kurz anrösten.",
            "Mit Käse, Salat, Gemüse und Hauptzutat belegen.",
            "Warm oder kalt servieren und nach Geschmack ergänzen.",
        ],
    },
    {
        "key": "orzo",
        "label": "Kritharaki",
        "title": "Kritharaki mit {protein} – {flavour}",
        "base": ["Kritharaki oder Orzo", "Brühe"],
        "tags": ["pasta"],
        "minutes": 35,
        "steps": [
            "Kritharaki nach Packungsangabe garen oder direkt in Brühe köcheln.",
            "{protein_ingredient} in einer Pfanne anbraten.",
            "Die Zutaten für {flavour} hinzufügen. {finish}",
            "Kritharaki unterheben und alles cremig oder saftig fertig garen.",
        ],
    },
    {
        "key": "onepot",
        "label": "One Pot",
        "title": "One-Pot-Gericht mit {protein} – {flavour}",
        "base": ["Nudeln", "Brühe", "Gemüse nach Wahl"],
        "tags": ["pasta"],
        "minutes": 30,
        "steps": [
            "{protein_ingredient} in einem großen Topf kurz anbraten.",
            "Nudeln, Gemüse, Brühe und die Zutaten für {flavour} zugeben.",
            "Unter gelegentlichem Rühren garen, bis die Nudeln bissfest sind.",
            "{finish} Vor dem Servieren nochmals abschmecken.",
        ],
    },
    {
        "key": "burger",
        "label": "Burger",
        "title": "Burger mit {protein} – {flavour}",
        "base": ["Burgerbrötchen", "Salat", "Tomaten", "Käse"],
        "tags": [],
        "minutes": 35,
        "steps": [
            "{protein_ingredient} passend zu Burger-Patties oder als Füllung vorbereiten und garen.",
            "Die Zutaten für {flavour} zu Sauce oder Topping verarbeiten.",
            "Burgerbrötchen kurz anrösten und mit Salat und Tomaten belegen.",
            "Burger zusammensetzen und direkt servieren.",
        ],
    },
    {
        "key": "stuffed",
        "label": "Gefülltes Gemüse",
        "title": "Gefülltes Gemüse mit {protein} – {flavour}",
        "base": ["Paprika oder Zucchini", "Reis", "Käse zum Überbacken"],
        "tags": ["rice"],
        "minutes": 55,
        "steps": [
            "Backofen auf 190 °C vorheizen und Gemüse zum Füllen vorbereiten.",
            "Reis vorgaren und mit {protein_ingredient} sowie {flavour} vermengen.",
            "Gemüse füllen, in eine Form setzen und nach Wunsch mit Käse bestreuen.",
            "Backen, bis das Gemüse weich und die Füllung vollständig gegart ist.",
        ],
    },
]


# Base quantities are defined for two portions. They are kept structured so the
# frontend data can be scaled to the configured household size without parsing
# human-readable ingredient strings.
INGREDIENT_SPECS: dict[str, tuple[float, str]] = {
    "Blattsalat": (150, "g"),
    "Brühe": (250, "ml"),
    "Burgerbrötchen": (2, "Stück"),
    "Champignons": (250, "g"),
    "Cherrytomaten": (200, "g"),
    "Chili": (1, "Stück"),
    "Ciabatta oder Sandwichbrot": (2, "Stück"),
    "Couscous": (160, "g"),
    "Currypulver": (2, "TL"),
    "Dosentomaten": (400, "g"),
    "Eier": (4, "Stück"),
    "Feta": (200, "g"),
    "Fladenbrot": (2, "Stück"),
    "Frühlingszwiebeln": (2, "Stück"),
    "Garnelen": (250, "g"),
    "Gemüse nach Wahl": (300, "g"),
    "Gnocchi": (500, "g"),
    "Gurke": (150, "g"),
    "Halloumi": (200, "g"),
    "Honig": (1, "EL"),
    "Hähnchenbrust": (300, "g"),
    "Joghurt oder Creme": (150, "g"),
    "Kabeljaufilet": (300, "g"),
    "Kartoffeln": (500, "g"),
    "Kartoffeln oder Ofengemüse": (600, "g"),
    "Kichererbsen": (240, "g"),
    "Knoblauch": (2, "Zehen"),
    "Kokosmilch": (400, "ml"),
    "Kritharaki oder Orzo": (200, "g"),
    "Kräuter": (1, "TL"),
    "Käse": (100, "g"),
    "Käse zum Überbacken": (100, "g"),
    "Lachsfilet": (300, "g"),
    "Limette": (1, "Stück"),
    "Linsen": (160, "g"),
    "Mie-Nudeln": (200, "g"),
    "Milch": (80, "ml"),
    "Möhre": (150, "g"),
    "Möhren": (200, "g"),
    "Naturtofu": (300, "g"),
    "Nudeln": (200, "g"),
    "Nudeln oder Kartoffeln": (400, "g"),
    "Olivenöl": (2, "EL"),
    "Paprika": (200, "g"),
    "Paprika oder Zucchini": (2, "Stück"),
    "Paprikapulver": (1, "TL"),
    "Parmesan": (40, "g"),
    "Pesto": (100, "g"),
    "Petersilie": (15, "g"),
    "Pfeffer": (0.5, "TL"),
    "Putenbrust": (300, "g"),
    "Reis": (160, "g"),
    "Rindergeschnetzeltes": (300, "g"),
    "Rinderhackfleisch": (300, "g"),
    "Risottoreis": (160, "g"),
    "Sahne oder Kochcreme": (200, "ml"),
    "Salat": (100, "g"),
    "Salz": (1, "TL"),
    "Schweinefilet": (300, "g"),
    "Senf": (2, "EL"),
    "Sesam": (1, "EL"),
    "Sojasoße": (3, "EL"),
    "Taco-Schalen oder kleine Tortillas": (6, "Stück"),
    "Tomaten": (200, "g"),
    "Wokgemüse": (300, "g"),
    "Wrap-Tortillas": (4, "Stück"),
    "Zitrone": (1, "Stück"),
    "Zucchini": (250, "g"),
    "Zwiebeln": (1, "Stück"),
    "italienische Kräuter": (1, "TL"),
}

# Some ingredients need a family-specific quantity. For example, broth is only
# a small sauce component in one recipe family but the main liquid in a soup.
FAMILY_INGREDIENT_OVERRIDES: dict[str, dict[str, tuple[float, str]]] = {
    "pasta": {"Nudeln": (200, "g")},
    "rice_pan": {"Reis": (160, "g"), "Gemüse nach Wahl": (250, "g")},
    "potato_pan": {"Kartoffeln": (500, "g")},
    "traybake": {"Kartoffeln oder Ofengemüse": (600, "g"), "Gemüse nach Wahl": (300, "g")},
    "wraps": {"Wrap-Tortillas": (4, "Stück"), "Salat": (100, "g"), "Tomaten": (200, "g")},
    "bowl": {"Reis": (160, "g"), "Gurke": (150, "g"), "Möhre": (150, "g"), "Salat": (100, "g")},
    "noodle_wok": {"Mie-Nudeln": (200, "g"), "Wokgemüse": (300, "g")},
    "gnocchi": {"Gnocchi": (500, "g")},
    "casserole": {"Nudeln oder Kartoffeln": (400, "g"), "Käse zum Überbacken": (100, "g")},
    "soup": {"Brühe": (750, "ml"), "Möhren": (200, "g"), "Zwiebeln": (1, "Stück"), "Kartoffeln": (400, "g")},
    "tacos": {"Taco-Schalen oder kleine Tortillas": (6, "Stück"), "Salat": (100, "g"), "Tomaten": (200, "g")},
    "couscous": {"Couscous": (160, "g"), "Gemüse nach Wahl": (250, "g"), "Brühe": (250, "ml")},
    "risotto": {"Risottoreis": (160, "g"), "Brühe": (600, "ml"), "Parmesan": (50, "g")},
    "flatbread": {"Fladenbrot": (2, "Stück"), "Joghurt oder Creme": (150, "g"), "Salat": (100, "g")},
    "frittata": {"Eier": (4, "Stück"), "Milch": (80, "ml"), "Käse": (100, "g")},
    "salad": {"Blattsalat": (150, "g"), "Gurke": (150, "g"), "Tomaten": (200, "g")},
    "sandwich": {"Ciabatta oder Sandwichbrot": (2, "Stück"), "Salat": (80, "g"), "Käse": (80, "g")},
    "orzo": {"Kritharaki oder Orzo": (200, "g"), "Brühe": (500, "ml")},
    "onepot": {"Nudeln": (200, "g"), "Brühe": (600, "ml"), "Gemüse nach Wahl": (250, "g")},
    "burger": {"Burgerbrötchen": (2, "Stück"), "Salat": (80, "g"), "Tomaten": (150, "g"), "Käse": (80, "g")},
    "stuffed": {"Paprika oder Zucchini": (2, "Stück"), "Reis": (120, "g"), "Käse zum Überbacken": (80, "g")},
}

FLAVOUR_INGREDIENT_OVERRIDES: dict[str, dict[str, tuple[float, str]]] = {
    "tomato_herb": {"Dosentomaten": (400, "g"), "Zwiebeln": (1, "Stück"), "Knoblauch": (2, "Zehen"), "italienische Kräuter": (1, "TL")},
    "paprika_cream": {"Paprika": (200, "g"), "Zwiebeln": (1, "Stück"), "Sahne oder Kochcreme": (200, "ml"), "Paprikapulver": (1, "TL")},
    "lemon_garlic": {"Zitrone": (1, "Stück"), "Knoblauch": (2, "Zehen"), "Olivenöl": (2, "EL"), "Petersilie": (15, "g")},
    "honey_mustard": {"Senf": (2, "EL"), "Honig": (1, "EL"), "Zwiebeln": (1, "Stück"), "Brühe": (100, "ml")},
    "teriyaki": {"Sojasoße": (3, "EL"), "Honig": (1, "EL"), "Sesam": (1, "EL"), "Frühlingszwiebeln": (2, "Stück")},
    "curry_coconut": {"Kokosmilch": (400, "ml"), "Currypulver": (2, "TL"), "Zwiebeln": (1, "Stück"), "Limette": (1, "Stück")},
    "pesto": {"Pesto": (100, "g"), "Cherrytomaten": (200, "g"), "Parmesan": (40, "g"), "Olivenöl": (1, "EL")},
    "mediterranean": {"Zucchini": (250, "g"), "Paprika": (200, "g"), "Cherrytomaten": (200, "g"), "Olivenöl": (2, "EL"), "Kräuter": (1, "TL")},
    "mushroom_cream": {"Champignons": (250, "g"), "Zwiebeln": (1, "Stück"), "Sahne oder Kochcreme": (200, "ml"), "Brühe": (100, "ml")},
    "chili_lime": {"Limette": (1, "Stück"), "Chili": (1, "Stück"), "Paprika": (200, "g"), "Frühlingszwiebeln": (2, "Stück")},
}

PROTEIN_INGREDIENT_OVERRIDES: dict[str, tuple[float, str]] = {
    "chicken": (300, "g"),
    "turkey": (300, "g"),
    "beef": (300, "g"),
    "mince": (300, "g"),
    "pork": (300, "g"),
    "salmon": (300, "g"),
    "cod": (300, "g"),
    "shrimp": (250, "g"),
    "tofu": (300, "g"),
    "chickpea": (240, "g"),
    "lentil": (160, "g"),
    "feta": (200, "g"),
    "halloumi": (200, "g"),
    "egg": (4, "Stück"),
}


def _ingredient_detail(name: str, family: dict[str, Any], protein: dict[str, Any], flavour: dict[str, Any]) -> dict[str, Any]:
    family_spec = FAMILY_INGREDIENT_OVERRIDES.get(family["key"], {}).get(name)
    flavour_spec = FLAVOUR_INGREDIENT_OVERRIDES.get(flavour["key"], {}).get(name)
    protein_spec = PROTEIN_INGREDIENT_OVERRIDES.get(protein["key"]) if name == protein["ingredient"] else None

    # The meal family defines main-component quantities. Flavour quantities are
    # preferred for sauce components, while the protein mapping covers the main
    # protein source. This prevents, for example, soup broth from being reduced
    # to the small amount used by a sauce profile.
    if family_spec is not None:
        amount, unit = family_spec
    elif protein_spec is not None:
        amount, unit = protein_spec
    elif flavour_spec is not None:
        amount, unit = flavour_spec
    else:
        amount, unit = INGREDIENT_SPECS[name]

    if family["key"] == "frittata" and protein["key"] == "egg" and name == "Eier":
        amount, unit = 6, "Stück"

    return {"name": name, "amount": amount, "unit": unit}


COUNTABLE_INGREDIENTS: dict[str, tuple[str, str]] = {
    "Burgerbrötchen": ("Burgerbrötchen", "Burgerbrötchen"),
    "Chili": ("Chilischote", "Chilischoten"),
    "Ciabatta oder Sandwichbrot": ("Ciabatta/Sandwichbrot", "Ciabatta/Sandwichbrote"),
    "Eier": ("Ei", "Eier"),
    "Fladenbrot": ("Fladenbrot", "Fladenbrote"),
    "Frühlingszwiebeln": ("Frühlingszwiebel", "Frühlingszwiebeln"),
    "Limette": ("Limette", "Limetten"),
    "Taco-Schalen oder kleine Tortillas": ("Taco-Schale/Tortilla", "Taco-Schalen/Tortillas"),
    "Wrap-Tortillas": ("Wrap-Tortilla", "Wrap-Tortillas"),
    "Zitrone": ("Zitrone", "Zitronen"),
    "Zwiebeln": ("Zwiebel", "Zwiebeln"),
}


def _format_amount(amount: float) -> str:
    if float(amount).is_integer():
        return str(int(amount))
    return (f"{amount:.2f}".rstrip("0").rstrip(".")).replace(".", ",")


def format_ingredient_detail(detail: dict[str, Any], factor: float = 1.0) -> str:
    amount = float(detail["amount"]) * factor
    unit = str(detail["unit"])
    name = str(detail["name"])
    amount_text = _format_amount(amount)

    if unit == "Stück" and name in COUNTABLE_INGREDIENTS:
        singular, plural = COUNTABLE_INGREDIENTS[name]
        label = singular if abs(amount - 1) < 0.001 else plural
        return f"{amount_text} {label}"
    return f"{amount_text} {unit} {name}"


def _dedupe(items: list[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        key = item.casefold()
        if key not in seen:
            seen.add(key)
            out.append(item)
    return out


def _build_builtin_recipes() -> list[dict[str, Any]]:
    recipes: list[dict[str, Any]] = []
    for family_index, family in enumerate(FAMILIES):
        for protein_index, protein in enumerate(PROTEINS):
            # Two deterministic flavour variations per protein and meal family.
            flavour_indexes = [
                (family_index + protein_index * 2) % len(FLAVOURS),
                (family_index * 3 + protein_index * 2 + 3) % len(FLAVOURS),
            ]
            for variant_index, flavour_index in enumerate(flavour_indexes):
                flavour = FLAVOURS[flavour_index]
                tags = list(family["tags"])
                tags.append(protein["tag"])
                if protein["tag"] == "vegetarian" and "vegetarian" not in tags:
                    tags.append("vegetarian")
                ingredient_names = _dedupe(
                    [protein["ingredient"], *family["base"], *flavour["ingredients"], "Salz", "Pfeffer"]
                )
                ingredient_details = [
                    _ingredient_detail(name, family, protein, flavour) for name in ingredient_names
                ]
                ingredients = [format_ingredient_detail(detail) for detail in ingredient_details]
                fmt = {
                    "protein": protein["name"],
                    "protein_ingredient": protein["ingredient"],
                    "flavour": flavour["name"],
                    "finish": flavour["finish"],
                }
                recipes.append(
                    {
                        "id": f"builtin_{family['key']}_{protein['key']}_{flavour['key']}_{variant_index}",
                        "name": family["title"].format(**fmt),
                        "description": f"{family['label']} mit {protein['name']} und {flavour['name']}.",
                        "minutes": int(family["minutes"]),
                        "servings": 2,
                        "base_servings": 2,
                        "special": bool(flavour["special"] or family["key"] in {"tacos", "flatbread", "burger"}),
                        "tags": tags,
                        "ingredients": ingredients,
                        "ingredient_details": ingredient_details,
                        "instructions": [step.format(**fmt) for step in family["steps"]],
                        "source": "Smart Meal Planner",
                        "source_type": "builtin",
                        "family": family["key"],
                        "primary": protein["key"],
                        "flavour": flavour["key"],
                    }
                )
    return recipes




def _curated_recipe(
    recipe_id: str,
    name: str,
    description: str,
    minutes: int,
    tags: list[str],
    family: str,
    primary: str,
    ingredients: list[tuple[float, str, str]],
    instructions: list[str],
    *,
    special: bool = False,
) -> dict[str, Any]:
    details = [
        {"amount": amount, "unit": unit, "name": ingredient_name}
        for amount, unit, ingredient_name in ingredients
    ]
    return {
        "id": f"builtin_classic_{recipe_id}",
        "name": name,
        "description": description,
        "minutes": minutes,
        "servings": 2,
        "base_servings": 2,
        "special": special,
        "tags": tags,
        "ingredients": [format_ingredient_detail(detail) for detail in details],
        "ingredient_details": details,
        "instructions": instructions,
        "source": "Smart Meal Planner",
        "source_type": "builtin",
        "family": family,
        "primary": primary,
        "curated": True,
    }


CURATED_RECIPES: list[dict[str, Any]] = [
    _curated_recipe(
        "frikadellen_kartoffelpueree",
        "Frikadellen mit Kartoffelpüree",
        "Klassische Frikadellen mit cremigem Kartoffelpüree.",
        45,
        ["meat", "potatoes"],
        "german_meatballs",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (500, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (1, "Stück", "Eier"), (40, "g", "Paniermehl"), (150, "ml", "Milch"), (20, "g", "Butter"), (1, "TL", "Senf"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln schälen, würfeln und in Salzwasser weich kochen.", "Hackfleisch mit fein gewürfelter Zwiebel, Ei, Paniermehl, Senf, Salz und Pfeffer vermengen und zu Frikadellen formen.", "Frikadellen in einer Pfanne von beiden Seiten kräftig anbraten und bei mittlerer Hitze durchgaren.", "Kartoffeln abgießen, mit Milch und Butter stampfen und zusammen mit den Frikadellen servieren."],
    ),
    _curated_recipe(
        "schnitzel_bratkartoffeln",
        "Schnitzel mit Bratkartoffeln",
        "Panierte Schnitzel mit knusprigen Bratkartoffeln.",
        50,
        ["meat", "potatoes"],
        "german_schnitzel",
        "pork",
        [(300, "g", "Schweineschnitzel"), (500, "g", "Kartoffeln"), (1, "Stück", "Eier"), (60, "g", "Paniermehl"), (40, "g", "Mehl"), (1, "Stück", "Zwiebeln"), (2, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln vorkochen, abkühlen lassen und in Scheiben schneiden.", "Schnitzel flach klopfen, würzen und nacheinander in Mehl, verquirltem Ei und Paniermehl wenden.", "Kartoffelscheiben mit Zwiebeln in einer Pfanne goldbraun braten.", "Schnitzel in Öl von beiden Seiten goldbraun ausbacken und mit den Bratkartoffeln servieren."],
    ),
    _curated_recipe(
        "bratwurst_pueree_sauerkraut",
        "Bratwurst mit Kartoffelpüree und Sauerkraut",
        "Deftiger Klassiker mit Bratwurst, Püree und Sauerkraut.",
        40,
        ["meat", "potatoes"],
        "german_sausage",
        "pork",
        [(2, "Stück", "Bratwürste"), (500, "g", "Kartoffeln"), (300, "g", "Sauerkraut"), (150, "ml", "Milch"), (20, "g", "Butter"), (1, "Stück", "Zwiebeln"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Muskat")],
        ["Kartoffeln schälen und in Salzwasser weich kochen.", "Sauerkraut mit der Hälfte der Zwiebel langsam erwärmen und abschmecken.", "Bratwürste in einer Pfanne rundherum braun und gar braten.", "Kartoffeln mit Milch, Butter und Muskat stampfen und alles zusammen anrichten."],
    ),
    _curated_recipe(
        "koenigsberger_klopse",
        "Königsberger Klopse mit Kartoffeln",
        "Hackklöße in heller Kapernsoße mit Salzkartoffeln.",
        55,
        ["meat", "potatoes"],
        "german_klopse",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (500, "g", "Kartoffeln"), (1, "Stück", "Eier"), (40, "g", "Paniermehl"), (1, "Stück", "Zwiebeln"), (500, "ml", "Brühe"), (150, "ml", "Sahne oder Kochcreme"), (2, "EL", "Kapern"), (1, "EL", "Mehl"), (1, "TL", "Senf")],
        ["Hackfleisch mit Ei, Paniermehl, fein gehackter Zwiebel und Senf vermengen und Klöße formen.", "Klöße in heißer Brühe bei geringer Hitze etwa 15 Minuten gar ziehen lassen und herausnehmen.", "Aus etwas Brühe, Mehl und Sahne eine helle Soße kochen, Kapern zugeben und abschmecken.", "Kartoffeln als Salzkartoffeln garen und mit Klößen und Kapernsoße servieren."],
    ),
    _curated_recipe(
        "huehnerfrikassee_reis",
        "Hühnerfrikassee mit Reis",
        "Cremiges Hühnerfrikassee mit Gemüse und Reis.",
        50,
        ["meat", "rice"],
        "german_fricassee",
        "chicken",
        [(300, "g", "Hähnchenbrust"), (160, "g", "Reis"), (150, "g", "Möhren"), (150, "g", "Erbsen"), (150, "g", "Champignons"), (400, "ml", "Brühe"), (150, "ml", "Sahne oder Kochcreme"), (1, "EL", "Mehl"), (1, "EL", "Butter"), (1, "EL", "Zitronensaft")],
        ["Reis nach Packungsangabe garen.", "Hähnchen in Brühe gar ziehen lassen, herausnehmen und in mundgerechte Stücke schneiden.", "Möhren und Champignons garen, Butter und Mehl einrühren und mit Brühe sowie Sahne zu einer cremigen Soße kochen.", "Erbsen und Hähnchen zugeben, mit Zitronensaft abschmecken und mit Reis servieren."],
    ),
    _curated_recipe(
        "rindergulasch_nudeln",
        "Rindergulasch mit Nudeln",
        "Langsam geschmortes Rindergulasch mit Nudeln.",
        135,
        ["meat", "pasta"],
        "german_goulash",
        "beef",
        [(400, "g", "Rindergulasch"), (200, "g", "Nudeln"), (2, "Stück", "Zwiebeln"), (200, "g", "Paprika"), (2, "EL", "Tomatenmark"), (500, "ml", "Brühe"), (2, "TL", "Paprikapulver"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Fleisch portionsweise in Öl kräftig anbraten.", "Zwiebeln und Paprika zufügen, Tomatenmark kurz mitrösten und mit Brühe ablöschen.", "Mit Paprikapulver würzen und zugedeckt bei kleiner Hitze etwa 90 bis 110 Minuten schmoren.", "Nudeln kochen, Gulasch abschmecken und zusammen servieren."],
        special=True,
    ),
    _curated_recipe(
        "jaegerschnitzel_spaetzle",
        "Jägerschnitzel mit Spätzle",
        "Schnitzel mit Champignon-Rahmsoße und Spätzle.",
        45,
        ["meat"],
        "german_jaeger",
        "pork",
        [(300, "g", "Schweineschnitzel"), (300, "g", "Spätzle"), (250, "g", "Champignons"), (1, "Stück", "Zwiebeln"), (200, "ml", "Sahne oder Kochcreme"), (150, "ml", "Brühe"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Spätzle nach Packungsangabe garen.", "Schnitzel würzen und in einer Pfanne von beiden Seiten braten, anschließend warm halten.", "Zwiebeln und Champignons im Bratensatz kräftig anbraten, mit Brühe und Sahne ablöschen und einkochen.", "Schnitzel in der Soße kurz ziehen lassen und mit Spätzle servieren."],
    ),
    _curated_recipe(
        "paprikaschnitzel_reis",
        "Paprikaschnitzel mit Reis",
        "Schnitzelstreifen in würziger Paprikasoße mit Reis.",
        40,
        ["meat", "rice"],
        "german_paprika_schnitzel",
        "pork",
        [(300, "g", "Schweineschnitzel"), (160, "g", "Reis"), (250, "g", "Paprika"), (1, "Stück", "Zwiebeln"), (300, "g", "Dosentomaten"), (100, "ml", "Sahne oder Kochcreme"), (1, "TL", "Paprikapulver"), (1, "EL", "Öl")],
        ["Reis garen.", "Schnitzel in Streifen schneiden, würzen und scharf anbraten.", "Zwiebeln und Paprika zufügen, mit Dosentomaten und Sahne ablöschen und würzen.", "Fleisch kurz in der Soße ziehen lassen und mit Reis servieren."],
    ),
    _curated_recipe(
        "hackbraten_kartoffelpueree",
        "Hackbraten mit Kartoffelpüree",
        "Saftiger Hackbraten mit cremigem Kartoffelpüree.",
        70,
        ["meat", "potatoes"],
        "german_meatloaf",
        "mince",
        [(400, "g", "Rinderhackfleisch"), (500, "g", "Kartoffeln"), (1, "Stück", "Eier"), (50, "g", "Paniermehl"), (1, "Stück", "Zwiebeln"), (150, "ml", "Milch"), (20, "g", "Butter"), (1, "TL", "Senf"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Hackfleisch mit Ei, Paniermehl, Zwiebel, Senf und Gewürzen vermengen und zu einem Laib formen.", "Hackbraten bei 190 °C etwa 45 bis 50 Minuten im Ofen garen.", "Kartoffeln weich kochen und abgießen.", "Kartoffeln mit Milch und Butter stampfen und mit dem Hackbraten servieren."],
    ),
    _curated_recipe(
        "kohlrouladen",
        "Kohlrouladen mit Kartoffeln",
        "Mit Hackfleisch gefüllte Weißkohlrouladen mit Kartoffeln.",
        90,
        ["meat", "potatoes"],
        "german_cabbage_roll",
        "mince",
        [(6, "Stück", "Weißkohlblätter"), (350, "g", "Rinderhackfleisch"), (500, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (1, "Stück", "Eier"), (40, "g", "Paniermehl"), (400, "ml", "Brühe"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kohlblätter kurz in kochendem Wasser blanchieren und abtropfen lassen.", "Hackfleisch mit Zwiebel, Ei, Paniermehl und Gewürzen vermengen, auf die Blätter verteilen und fest einrollen.", "Rouladen anbraten, Brühe angießen und zugedeckt etwa 45 Minuten schmoren.", "Kartoffeln kochen und mit den Kohlrouladen und dem Schmorfond servieren."],
        special=True,
    ),
    _curated_recipe(
        "linseneintopf_wuerstchen",
        "Linseneintopf mit Würstchen",
        "Herzhafter Linseneintopf mit Kartoffeln, Möhren und Würstchen.",
        55,
        ["meat", "potatoes"],
        "german_lentil_stew",
        "sausage",
        [(180, "g", "Linsen"), (300, "g", "Kartoffeln"), (150, "g", "Möhren"), (1, "Stück", "Zwiebeln"), (2, "Stück", "Wiener Würstchen"), (900, "ml", "Brühe"), (1, "EL", "Essig"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Zwiebel, Möhren und Kartoffeln klein schneiden.", "Linsen mit Gemüse und Brühe aufkochen und je nach Linsensorte etwa 30 bis 40 Minuten garen.", "Würstchen in Scheiben schneiden und in den letzten Minuten im Eintopf erwärmen.", "Mit Salz, Pfeffer und einem Schuss Essig abschmecken."],
    ),
    _curated_recipe(
        "kartoffelsuppe_wuerstchen",
        "Kartoffelsuppe mit Würstchen",
        "Cremige Kartoffelsuppe mit Gemüse und Würstchen.",
        45,
        ["meat", "potatoes"],
        "german_potato_soup",
        "sausage",
        [(600, "g", "Kartoffeln"), (150, "g", "Möhren"), (1, "Stück", "Zwiebeln"), (800, "ml", "Brühe"), (100, "ml", "Sahne oder Kochcreme"), (2, "Stück", "Wiener Würstchen"), (10, "g", "Petersilie"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln, Möhren und Zwiebel klein schneiden.", "Gemüse in Brühe weich kochen und einen Teil der Suppe fein pürieren.", "Sahne einrühren, Würstchen in Scheiben zufügen und kurz erwärmen.", "Mit Salz, Pfeffer und Petersilie abschmecken."],
    ),
    _curated_recipe(
        "erbseneintopf_wuerstchen",
        "Erbseneintopf mit Würstchen",
        "Deftiger Erbseneintopf mit Gemüse und Würstchen.",
        65,
        ["meat", "potatoes"],
        "german_pea_stew",
        "sausage",
        [(200, "g", "Schälerbsen"), (300, "g", "Kartoffeln"), (150, "g", "Möhren"), (1, "Stück", "Zwiebeln"), (2, "Stück", "Wiener Würstchen"), (900, "ml", "Brühe"), (1, "TL", "Majoran"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Erbsen nach Packungsangabe vorbereiten.", "Zwiebel, Möhren und Kartoffeln klein schneiden und mit Erbsen und Brühe weich kochen.", "Würstchen in Scheiben schneiden und kurz im Eintopf erwärmen.", "Mit Majoran, Salz und Pfeffer kräftig abschmecken."],
    ),
    _curated_recipe(
        "kaese_lauch_suppe",
        "Käse-Lauch-Suppe mit Hackfleisch",
        "Cremige Lauchsuppe mit Hackfleisch und Schmelzkäse.",
        35,
        ["meat"],
        "german_leek_soup",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (300, "g", "Lauch"), (1, "Stück", "Zwiebeln"), (500, "ml", "Brühe"), (200, "g", "Schmelzkäse"), (100, "ml", "Sahne oder Kochcreme"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Hackfleisch in einem Topf krümelig anbraten.", "Zwiebel und Lauch zufügen und einige Minuten mitgaren.", "Brühe angießen, etwa 15 Minuten köcheln und anschließend Schmelzkäse und Sahne einrühren.", "Mit Salz und Pfeffer abschmecken und heiß servieren."],
    ),
    _curated_recipe(
        "huehnersuppe_nudeln",
        "Hühnersuppe mit Nudeln",
        "Einfache Hühnersuppe mit Gemüse und Suppennudeln.",
        50,
        ["meat", "pasta"],
        "german_chicken_soup",
        "chicken",
        [(300, "g", "Hähnchenbrust"), (120, "g", "Suppennudeln"), (150, "g", "Möhren"), (100, "g", "Lauch"), (1, "Stück", "Zwiebeln"), (1000, "ml", "Brühe"), (10, "g", "Petersilie"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Hähnchen in der Brühe bei mittlerer Hitze gar ziehen lassen.", "Möhren, Lauch und Zwiebel klein schneiden und zur Brühe geben.", "Hähnchen herausnehmen, zerpflücken und zusammen mit den Nudeln wieder in den Topf geben.", "Nudeln garen und die Suppe mit Petersilie, Salz und Pfeffer abschmecken."],
    ),
    _curated_recipe(
        "kaesespaetzle",
        "Käsespätzle mit Röstzwiebeln",
        "Spätzle mit würzigem Käse und knusprigen Röstzwiebeln.",
        30,
        ["vegetarian"],
        "german_cheese_spaetzle",
        "cheese",
        [(350, "g", "Spätzle"), (180, "g", "geriebener Käse"), (2, "Stück", "Zwiebeln"), (1, "EL", "Butter"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Spätzle nach Packungsangabe garen und abgießen.", "Zwiebeln in feine Ringe schneiden und in Butter langsam goldbraun rösten.", "Spätzle mit Käse in einer Pfanne oder Auflaufform schichten und erhitzen, bis der Käse geschmolzen ist.", "Mit Röstzwiebeln und Pfeffer servieren."],
    ),
    _curated_recipe(
        "senfeier_kartoffeln",
        "Senfeier mit Kartoffeln",
        "Gekochte Eier in cremiger Senfsoße mit Salzkartoffeln.",
        35,
        ["vegetarian", "potatoes"],
        "german_mustard_eggs",
        "egg",
        [(4, "Stück", "Eier"), (500, "g", "Kartoffeln"), (250, "ml", "Milch"), (150, "ml", "Brühe"), (2, "EL", "Senf"), (1, "EL", "Butter"), (1, "EL", "Mehl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln schälen und als Salzkartoffeln garen.", "Eier hart kochen, abschrecken und pellen.", "Butter schmelzen, Mehl einrühren und nach und nach Milch und Brühe zu einer glatten Soße einrühren.", "Senf unterrühren, abschmecken und die halbierten Eier mit Kartoffeln und Soße servieren."],
    ),
    _curated_recipe(
        "rahmspinat_kartoffeln_ei",
        "Rahmspinat mit Kartoffeln und Spiegelei",
        "Einfacher Klassiker mit Rahmspinat, Salzkartoffeln und Spiegelei.",
        30,
        ["vegetarian", "potatoes"],
        "german_spinach_egg",
        "egg",
        [(4, "Stück", "Eier"), (500, "g", "Kartoffeln"), (400, "g", "Rahmspinat"), (1, "EL", "Butter"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln schälen und in Salzwasser weich kochen.", "Rahmspinat langsam erhitzen und abschmecken.", "Eier in Butter zu Spiegeleiern braten und würzen.", "Kartoffeln abgießen und mit Spinat und Spiegeleiern servieren."],
    ),
    _curated_recipe(
        "bauernfruehstueck",
        "Bauernfrühstück",
        "Bratkartoffeln mit Ei, Zwiebeln und Gewürzgurken.",
        35,
        ["vegetarian", "potatoes"],
        "german_farmers_breakfast",
        "egg",
        [(500, "g", "Kartoffeln"), (4, "Stück", "Eier"), (1, "Stück", "Zwiebeln"), (100, "g", "Gewürzgurken"), (2, "EL", "Milch"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln vorkochen, abkühlen lassen und in Scheiben schneiden.", "Kartoffeln mit Zwiebeln in einer großen Pfanne goldbraun braten.", "Eier mit Milch verquirlen, würzen und über die Kartoffeln geben.", "Stocken lassen und mit klein geschnittenen Gewürzgurken servieren."],
    ),
    _curated_recipe(
        "kartoffelpuffer_apfelmus",
        "Kartoffelpuffer mit Apfelmus",
        "Knusprige Kartoffelpuffer mit Apfelmus.",
        40,
        ["vegetarian", "potatoes"],
        "german_potato_pancakes",
        "potato",
        [(700, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (1, "Stück", "Eier"), (2, "EL", "Mehl"), (200, "g", "Apfelmus"), (3, "EL", "Öl"), (1, "TL", "Salz")],
        ["Kartoffeln und Zwiebel grob reiben und überschüssige Flüssigkeit ausdrücken.", "Mit Ei, Mehl und Salz zu einer gebundenen Masse verrühren.", "Portionsweise flache Puffer in Öl von beiden Seiten goldbraun braten.", "Auf Küchenpapier abtropfen lassen und mit Apfelmus servieren."],
    ),
    _curated_recipe(
        "schupfnudeln_sauerkraut",
        "Schupfnudeln mit Sauerkraut und Speck",
        "Knusprige Schupfnudeln mit Sauerkraut und Speck.",
        30,
        ["meat"],
        "german_schupfnudel",
        "pork",
        [(500, "g", "Schupfnudeln"), (300, "g", "Sauerkraut"), (120, "g", "Speckwürfel"), (1, "Stück", "Zwiebeln"), (1, "EL", "Öl"), (0.5, "TL", "Pfeffer")],
        ["Schupfnudeln in einer großen Pfanne goldbraun anbraten und kurz herausnehmen.", "Speck und Zwiebel im Bratensatz anbraten.", "Sauerkraut zufügen und einige Minuten schmoren.", "Schupfnudeln wieder untermischen, kräftig pfeffern und servieren."],
    ),
    _curated_recipe(
        "maultaschen_ei",
        "Gebratene Maultaschen mit Ei",
        "Maultaschen mit Zwiebeln und gestocktem Ei aus der Pfanne.",
        25,
        ["meat"],
        "german_maultaschen_egg",
        "mixed",
        [(500, "g", "Maultaschen"), (4, "Stück", "Eier"), (1, "Stück", "Zwiebeln"), (1, "EL", "Butter"), (10, "g", "Schnittlauch"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Maultaschen in Scheiben schneiden und Zwiebel würfeln.", "Beides in Butter goldbraun anbraten.", "Eier verquirlen, würzen und über die Maultaschen geben.", "Unter gelegentlichem Wenden stocken lassen und mit Schnittlauch servieren."],
    ),
    _curated_recipe(
        "nudel_schinken_gratin",
        "Nudel-Schinken-Gratin",
        "Cremiger Nudelauflauf mit Schinken und Käse.",
        45,
        ["meat", "pasta"],
        "german_pasta_gratin",
        "pork",
        [(220, "g", "Nudeln"), (150, "g", "Kochschinken"), (200, "ml", "Sahne oder Kochcreme"), (150, "ml", "Milch"), (120, "g", "geriebener Käse"), (1, "Stück", "Zwiebeln"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Nudeln knapp al dente kochen und abgießen.", "Schinken und Zwiebel klein schneiden und mit den Nudeln in eine Auflaufform geben.", "Sahne und Milch würzen, darüber gießen und mit Käse bestreuen.", "Bei 200 °C etwa 20 bis 25 Minuten goldbraun überbacken."],
    ),
    _curated_recipe(
        "kartoffel_hack_auflauf",
        "Kartoffel-Hack-Auflauf",
        "Deftiger Kartoffelauflauf mit Hackfleisch und Käse.",
        60,
        ["meat", "potatoes"],
        "german_potato_mince_bake",
        "mince",
        [(500, "g", "Kartoffeln"), (300, "g", "Rinderhackfleisch"), (1, "Stück", "Zwiebeln"), (200, "ml", "Sahne oder Kochcreme"), (150, "ml", "Milch"), (120, "g", "geriebener Käse"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln schälen, in dünne Scheiben schneiden und kurz vorkochen.", "Hackfleisch mit Zwiebel krümelig anbraten und würzen.", "Kartoffeln und Hackfleisch in eine Form schichten, Sahne und Milch darübergeben und mit Käse bestreuen.", "Bei 190 °C etwa 35 Minuten backen."],
    ),
    _curated_recipe(
        "gemueseauflauf_kaese",
        "Gemüseauflauf mit Käse",
        "Einfacher Gemüseauflauf mit cremiger Soße und Käsekruste.",
        50,
        ["vegetarian"],
        "german_vegetable_bake",
        "vegetables",
        [(300, "g", "Brokkoli"), (200, "g", "Möhren"), (250, "g", "Zucchini"), (200, "ml", "Sahne oder Kochcreme"), (100, "ml", "Milch"), (120, "g", "geriebener Käse"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Gemüse in mundgerechte Stücke schneiden und bissfest vorgaren.", "Gemüse in eine Auflaufform geben und würzen.", "Sahne und Milch darübergeben und mit Käse bestreuen.", "Bei 200 °C etwa 25 Minuten goldbraun backen."],
    ),
    _curated_recipe(
        "pfannkuchen_schinken_kaese",
        "Herzhafte Pfannkuchen mit Schinken und Käse",
        "Dünne Pfannkuchen mit Schinken-Käse-Füllung.",
        30,
        ["meat"],
        "german_savory_pancake",
        "pork",
        [(180, "g", "Mehl"), (350, "ml", "Milch"), (3, "Stück", "Eier"), (120, "g", "Kochschinken"), (120, "g", "geriebener Käse"), (1, "EL", "Öl"), (0.5, "TL", "Salz")],
        ["Mehl, Milch, Eier und Salz zu einem glatten Teig verrühren.", "Dünne Pfannkuchen nacheinander in wenig Öl ausbacken.", "Jeweils mit Schinken und Käse belegen und zusammenklappen.", "Kurz in der Pfanne erwärmen, bis der Käse geschmolzen ist."],
    ),
    _curated_recipe(
        "apfelpfannkuchen",
        "Apfelpfannkuchen",
        "Lockere Pfannkuchen mit Apfelscheiben und Zimt.",
        30,
        ["vegetarian"],
        "german_apple_pancake",
        "egg",
        [(180, "g", "Mehl"), (350, "ml", "Milch"), (3, "Stück", "Eier"), (2, "Stück", "Äpfel"), (1, "EL", "Zucker"), (0.5, "TL", "Zimt"), (1, "EL", "Butter")],
        ["Mehl, Milch und Eier zu einem glatten Teig verrühren.", "Äpfel schälen, entkernen und in dünne Scheiben schneiden.", "Teig portionsweise in Butter in die Pfanne geben, Apfelscheiben darauf verteilen und von beiden Seiten goldbraun backen.", "Mit Zimt und Zucker bestreut servieren."],
    ),
    _curated_recipe(
        "milchreis",
        "Milchreis mit Zimt und Zucker",
        "Cremiger Milchreis als süßes Hauptgericht.",
        35,
        ["vegetarian", "rice"],
        "german_rice_pudding",
        "rice",
        [(180, "g", "Milchreis"), (800, "ml", "Milch"), (2, "EL", "Zucker"), (0.5, "TL", "Zimt"), (1, "Prise", "Salz")],
        ["Milch mit einer Prise Salz aufkochen.", "Milchreis einrühren und bei kleiner Hitze unter regelmäßigem Rühren etwa 25 bis 30 Minuten quellen lassen.", "Bei Bedarf etwas Milch nachgeben, bis der Reis cremig ist.", "Mit Zimt und Zucker servieren."],
    ),
    _curated_recipe(
        "strammer_max",
        "Strammer Max",
        "Brot mit Schinken und Spiegelei.",
        15,
        ["meat"],
        "german_strammer_max",
        "pork",
        [(4, "Scheiben", "Brot"), (120, "g", "Kochschinken"), (4, "Stück", "Eier"), (1, "EL", "Butter"), (10, "g", "Schnittlauch"), (0.5, "TL", "Pfeffer")],
        ["Brotscheiben in etwas Butter kurz anrösten.", "Mit Schinken belegen.", "Eier als Spiegeleier braten und würzen.", "Spiegeleier auf die Brote setzen und mit Schnittlauch servieren."],
    ),
    _curated_recipe(
        "toast_hawaii",
        "Toast Hawaii",
        "Überbackener Toast mit Schinken, Ananas und Käse.",
        20,
        ["meat"],
        "german_toast_hawaii",
        "pork",
        [(4, "Scheiben", "Toastbrot"), (120, "g", "Kochschinken"), (4, "Scheiben", "Ananas"), (120, "g", "Käse"), (20, "g", "Butter")],
        ["Backofen auf 200 °C vorheizen und Toast leicht buttern.", "Toast mit Schinken und Ananas belegen.", "Käse darüberlegen.", "Etwa 10 Minuten überbacken, bis der Käse geschmolzen und leicht gebräunt ist."],
    ),
    _curated_recipe(
        "currywurst_kartoffelspalten",
        "Currywurst mit Kartoffelspalten",
        "Currywurst mit würziger Soße und Kartoffelspalten aus dem Ofen.",
        45,
        ["meat", "potatoes"],
        "german_currywurst",
        "pork",
        [(2, "Stück", "Bratwürste"), (600, "g", "Kartoffeln"), (300, "g", "passierte Tomaten"), (2, "EL", "Tomatenmark"), (1, "EL", "Currypulver"), (1, "TL", "Paprikapulver"), (1, "TL", "Zucker"), (2, "EL", "Öl")],
        ["Kartoffeln in Spalten schneiden, mit Öl würzen und bei 210 °C etwa 35 Minuten backen.", "Passierte Tomaten mit Tomatenmark, Curry, Paprika und Zucker zu einer Soße einkochen.", "Bratwürste rundherum braun braten und in Scheiben schneiden.", "Wurst mit Soße und Kartoffelspalten servieren und nach Wunsch mit Curry bestreuen."],
    ),
    _curated_recipe(
        "fischstaebchen_pueree_spinat",
        "Fischstäbchen mit Kartoffelpüree und Spinat",
        "Familienklassiker mit Fischstäbchen, Kartoffelpüree und Rahmspinat.",
        35,
        ["fish", "potatoes"],
        "german_fishsticks",
        "fish",
        [(10, "Stück", "Fischstäbchen"), (500, "g", "Kartoffeln"), (400, "g", "Rahmspinat"), (150, "ml", "Milch"), (20, "g", "Butter"), (0.5, "TL", "Muskat")],
        ["Kartoffeln schälen und weich kochen.", "Fischstäbchen nach Packungsangabe im Ofen oder in der Pfanne knusprig garen.", "Rahmspinat langsam erhitzen.", "Kartoffeln mit Milch, Butter und Muskat stampfen und alles zusammen servieren."],
    ),
    _curated_recipe(
        "seelachs_kartoffelsalat",
        "Gebratener Seelachs mit Kartoffelsalat",
        "Gebratenes Seelachsfilet mit einfachem Kartoffelsalat.",
        50,
        ["fish", "potatoes"],
        "german_fish_potato_salad",
        "cod",
        [(300, "g", "Seelachsfilet"), (600, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (150, "ml", "Brühe"), (2, "EL", "Essig"), (2, "EL", "Öl"), (1, "TL", "Senf"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln als Pellkartoffeln garen, pellen und in Scheiben schneiden.", "Brühe mit Zwiebel, Essig, Öl und Senf verrühren und über die warmen Kartoffeln geben.", "Seelachs würzen und in wenig Öl von beiden Seiten braten.", "Kartoffelsalat abschmecken und mit dem Fisch servieren."],
    ),
    _curated_recipe(
        "matjes_hausfrauenart",
        "Matjes Hausfrauenart mit Kartoffeln",
        "Matjes mit Apfel-Zwiebel-Gurken-Creme und Kartoffeln.",
        30,
        ["fish", "potatoes"],
        "german_matjes",
        "fish",
        [(300, "g", "Matjesfilets"), (500, "g", "Kartoffeln"), (150, "g", "Joghurt"), (100, "g", "Saure Sahne"), (1, "Stück", "Äpfel"), (1, "Stück", "Zwiebeln"), (100, "g", "Gewürzgurken"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln als Salzkartoffeln kochen.", "Apfel, Zwiebel und Gurken klein würfeln.", "Joghurt und saure Sahne verrühren, Apfel, Zwiebel und Gurken unterheben und pfeffern.", "Matjes mit der Creme und den warmen Kartoffeln servieren."],
    ),
    _curated_recipe(
        "spaghetti_bolognese",
        "Spaghetti Bolognese",
        "Einfacher Familienklassiker mit Hackfleisch-Tomatensoße.",
        45,
        ["meat", "pasta"],
        "classic_bolognese",
        "mince",
        [(220, "g", "Spaghetti"), (300, "g", "Rinderhackfleisch"), (400, "g", "Dosentomaten"), (1, "Stück", "Zwiebeln"), (1, "Stück", "Möhren"), (2, "EL", "Tomatenmark"), (1, "EL", "Olivenöl"), (1, "TL", "italienische Kräuter"), (40, "g", "Parmesan")],
        ["Zwiebel und Möhre fein würfeln und in Öl anschwitzen.", "Hackfleisch zufügen und krümelig anbraten, anschließend Tomatenmark kurz mitrösten.", "Dosentomaten und Kräuter zugeben und mindestens 20 Minuten leise köcheln lassen.", "Spaghetti al dente kochen, mit der Soße und Parmesan servieren."],
    ),
    _curated_recipe(
        "spaghetti_tomatensosse",
        "Spaghetti mit Tomatensoße",
        "Schnelle Spaghetti mit klassischer Tomatensoße.",
        25,
        ["vegetarian", "pasta"],
        "classic_tomato_pasta",
        "tomato",
        [(220, "g", "Spaghetti"), (400, "g", "Dosentomaten"), (1, "Stück", "Zwiebeln"), (2, "Zehen", "Knoblauch"), (1, "EL", "Olivenöl"), (1, "TL", "italienische Kräuter"), (40, "g", "Parmesan"), (1, "TL", "Salz")],
        ["Spaghetti in Salzwasser al dente kochen.", "Zwiebel und Knoblauch in Olivenöl anschwitzen.", "Dosentomaten und Kräuter zugeben und etwa 15 Minuten köcheln lassen.", "Soße abschmecken, mit Spaghetti vermengen und mit Parmesan servieren."],
    ),
    _curated_recipe(
        "chili_con_carne",
        "Chili con Carne",
        "Deftiges Chili mit Hackfleisch, Bohnen und Mais.",
        45,
        ["meat"],
        "classic_chili",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (240, "g", "Kidneybohnen"), (150, "g", "Mais"), (400, "g", "Dosentomaten"), (1, "Stück", "Zwiebeln"), (200, "g", "Paprika"), (1, "TL", "Chilipulver"), (1, "TL", "Paprikapulver"), (1, "EL", "Öl")],
        ["Hackfleisch in Öl krümelig anbraten.", "Zwiebel und Paprika zufügen und einige Minuten mitbraten.", "Dosentomaten, Bohnen und Mais zugeben und würzen.", "Etwa 20 Minuten köcheln lassen und abschmecken."],
    ),
    _curated_recipe(
        "hackbaellchen_tomatensosse_reis",
        "Hackbällchen in Tomatensoße mit Reis",
        "Saftige Hackbällchen in Tomatensoße mit Reis.",
        40,
        ["meat", "rice"],
        "classic_meatballs_tomato",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (160, "g", "Reis"), (400, "g", "Dosentomaten"), (1, "Stück", "Eier"), (30, "g", "Paniermehl"), (1, "Stück", "Zwiebeln"), (1, "TL", "italienische Kräuter"), (1, "EL", "Öl")],
        ["Reis nach Packungsangabe garen.", "Hackfleisch mit Ei, Paniermehl und der Hälfte der Zwiebel vermengen und kleine Bällchen formen.", "Bällchen anbraten, herausnehmen und aus restlicher Zwiebel, Tomaten und Kräutern eine Soße kochen.", "Hackbällchen in der Soße fertig garen und mit Reis servieren."],
    ),
    _curated_recipe(
        "haehnchen_paprikarahm_spaetzle",
        "Hähnchen in Paprikarahm mit Spätzle",
        "Hähnchenstreifen in cremiger Paprikasoße mit Spätzle.",
        35,
        ["meat"],
        "classic_chicken_paprika",
        "chicken",
        [(300, "g", "Hähnchenbrust"), (300, "g", "Spätzle"), (250, "g", "Paprika"), (1, "Stück", "Zwiebeln"), (200, "ml", "Sahne oder Kochcreme"), (150, "ml", "Brühe"), (1, "TL", "Paprikapulver"), (1, "EL", "Öl")],
        ["Spätzle nach Packungsangabe garen.", "Hähnchen in Streifen schneiden und in Öl kräftig anbraten.", "Zwiebel und Paprika zufügen, kurz mitbraten und mit Brühe und Sahne ablöschen.", "Mit Paprikapulver abschmecken und mit Spätzle servieren."],
    ),
    _curated_recipe(
        "geschnetzeltes_champignon_spaetzle",
        "Geschnetzeltes mit Champignonrahm und Spätzle",
        "Cremiges Geschnetzeltes mit Pilzen und Spätzle.",
        35,
        ["meat"],
        "classic_mushroom_geschnetzeltes",
        "pork",
        [(300, "g", "Schweinegeschnetzeltes"), (300, "g", "Spätzle"), (250, "g", "Champignons"), (1, "Stück", "Zwiebeln"), (200, "ml", "Sahne oder Kochcreme"), (150, "ml", "Brühe"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Spätzle garen.", "Geschnetzeltes portionsweise scharf anbraten und herausnehmen.", "Zwiebel und Champignons kräftig anbraten, mit Brühe und Sahne ablöschen und kurz einkochen.", "Fleisch wieder zugeben, abschmecken und mit Spätzle servieren."],
    ),
    _curated_recipe(
        "bratkartoffeln_spiegelei",
        "Bratkartoffeln mit Spiegelei",
        "Knusprige Bratkartoffeln mit Spiegelei.",
        35,
        ["vegetarian", "potatoes"],
        "classic_fried_potato_egg",
        "egg",
        [(600, "g", "Kartoffeln"), (4, "Stück", "Eier"), (1, "Stück", "Zwiebeln"), (2, "EL", "Öl"), (10, "g", "Schnittlauch"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln vorkochen, auskühlen lassen und in Scheiben schneiden.", "Kartoffeln in Öl knusprig braten und Zwiebeln gegen Ende zufügen.", "Eier separat als Spiegeleier braten und würzen.", "Bratkartoffeln mit Spiegelei und Schnittlauch servieren."],
    ),
    _curated_recipe(
        "moehren_untereinander_frikadellen",
        "Möhren untereinander mit Frikadellen",
        "Kartoffel-Möhren-Stampf mit klassischen Frikadellen.",
        45,
        ["meat", "potatoes"],
        "german_carrot_mash",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (400, "g", "Kartoffeln"), (400, "g", "Möhren"), (1, "Stück", "Zwiebeln"), (1, "Stück", "Eier"), (30, "g", "Paniermehl"), (20, "g", "Butter"), (100, "ml", "Milch"), (1, "TL", "Salz")],
        ["Kartoffeln und Möhren würfeln und zusammen weich kochen.", "Hackfleisch mit Ei, Paniermehl, Zwiebel und Gewürzen vermengen und Frikadellen formen.", "Frikadellen in einer Pfanne durchbraten.", "Kartoffeln und Möhren mit Milch und Butter grob stampfen und mit Frikadellen servieren."],
    ),
    _curated_recipe(
        "himmel_erde_bratwurst",
        "Himmel und Erde mit Bratwurst",
        "Kartoffel-Apfel-Stampf mit gebratener Bratwurst und Zwiebeln.",
        45,
        ["meat", "potatoes"],
        "german_himmel_erde",
        "pork",
        [(500, "g", "Kartoffeln"), (300, "g", "Äpfel"), (2, "Stück", "Bratwürste"), (2, "Stück", "Zwiebeln"), (20, "g", "Butter"), (100, "ml", "Milch"), (1, "TL", "Salz")],
        ["Kartoffeln schälen und weich kochen.", "Äpfel würfeln und mit wenig Wasser weich dünsten.", "Bratwürste braten und Zwiebelringe im Bratfett goldbraun rösten.", "Kartoffeln mit Milch und Butter stampfen, Äpfel unterheben und mit Bratwurst und Zwiebeln servieren."],
    ),
    _curated_recipe(
        "kartoffelsalat_wuerstchen",
        "Kartoffelsalat mit Würstchen",
        "Einfacher Kartoffelsalat mit Wiener Würstchen.",
        40,
        ["meat", "potatoes"],
        "german_potato_salad_sausage",
        "sausage",
        [(600, "g", "Kartoffeln"), (4, "Stück", "Wiener Würstchen"), (1, "Stück", "Zwiebeln"), (150, "ml", "Brühe"), (2, "EL", "Essig"), (2, "EL", "Öl"), (1, "TL", "Senf"), (100, "g", "Gewürzgurken")],
        ["Kartoffeln als Pellkartoffeln kochen, pellen und in Scheiben schneiden.", "Brühe, Essig, Öl und Senf verrühren und über die noch warmen Kartoffeln geben.", "Zwiebel und Gurken klein schneiden und unterheben, anschließend etwas ziehen lassen.", "Würstchen erwärmen und mit dem Kartoffelsalat servieren."],
    ),
    _curated_recipe(
        "flammkuchen_elsaesser",
        "Flammkuchen Elsässer Art",
        "Knuspriger Flammkuchen mit Schmand, Speck und Zwiebeln.",
        35,
        ["meat"],
        "german_flamkuchen",
        "pork",
        [(250, "g", "Flammkuchenteig"), (150, "g", "Schmand"), (120, "g", "Speckwürfel"), (1, "Stück", "Zwiebeln"), (0.5, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Backofen auf 230 °C vorheizen und Teig dünn ausrollen.", "Teig mit Schmand bestreichen und würzen.", "Zwiebel in dünne Ringe schneiden und mit Speck auf dem Teig verteilen.", "Flammkuchen etwa 12 bis 15 Minuten knusprig backen."],
    ),
    _curated_recipe(
        "wirsing_hack_pfanne",
        "Wirsing-Hack-Pfanne",
        "Deftige Pfanne mit Wirsing, Hackfleisch und Kartoffeln.",
        40,
        ["meat", "potatoes"],
        "german_savoy_mince",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (400, "g", "Wirsing"), (350, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (250, "ml", "Brühe"), (100, "ml", "Sahne oder Kochcreme"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln klein würfeln und knapp gar vorkochen.", "Hackfleisch mit Zwiebel krümelig anbraten.", "Wirsing in Streifen zufügen, mit Brühe ablöschen und weich garen.", "Kartoffeln und Sahne unterheben, abschmecken und kurz einkochen."],
    ),
    _curated_recipe(
        "weisskohl_hack_pfanne",
        "Weißkohl-Hack-Pfanne",
        "Einfache Pfanne mit Weißkohl, Hackfleisch und Kartoffeln.",
        40,
        ["meat", "potatoes"],
        "german_cabbage_mince",
        "mince",
        [(300, "g", "Rinderhackfleisch"), (450, "g", "Weißkohl"), (350, "g", "Kartoffeln"), (1, "Stück", "Zwiebeln"), (250, "ml", "Brühe"), (1, "TL", "Paprikapulver"), (1, "EL", "Öl"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln klein würfeln und kurz vorkochen.", "Hackfleisch mit Zwiebel in Öl krümelig anbraten.", "Weißkohl in feine Streifen schneiden, zugeben und mit Brühe ablöschen.", "Kartoffeln unterheben, würzen und alles gar schmoren."],
    ),
    _curated_recipe(
        "eier_kraeutersosse_kartoffeln",
        "Eier in Kräutersoße mit Kartoffeln",
        "Gekochte Eier in heller Kräutersoße mit Salzkartoffeln.",
        35,
        ["vegetarian", "potatoes"],
        "german_herb_eggs",
        "egg",
        [(4, "Stück", "Eier"), (500, "g", "Kartoffeln"), (250, "ml", "Milch"), (150, "ml", "Brühe"), (1, "EL", "Butter"), (1, "EL", "Mehl"), (20, "g", "gemischte Kräuter"), (1, "TL", "Salz"), (0.5, "TL", "Pfeffer")],
        ["Kartoffeln als Salzkartoffeln garen und Eier hart kochen.", "Butter schmelzen, Mehl einrühren und Milch sowie Brühe nach und nach zugeben.", "Soße einige Minuten köcheln lassen und Kräuter unterrühren.", "Eier pellen, halbieren und mit Kräutersoße und Kartoffeln servieren."],
    ),
    _curated_recipe(
        "nudeln_schinken_sahne",
        "Nudeln mit Schinken-Sahne-Soße",
        "Schnelle Nudeln mit cremiger Schinken-Sahne-Soße.",
        25,
        ["meat", "pasta"],
        "classic_ham_cream_pasta",
        "pork",
        [(220, "g", "Nudeln"), (150, "g", "Kochschinken"), (200, "ml", "Sahne oder Kochcreme"), (1, "Stück", "Zwiebeln"), (40, "g", "Parmesan"), (1, "EL", "Butter"), (0.5, "TL", "Pfeffer")],
        ["Nudeln al dente kochen.", "Zwiebel und Schinken klein schneiden und in Butter kurz anbraten.", "Sahne angießen, einige Minuten einkochen und mit Pfeffer abschmecken.", "Nudeln unterheben und mit Parmesan servieren."],
    ),
    _curated_recipe(
        "maultaschen_zwiebeln",
        "Gebratene Maultaschen mit Zwiebeln",
        "Knusprig gebratene Maultaschen mit geschmorten Zwiebeln.",
        20,
        ["meat"],
        "german_maultaschen_onion",
        "mixed",
        [(500, "g", "Maultaschen"), (2, "Stück", "Zwiebeln"), (1, "EL", "Butter"), (10, "g", "Schnittlauch"), (0.5, "TL", "Pfeffer")],
        ["Maultaschen in Scheiben schneiden.", "Zwiebeln in Ringe schneiden und in Butter langsam goldbraun braten.", "Maultaschenscheiben zugeben und von beiden Seiten knusprig braten.", "Mit Pfeffer und Schnittlauch abschmecken."],
    ),
]


BUILTIN_RECIPES = [*_build_builtin_recipes(), *CURATED_RECIPES]
