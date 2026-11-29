# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Lennox Matzerath (GamingonTour1)

"""Meal planning engine."""
from __future__ import annotations

from copy import deepcopy
from datetime import date, datetime, timedelta
import random
from typing import Any

from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    CONF_INTERNET_ENABLED,
    CONF_INTERNET_SYNC_DAYS,
    CONF_THEMEALDB_API_KEY,
    DEFAULT_OPTIONS,
    STORAGE_KEY,
    STORAGE_VERSION,
)
from .provider import ProviderError, TheMealDBProvider
from .recipes import BUILTIN_RECIPES, format_ingredient_detail
from .security import safe_http_url
from .url_import import extract_recipe

DAY_NAMES = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
BUILTIN_RECIPE_MAP = {recipe["id"]: recipe for recipe in BUILTIN_RECIPES}


def _csv(value: str) -> list[str]:
    return [item.strip().casefold() for item in (value or "").replace("\n", ",").split(",") if item.strip()]


def monday_of(day: date | None = None) -> date:
    day = day or date.today()
    return day - timedelta(days=day.weekday())


class MealPlannerRuntime:
    """Runtime state and planning logic for one Smart Meal Planner config entry."""

    def __init__(self, hass, entry):
        self.hass = hass
        self.entry = entry
        self.store = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self.state: dict[str, Any] = {}
        self.coordinator = DataUpdateCoordinator(
            hass,
            logger=__import__("logging").getLogger(__name__),
            name="Smart Meal Planner",
        )

    @property
    def options(self) -> dict[str, Any]:
        return {**DEFAULT_OPTIONS, **self.entry.options}

    async def async_load(self) -> None:
        loaded = await self.store.async_load() or {}
        self.state = {
            "weeks": loaded.get("weeks", {}),
            "imported_recipes": loaded.get("imported_recipes", []),
            "internet_recipes": loaded.get("internet_recipes", []),
            "internet_last_sync": loaded.get("internet_last_sync"),
            "ratings": loaded.get("ratings", {}),
            "blocked_recipes": loaded.get("blocked_recipes", []),
            "deleted_internet_recipes": loaded.get("deleted_internet_recipes", []),
            "history": loaded.get("history", []),
            "suggestion_history": loaded.get("suggestion_history", []),
        }
        self._ensure_week(monday_of())
        self._publish()

    async def async_save(self) -> None:
        await self.store.async_save(self.state)
        self._publish()

    def _publish(self) -> None:
        self.coordinator.async_set_updated_data(self.snapshot())

    @staticmethod
    def _week_key(monday: date) -> str:
        return monday.isoformat()

    def _ensure_week(self, monday: date) -> dict[str, Any]:
        key = self._week_key(monday)
        if key not in self.state.setdefault("weeks", {}):
            self.state["weeks"][key] = {
                "start": key,
                "days": [
                    {
                        "date": (monday + timedelta(days=index)).isoformat(),
                        "name": DAY_NAMES[index],
                        "selected": None,
                        "suggestions": [],
                        "locked": False,
                        "manual": False,
                    }
                    for index in range(7)
                ],
            }
        return self.state["weeks"][key]

    def get_week(self, offset: int = 0) -> dict[str, Any]:
        return self._ensure_week(monday_of() + timedelta(days=offset * 7))

    def all_recipes(self) -> list[dict[str, Any]]:
        result = [deepcopy(recipe) for recipe in BUILTIN_RECIPES]
        result.extend(deepcopy(self.state.get("imported_recipes", [])))
        result.extend(deepcopy(self.state.get("internet_recipes", [])))
        dedup: dict[str, dict[str, Any]] = {}
        for recipe in result:
            recipe_id = recipe.get("id")
            if recipe_id:
                dedup[recipe_id] = recipe
        return list(dedup.values())

    def _recent_ids(self, reference_date: date) -> set[str]:
        days = int(self.options["repeat_block_days"])
        if days <= 0:
            return set()
        today = date.today()
        ids: set[str] = set()
        for history_name in ("history", "suggestion_history"):
            for row in self.state.get(history_name, []):
                try:
                    row_date = date.fromisoformat(row["date"])
                    if history_name == "suggestion_history":
                        shown_on = date.fromisoformat(row["shown_on"]) if row.get("shown_on") else min(row_date, today)
                        age = (today - shown_on).days
                    else:
                        age = (reference_date - row_date).days
                    if 0 <= age < days and row.get("recipe_id"):
                        ids.add(row["recipe_id"])
                except (KeyError, TypeError, ValueError):
                    continue
        return ids

    @staticmethod
    def _counts(week: dict[str, Any]) -> dict[str, int]:
        counts = {
            "fish": 0,
            "vegetarian": 0,
            "meat": 0,
            "pasta": 0,
            "rice": 0,
            "potatoes": 0,
            "special": 0,
        }
        for day in week["days"]:
            selected = day.get("selected")
            if not isinstance(selected, dict):
                continue
            for tag in selected.get("tags", []):
                if tag in counts:
                    counts[tag] += 1
            if selected.get("special"):
                counts["special"] += 1
        return counts

    def _score(
        self,
        recipe: dict[str, Any],
        day_index: int,
        counts: dict[str, int],
        diversity_counts: dict[str, dict[str, int]],
        reference_date: date,
        desired_special: bool = False,
    ) -> float:
        blocked = _csv(self.options["blocked_ingredients"])
        preferred = _csv(self.options["preferred_ingredients"])
        pantry = _csv(self.options["pantry_staples"])
        ingredients = " ".join(recipe.get("ingredients", [])).casefold()
        name = recipe.get("name", "").casefold()
        description = recipe.get("description", "").casefold()
        blob = f"{name} {description} {ingredients}"

        recipe_id = recipe.get("id")
        if recipe_id in self.state.get("blocked_recipes", []):
            return -10000
        if any(term in blob for term in blocked):
            return -10000

        if recipe_id in self._recent_ids(reference_date):
            return -9500
        penalty = 0
        tags = set(recipe.get("tags", []))
        limits = {
            "fish": int(self.options["fish_max"]),
            "vegetarian": int(self.options["vegetarian_max"]),
            "meat": int(self.options["meat_max"]),
            "pasta": int(self.options["pasta_max"]),
            "rice": int(self.options["rice_max"]),
            "potatoes": int(self.options["potatoes_max"]),
        }
        for tag, limit in limits.items():
            if tag in tags and counts.get(tag, 0) >= limit:
                return -9500
        if recipe.get("special") and counts.get("special", 0) >= int(self.options["special_max"]):
            return -9500

        max_minutes = int(
            self.options["weekend_max_minutes"] if day_index >= 5 else self.options["weekday_max_minutes"]
        )
        if int(recipe.get("minutes") or 45) > max_minutes:
            return -9500

        pantry_hits = sum(1 for term in pantry if term and term in blob)
        preferred_hits = sum(1 for term in preferred if term and term in blob)
        rating = int(self.state.get("ratings", {}).get(recipe_id, 0))
        score = 30 + pantry_hits * 4 + preferred_hits * 10 + rating * 8 + penalty
        if recipe.get("curated"):
            score += 18

        family = str(recipe.get("family") or "")
        primary = str(recipe.get("primary") or "")
        flavour = str(recipe.get("flavour") or "")
        if family:
            score -= diversity_counts["family"].get(family, 0) * 24
        if primary:
            score -= diversity_counts["primary"].get(primary, 0) * 11
        if flavour:
            score -= diversity_counts["flavour"].get(flavour, 0) * 15

        minimums = {
            "fish": int(self.options["fish_min"]),
            "vegetarian": int(self.options["vegetarian_min"]),
            "meat": int(self.options["meat_min"]),
        }
        for tag, minimum in minimums.items():
            if counts.get(tag, 0) < minimum:
                score += 14 if tag in tags else -2

        source_type = recipe.get("source_type")
        if desired_special:
            score += 80 if recipe.get("special") else 0
            score += 24 if source_type in {"themealdb", "imported"} else 0
        else:
            score += 22 if not recipe.get("special") else -5

        # Small deterministic randomness keeps suggestions fresh without overriding rules.
        score += random.random() * 18
        return score

    @staticmethod
    def _diversity_key(recipe: dict[str, Any]) -> tuple[str, str]:
        return (str(recipe.get("family") or ""), str(recipe.get("primary") or ""))

    @staticmethod
    def _diet_key(recipe: dict[str, Any]) -> str:
        tags = set(recipe.get("tags", []))
        for key in ("fish", "meat", "vegetarian"):
            if key in tags:
                return key
        return "other"

    @staticmethod
    def _recipe_keys(recipe: dict[str, Any] | None) -> set[str]:
        if not isinstance(recipe, dict):
            return set()
        keys: set[str] = set()
        recipe_id = str(recipe.get("id") or "").strip()
        if recipe_id:
            keys.add(f"id:{recipe_id}")
        name = " ".join(str(recipe.get("name") or "").casefold().split())
        if name:
            keys.add(f"name:{name}")
        return keys

    def _week_recipe_keys(self, week: dict[str, Any], exclude_day_index: int | None = None) -> set[str]:
        keys: set[str] = set()
        for index, other_day in enumerate(week.get("days", [])):
            if exclude_day_index is not None and index == exclude_day_index:
                continue
            keys.update(self._recipe_keys(other_day.get("selected")))
            for suggestion in other_day.get("suggestions", []):
                keys.update(self._recipe_keys(suggestion))
        return keys


    @staticmethod
    def _week_diversity_counts(
        week: dict[str, Any], exclude_day_index: int | None = None
    ) -> dict[str, dict[str, int]]:
        counts: dict[str, dict[str, int]] = {"family": {}, "primary": {}, "flavour": {}}
        for index, other_day in enumerate(week.get("days", [])):
            if exclude_day_index is not None and index == exclude_day_index:
                continue
            recipes = []
            selected = other_day.get("selected")
            if isinstance(selected, dict):
                recipes.append(selected)
            recipes.extend(item for item in other_day.get("suggestions", []) if isinstance(item, dict))
            for recipe in recipes:
                for key in ("family", "primary", "flavour"):
                    value = str(recipe.get(key) or "")
                    if value:
                        counts[key][value] = counts[key].get(value, 0) + 1
        return counts

    @staticmethod
    def _week_diversity_pairs(
        week: dict[str, Any], exclude_day_index: int | None = None
    ) -> set[tuple[str, str]]:
        pairs: set[tuple[str, str]] = set()
        for index, other_day in enumerate(week.get("days", [])):
            if exclude_day_index is not None and index == exclude_day_index:
                continue
            recipes = []
            selected = other_day.get("selected")
            if isinstance(selected, dict):
                recipes.append(selected)
            recipes.extend(item for item in other_day.get("suggestions", []) if isinstance(item, dict))
            for recipe in recipes:
                family = str(recipe.get("family") or "")
                primary = str(recipe.get("primary") or "")
                if family and primary:
                    pairs.add((family, primary))
        return pairs

    def generate_day(
        self,
        day_index: int,
        week_offset: int = 0,
        extra_excluded_keys: set[str] | None = None,
        exclude_current_suggestions: bool = True,
    ) -> None:
        week = self.get_week(week_offset)
        day = week["days"][day_index]
        if day.get("locked"):
            return

        excluded_keys = self._week_recipe_keys(week, exclude_day_index=day_index)
        if extra_excluded_keys:
            excluded_keys.update(extra_excluded_keys)
        excluded_keys.update(self._recipe_keys(day.get("selected")))
        if exclude_current_suggestions:
            for suggestion in day.get("suggestions", []):
                excluded_keys.update(self._recipe_keys(suggestion))

        counts = self._counts(week)
        reference_date = date.fromisoformat(day["date"])
        diversity_counts = self._week_diversity_counts(week, exclude_day_index=day_index)
        diversity_pairs = self._week_diversity_pairs(week, exclude_day_index=day_index)
        recipes = self.all_recipes()

        def ranked(desired_special: bool) -> list[dict[str, Any]]:
            scored: list[tuple[float, dict[str, Any]]] = []
            for recipe in recipes:
                if self._recipe_keys(recipe) & excluded_keys:
                    continue
                family, primary = self._diversity_key(recipe)
                if family and primary and (family, primary) in diversity_pairs:
                    continue
                score = self._score(
                    recipe,
                    day_index,
                    counts,
                    diversity_counts,
                    reference_date,
                    desired_special,
                )
                if score <= -9000:
                    continue
                scored.append((score, recipe))
            scored.sort(key=lambda item: item[0], reverse=True)
            return [recipe for _score, recipe in scored]

        everyday = ranked(False)
        special = ranked(True)

        picked: list[dict[str, Any]] = []
        picked_keys: set[str] = set()
        seen_families: set[str] = set()
        seen_primary: set[str] = set()
        seen_diets: set[str] = set()
        for recipe in everyday:
            recipe_keys = self._recipe_keys(recipe)
            if recipe_keys & picked_keys:
                continue
            family, primary = self._diversity_key(recipe)
            if family and family in seen_families:
                continue
            diet = self._diet_key(recipe)
            if primary and primary in seen_primary and len(picked) == 1:
                continue
            if diet in seen_diets and len(picked) == 1:
                continue
            picked.append(recipe)
            picked_keys.update(recipe_keys)
            if family:
                seen_families.add(family)
            if primary:
                seen_primary.add(primary)
            seen_diets.add(diet)
            if len(picked) == 2:
                break

        special_fallback = None
        for recipe in special:
            recipe_keys = self._recipe_keys(recipe)
            if recipe_keys & picked_keys:
                continue
            family, _primary = self._diversity_key(recipe)
            if family and family in seen_families:
                continue
            if special_fallback is None:
                special_fallback = recipe
            if self._diet_key(recipe) in seen_diets:
                continue
            picked.append(recipe)
            break
        if len(picked) < 3 and special_fallback is not None:
            picked.append(special_fallback)

        if len(picked) < 3:
            for recipe in everyday + special:
                keys = self._recipe_keys(recipe)
                if any(keys & self._recipe_keys(existing) for existing in picked):
                    continue
                picked.append(recipe)
                if len(picked) == 3:
                    break

        day["suggestions"] = picked[:3]
        self._record_suggestions(day)

    def _internet_sync_due(self) -> bool:
        if not self.options[CONF_INTERNET_ENABLED]:
            return False
        if not str(self.options.get(CONF_THEMEALDB_API_KEY, "")).strip():
            return False
        if not self.state.get("internet_recipes"):
            return True
        raw = self.state.get("internet_last_sync")
        if not raw:
            return True
        try:
            last_sync = datetime.fromisoformat(raw)
        except (TypeError, ValueError):
            return True
        return datetime.now() - last_sync >= timedelta(days=int(self.options[CONF_INTERNET_SYNC_DAYS]))

    async def async_generate_week(self, week_offset: int = 0) -> None:
        if self._internet_sync_due():
            try:
                await self.async_refresh_internet()
            except ProviderError:
                pass
        week = self.get_week(week_offset)
        previous_suggestion_keys: set[str] = set()
        for day in week["days"]:
            if day.get("selected"):
                day["suggestions"] = []
                continue
            if day.get("locked"):
                continue
            for suggestion in day.get("suggestions", []):
                previous_suggestion_keys.update(self._recipe_keys(suggestion))
            day["suggestions"] = []

        for index, day in enumerate(week["days"]):
            if not day.get("selected") and not day.get("locked"):
                self.generate_day(
                    index,
                    week_offset,
                    extra_excluded_keys=previous_suggestion_keys,
                    exclude_current_suggestions=False,
                )
        await self.async_save()

    async def async_generate_day(self, day_index: int, week_offset: int = 0) -> None:
        self.generate_day(day_index, week_offset)
        await self.async_save()

    async def async_select(self, day_index: int, suggestion_index: int, week_offset: int = 0) -> None:
        week = self.get_week(week_offset)
        day = week["days"][day_index]
        suggestions = day.get("suggestions", [])
        if suggestion_index < 0 or suggestion_index >= len(suggestions):
            raise ValueError("invalid_suggestion")
        candidate = suggestions[suggestion_index]
        if candidate.get("id") in self.state.get("blocked_recipes", []):
            raise ValueError("blocked_recipe")
        day["selected"] = deepcopy(candidate)
        day["suggestions"] = []
        day["manual"] = False
        self._record_history(day)

        open_indices: list[int] = []
        for index, other_day in enumerate(week["days"]):
            if index != day_index and not other_day.get("selected") and not other_day.get("locked"):
                other_day["suggestions"] = []
                open_indices.append(index)
        for index in open_indices:
            self.generate_day(index, week_offset, exclude_current_suggestions=False)
        await self.async_save()

    async def async_manual(self, day_index: int, text: str, week_offset: int = 0) -> None:
        day = self.get_week(week_offset)["days"][day_index]
        day["selected"] = {
            "id": None,
            "name": text.strip(),
            "tags": [],
            "special": False,
            "source": "Freitext",
            "source_type": "manual",
            "ingredients": [],
            "instructions": [],
        }
        day["manual"] = True
        self._record_history(day)
        await self.async_save()

    async def async_clear(self, day_index: int, week_offset: int = 0) -> None:
        day = self.get_week(week_offset)["days"][day_index]
        day["selected"] = None
        day["manual"] = False
        await self.async_save()

    async def async_lock(self, day_index: int, locked: bool, week_offset: int = 0) -> None:
        self.get_week(week_offset)["days"][day_index]["locked"] = locked
        await self.async_save()

    async def async_rate(self, recipe_id: str, rating: int) -> None:
        self.state.setdefault("ratings", {})[recipe_id] = max(-2, min(2, int(rating)))
        await self.async_save()

    async def async_block(self, recipe_id: str) -> None:
        blocked = self.state.setdefault("blocked_recipes", [])
        if recipe_id not in blocked:
            blocked.append(recipe_id)
        for week in self.state.get("weeks", {}).values():
            for day in week.get("days", []):
                day["suggestions"] = [
                    recipe for recipe in day.get("suggestions", [])
                    if recipe.get("id") != recipe_id
                ]
        await self.async_save()

    async def async_unblock(self, recipe_id: str) -> None:
        blocked = self.state.setdefault("blocked_recipes", [])
        blocked[:] = [item for item in blocked if item != recipe_id]
        await self.async_save()

    def _record_suggestions(self, day: dict[str, Any]) -> None:
        rows = self.state.setdefault("suggestion_history", [])
        for recipe in day.get("suggestions", []):
            if not isinstance(recipe, dict) or not recipe.get("id"):
                continue
            rows.append(
                {
                    "date": day["date"],
                    "shown_on": date.today().isoformat(),
                    "recipe_id": recipe.get("id"),
                    "name": recipe.get("name"),
                }
            )
        self.state["suggestion_history"] = rows[-2500:]

    def _record_history(self, day: dict[str, Any]) -> None:
        selected = day.get("selected") or {}
        self.state.setdefault("history", []).append(
            {
                "date": day["date"],
                "recipe_id": selected.get("id"),
                "name": selected.get("name"),
            }
        )
        self.state["history"] = self.state["history"][-365:]

    async def async_import_url(self, url: str) -> dict[str, Any]:
        source_url = safe_http_url(url)
        if source_url is None:
            raise ValueError("invalid_url")
        session = async_get_clientsession(self.hass)
        async with session.get(
            source_url,
            timeout=20,
            headers={"User-Agent": "HomeAssistant SmartMealPlanner/1.1.8"},
        ) as response:
            response.raise_for_status()
            html = await response.text()
        recipe = extract_recipe(html, source_url)
        if not recipe:
            raise ValueError("recipe_not_found")
        imported = self.state.setdefault("imported_recipes", [])
        imported[:] = [item for item in imported if item.get("url") != source_url]
        imported.append(recipe)
        await self.async_save()
        return recipe

    async def async_refresh_internet(self) -> int:
        if not self.options[CONF_INTERNET_ENABLED]:
            raise ProviderError("provider_disabled")
        key = str(self.options.get(CONF_THEMEALDB_API_KEY, "")).strip()
        if not key:
            raise ProviderError("missing_api_key")
        provider = TheMealDBProvider(self.hass, key)
        rows = await provider.async_catalog()
        if not rows:
            raise ProviderError("empty_catalog")
        deleted_ids = set(self.state.get("deleted_internet_recipes", []))
        self.state["internet_recipes"] = [
            recipe for recipe in rows if recipe.get("id") not in deleted_ids
        ]
        self.state["internet_last_sync"] = datetime.now().isoformat(timespec="seconds")
        await self.async_save()
        return len(self.state["internet_recipes"])

    async def async_delete_recipe(self, recipe_id: str) -> None:
        recipe_id = str(recipe_id).strip()
        if not recipe_id:
            raise ValueError("invalid_recipe_id")
        if recipe_id in BUILTIN_RECIPE_MAP:
            raise ValueError("builtin_recipe_not_deletable")

        imported = self.state.setdefault("imported_recipes", [])
        internet = self.state.setdefault("internet_recipes", [])
        imported_match = next((item for item in imported if item.get("id") == recipe_id), None)
        internet_match = next((item for item in internet if item.get("id") == recipe_id), None)
        if imported_match is None and internet_match is None:
            raise ValueError("recipe_not_found")

        imported[:] = [item for item in imported if item.get("id") != recipe_id]
        internet[:] = [item for item in internet if item.get("id") != recipe_id]

        if internet_match is not None:
            deleted = self.state.setdefault("deleted_internet_recipes", [])
            if recipe_id not in deleted:
                deleted.append(recipe_id)

        self.state.setdefault("ratings", {}).pop(recipe_id, None)
        blocked = self.state.setdefault("blocked_recipes", [])
        blocked[:] = [item for item in blocked if item != recipe_id]
        history = self.state.setdefault("history", [])
        history[:] = [row for row in history if row.get("recipe_id") != recipe_id]
        suggestion_history = self.state.setdefault("suggestion_history", [])
        suggestion_history[:] = [
            row for row in suggestion_history if row.get("recipe_id") != recipe_id
        ]

        for week in self.state.setdefault("weeks", {}).values():
            for day in week.get("days", []):
                selected = day.get("selected")
                if isinstance(selected, dict) and selected.get("id") == recipe_id:
                    day["selected"] = None
                    day["manual"] = False
                    if day.get("locked"):
                        day["locked"] = False
                day["suggestions"] = [
                    item
                    for item in day.get("suggestions", [])
                    if not isinstance(item, dict) or item.get("id") != recipe_id
                ]

        await self.async_save()

    def _recipe_for_display(self, recipe: dict[str, Any] | None) -> dict[str, Any] | None:
        if not isinstance(recipe, dict):
            return recipe

        recipe_id = recipe.get("id")
        if recipe_id in BUILTIN_RECIPE_MAP:
            result = deepcopy(BUILTIN_RECIPE_MAP[recipe_id])
        else:
            result = deepcopy(recipe)

        for field in ("url", "youtube", "image"):
            result[field] = safe_http_url(result.get(field))

        details = result.get("ingredient_details")
        if isinstance(details, list) and details:
            base_servings = int(result.get("base_servings") or result.get("servings") or 2)
            target_servings = max(1, int(self.options["household_size"]))
            factor = target_servings / max(1, base_servings)
            result["ingredients"] = [
                format_ingredient_detail(detail, factor)
                for detail in details
                if isinstance(detail, dict) and detail.get("name")
            ]
            result["servings"] = target_servings
            result["base_servings"] = base_servings
        result["deletable"] = result.get("source_type") in {"imported", "themealdb"}
        result["blocked"] = recipe_id in self.state.get("blocked_recipes", [])
        return result

    def recipe_list(self, source_type: str = "all") -> list[dict[str, Any]]:
        allowed = {"all", "builtin", "imported", "themealdb"}
        if source_type not in allowed:
            raise ValueError("invalid_source_type")
        rows: list[dict[str, Any]] = []
        for recipe in self.all_recipes():
            if source_type != "all" and recipe.get("source_type") != source_type:
                continue
            displayed = self._recipe_for_display(recipe) or {}
            rows.append(
                {
                    "id": displayed.get("id"),
                    "name": displayed.get("name"),
                    "minutes": displayed.get("minutes"),
                    "tags": displayed.get("tags", []),
                    "source": displayed.get("source"),
                    "source_type": displayed.get("source_type"),
                    "image": displayed.get("image"),
                    "blocked": bool(displayed.get("blocked")),
                    "deletable": bool(displayed.get("deletable")),
                    "curated": bool(displayed.get("curated")),
                }
            )
        return sorted(rows, key=lambda item: str(item.get("name") or "").casefold())

    def recipe_by_id(self, recipe_id: str) -> dict[str, Any] | None:
        for recipe in self.all_recipes():
            if recipe.get("id") == recipe_id:
                return self._recipe_for_display(recipe)
        return None

    def snapshot(self) -> dict[str, Any]:
        week = deepcopy(self.get_week(0)) if self.state else {"days": []}
        for day in week.get("days", []):
            if day.get("selected"):
                day["selected"] = self._recipe_for_display(day["selected"])
            day["suggestions"] = [
                self._recipe_for_display(recipe) for recipe in day.get("suggestions", [])
            ]
        today = date.today().isoformat()
        selected_today = next(
            (day.get("selected") for day in week.get("days", []) if day.get("date") == today),
            None,
        )
        return {
            "integration": "smart_meal_planner",
            "week": week,
            "today": selected_today,
            "recipe_count": len(self.all_recipes()) if self.state else len(BUILTIN_RECIPES),
            "builtin_count": len(BUILTIN_RECIPES),
            "imported_count": len(self.state.get("imported_recipes", [])) if self.state else 0,
            "internet_count": len(self.state.get("internet_recipes", [])) if self.state else 0,
            "internet_last_sync": self.state.get("internet_last_sync") if self.state else None,
            "internet_enabled": bool(self.options[CONF_INTERNET_ENABLED]),
            "household_size": int(self.options["household_size"]),
            "generated_at": datetime.now().isoformat(timespec="seconds"),
        }
