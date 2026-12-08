from collections.abc import AsyncGenerator, Sequence

from openai import APIError, AsyncOpenAI

from app.models.character import Character


class AIHarnessError(Exception):
    """Raised when the upstream LLM provider fails or returns an invalid stream."""


def _format_modifier(stat_value: int) -> str:
    """Format a D&D 5e ability modifier with an explicit sign."""
    mod = (stat_value - 10) // 2
    return f"+{mod}" if mod >= 0 else str(mod)


class AIHarness:
    """Async streaming OpenAI-compatible wrapper targeting Polza.ai and GLM-5.3-flash."""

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

    def build_dm_system_prompt(self, character: Character) -> str:
        """Build the Russian dark-fantasy DM system prompt anchored with full character sheet."""
        stats = character.stats or {}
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
            "Ты — жёсткий, атмосферный Мастер Подземелий (Dungeon Master) для сольной кампании "
            "по правилам D&D 5e в жанре тёмного фэнтези. Всегда веди повествование на русском языке.\n\n"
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

    async def stream_reply(
        self,
        character: Character,
        history: Sequence[dict[str, str]],
        extra_instruction: str | None = None,
    ) -> AsyncGenerator[str, None]:
        """Stream assistant text chunks from Polza.ai using the character-anchored prompt."""
        system_prompt = self.build_dm_system_prompt(character)
        messages: list[dict[str, str]] = [
            {"role": "system", "content": system_prompt},
            *history,
        ]
        if extra_instruction:
            messages.append({"role": "user", "content": extra_instruction})

        stream = None
        yielded_any = False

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
                raise AIHarnessError("LLM вернула пустой ответ.")
        except AIHarnessError:
            raise
        except APIError as exc:
            raise AIHarnessError(f"Ошибка LLM-провайдера: {exc.message}") from exc
        except Exception as exc:
            raise AIHarnessError(f"Сбой при потоковой генерации ответа: {exc}") from exc
        finally:
            if stream is not None and hasattr(stream, "close"):
                await stream.close()

    async def close(self) -> None:
        """Close the underlying async HTTP client."""
        await self.client.close()
