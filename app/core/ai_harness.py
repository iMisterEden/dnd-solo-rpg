from collections.abc import AsyncGenerator, Sequence

from openai import APIError, AsyncOpenAI
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.character import CharacterState
from app.schemas.character import CharacterStateSeed


class AIHarnessError(Exception):
    """Raised when the upstream LLM provider fails or returns an invalid stream."""


async def get_or_create_character_state(
    db: AsyncSession,
    session_id: str,
    seed: CharacterStateSeed | None = None,
) -> CharacterState:
    """Fetch CharacterState for a session, or seed a default state if absent."""
    stmt = select(CharacterState).where(CharacterState.session_id == session_id)
    result = await db.execute(stmt)
    state = result.scalar_one_or_none()
    if state is not None:
        return state

    defaults = seed or CharacterStateSeed()
    state = CharacterState(
        session_id=session_id,
        name=defaults.name,
        hp=defaults.hp,
        inventory=list(defaults.inventory),
        current_location=defaults.current_location,
    )
    db.add(state)
    try:
        await db.commit()
    except IntegrityError:
        await db.rollback()
        retry = await db.execute(stmt)
        existing = retry.scalar_one()
        return existing

    await db.refresh(state)
    return state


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

    async def build_system_prompt(self, db: AsyncSession, session_id: str) -> str:
        """Build a dynamic DM anchor system prompt from the session's CharacterState."""
        state = await get_or_create_character_state(db, session_id)
        inventory_str = ", ".join(state.inventory) if state.inventory else "Empty"
        return (
            f"[System] You are the DM. Player: {state.name}, HP: {state.hp}, "
            f"Inventory: {inventory_str}. Location: {state.current_location}. "
            "Narrate a dark-fantasy solo Dungeons & Dragons adventure in vivid yet concise prose. "
            "Respect the player's current HP, inventory, and location at all times, prompt for "
            "skill checks or saving throws when outcomes are uncertain, and end every reply with "
            "a clear situation inviting the player's next move."
        )

    async def generate_reply(
        self,
        db: AsyncSession,
        session_id: str,
        history: Sequence[dict[str, str]],
    ) -> AsyncGenerator[str, None]:
        """Stream assistant text chunks from Polza.ai with dynamic character context."""
        system_prompt = await self.build_system_prompt(db, session_id)
        messages = [{"role": "system", "content": system_prompt}, *history]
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
                raise AIHarnessError("LLM provider returned an empty stream.")
        except AIHarnessError:
            raise
        except APIError as exc:
            raise AIHarnessError(f"LLM provider error: {exc.message}") from exc
        except Exception as exc:
            raise AIHarnessError(f"Unexpected LLM streaming failure: {exc}") from exc
        finally:
            if stream is not None and hasattr(stream, "close"):
                await stream.close()

    async def close(self) -> None:
        """Close the underlying async HTTP client."""
        await self.client.close()
