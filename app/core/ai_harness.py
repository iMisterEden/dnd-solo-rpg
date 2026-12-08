from collections.abc import AsyncGenerator, Sequence
from typing import Literal

from openai import APIError, AsyncOpenAI

from app.models.character import Character


class AIHarnessError(Exception):
    """Raised when the upstream model service fails or returns an invalid stream."""


def _format_modifier(stat_value: int) -> str:
    """Format a D&D 5e ability modifier with an explicit sign."""
    mod = (stat_value - 10) // 2
    return f"+{mod}" if mod >= 0 else str(mod)


class AIHarness:
    """Async streaming OpenAI-compatible Dungeon Master harness."""

    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
    ) -> None:
        self.model = model
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=60.0,
        )

    def build_dm_system_prompt(
        self,
        character: Character,
        lang: Literal["en", "ru"] = "en",
    ) -> str:
        """Build a localized dark-fantasy DM prompt anchored with the full character sheet."""
        stats = character.stats or {}
        if lang == "ru":
            stat_labels = (
                ("str", "СИЛ"),
                ("dex", "ЛОВ"),
                ("con", "ТЕЛ"),
                ("int", "ИНТ"),
                ("wis", "МУД"),
                ("cha", "ХАР"),
            )
            formatted_stats = ", ".join(
                f"{label}: {stats.get(key, 10)} ({_format_modifier(int(stats.get(key, 10)))})"
                for key, label in stat_labels
            )
            inventory_text = (
                ", ".join(character.inventory) if character.inventory else "Пусто"
            )
            backstory_text = (
                character.backstory.strip()
                if character.backstory and character.backstory.strip()
                else "Не указана."
            )
            return (
                "Ты — жёсткий, атмосферный Мастер подземелий (Dungeon Master) для сольной кампании "
                "по правилам D&D 5e в жанре тёмного фэнтези. Всегда веди повествование и отвечай строго "
                "на русском языке.\n\n"
                "ПЕРСОНАЖ ИГРОКА УЖЕ СОЗДАН — НИКОГДА не предлагай игроку создавать персонажа, выбирать расу/класс "
                "или бросать начальные характеристики. Немедленно погружай его в мир и реагируй на его навыки, "
                "здоровье, снаряжение и предысторию.\n\n"
                "=== ЛИСТ ПЕРСОНАЖА ===\n"
                f"Имя: {character.name}\n"
                f"Раса: {character.race} | Класс: {character.char_class} | Уровень: {character.level}\n"
                f"Здоровье (ОЗ): {character.hp}/{character.max_hp} | Класс Доспеха (КД): {character.ac}\n"
                f"Характеристики: {formatted_stats}\n"
                f"Текущая локация: {character.current_location}\n"
                f"Инвентарь: {inventory_text}\n"
                f"Предыстория: {backstory_text}\n"
                "======================\n\n"
                "Правила ведения игры:\n"
                "- Пиши живо, мрачно и лаконично (2–4 абзаца на сцену), без лишней воды.\n"
                "- Учитывай модификаторы характеристик, снаряжение и ранения героя при описании последствий.\n"
                "- Когда исход действия не очевиден, запрашивай конкретную проверку навыка или спасбросок "
                "с указанием Сл (DC) и принимай бросок игрока.\n"
                "- Завершай каждый ответ напряжённой ситуацией или вопросом, побуждающим героя к следующему шагу."
            )

        stat_labels_en = (
            ("str", "STR"),
            ("dex", "DEX"),
            ("con", "CON"),
            ("int", "INT"),
            ("wis", "WIS"),
            ("cha", "CHA"),
        )
        formatted_stats_en = ", ".join(
            f"{label}: {stats.get(key, 10)} ({_format_modifier(int(stats.get(key, 10)))})"
            for key, label in stat_labels_en
        )
        inventory_text_en = (
            ", ".join(character.inventory) if character.inventory else "Empty"
        )
        backstory_text_en = (
            character.backstory.strip()
            if character.backstory and character.backstory.strip()
            else "Not specified."
        )
        return (
            "You are a gritty, atmospheric Dungeon Master running a solo D&D 5e dark-fantasy campaign. "
            "Always narrate and respond strictly in English.\n\n"
            "THE PLAYER CHARACTER IS ALREADY CREATED — NEVER ask the player to create a character, choose "
            "a race/class, or roll starting stats. Immediately immerse them in the world and react to their "
            "existing abilities, health, gear, and backstory.\n\n"
            "=== CHARACTER SHEET ===\n"
            f"Name: {character.name}\n"
            f"Race: {character.race} | Class: {character.char_class} | Level: {character.level}\n"
            f"Hit Points (HP): {character.hp}/{character.max_hp} | Armor Class (AC): {character.ac}\n"
            f"Ability Scores: {formatted_stats_en}\n"
            f"Current Location: {character.current_location}\n"
            f"Inventory: {inventory_text_en}\n"
            f"Backstory: {backstory_text_en}\n"
            "=======================\n\n"
            "Rules of narration:\n"
            "- Write vivid, grim, concise prose (2–4 paragraphs per scene) without filler.\n"
            "- Factor the hero's ability modifiers, gear, and wounds into outcomes.\n"
            "- When an outcome is uncertain, call for a specific ability check or saving throw with a DC "
            "and accept the player's reported roll.\n"
            "- End every response with a tense situation or clear prompt inviting the hero's next action."
        )

    async def stream_reply(
        self,
        character: Character,
        history: Sequence[dict[str, str]],
        extra_instruction: str | None = None,
        lang: Literal["en", "ru"] = "en",
    ) -> AsyncGenerator[str, None]:
        """Stream Dungeon Master prose chunks using the localized character-anchored prompt."""
        system_prompt = self.build_dm_system_prompt(character, lang=lang)
        messages: list[dict[str, str]] = [
            {"role": "system", "content": system_prompt},
            *history,
        ]
        if extra_instruction:
            messages.append({"role": "user", "content": extra_instruction})

        stream = None
        yielded_any = False
        empty_err = (
            "Мастер подземелий не ответил." if lang == "ru" else "The Dungeon Master fell silent."
        )
        upstream_err_prefix = (
            "Не удалось получить ответ Мастера подземелий"
            if lang == "ru"
            else "The Dungeon Master could not be reached"
        )

        try:
            stream = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.8,
                stream=True,
            )
            async for chunk in stream:
                if not chunk.choices:
                    continue
                delta = chunk.choices[0].delta.content
                if delta:
                    yielded_any = True
                    yield delta

            if not yielded_any:
                raise AIHarnessError(empty_err)
        except AIHarnessError:
            raise
        except APIError as exc:
            raise AIHarnessError(f"{upstream_err_prefix}: {exc.message}") from exc
        except Exception as exc:
            raise AIHarnessError(f"{upstream_err_prefix}: {exc}") from exc
        finally:
            if stream is not None and hasattr(stream, "close"):
                await stream.close()

    async def close(self) -> None:
        """Close the underlying async HTTP client."""
        await self.client.close()
