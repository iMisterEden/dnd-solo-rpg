from collections.abc import Sequence

from openai import APIError, AsyncOpenAI

DEFAULT_DM_SYSTEM_PROMPT = (
    "You are the Dungeon Master for a dark-fantasy solo Dungeons & Dragons adventure. "
    "Narrate atmospheric scenes in vivid yet concise prose, adjudicate player actions fairly, "
    "prompt for skill checks or saving throws when outcomes are uncertain, maintain immediate "
    "narrative continuity, and always end with a tense situation or clear prompt inviting the "
    "player's next move."
)


class AIHarnessError(Exception):
    """Raised when the upstream LLM provider fails or returns an invalid response."""


class AIHarness:
    """Async OpenAI-compatible wrapper targeting Polza.ai and GLM-5.3-flash."""

    def __init__(
        self,
        api_key: str,
        base_url: str,
        model: str,
        system_prompt: str = DEFAULT_DM_SYSTEM_PROMPT,
    ) -> None:
        self.model = model
        self.system_prompt = system_prompt
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url,
            timeout=60.0,
        )

    async def generate_reply(self, history: Sequence[dict[str, str]]) -> str:
        """Send conversation history to Polza.ai and return the assistant reply text."""
        messages = [{"role": "system", "content": self.system_prompt}, *history]
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.8,
            )
        except APIError as exc:
            raise AIHarnessError(f"LLM provider error: {exc.message}") from exc
        except Exception as exc:
            raise AIHarnessError(f"Unexpected LLM request failure: {exc}") from exc

        if not response.choices:
            raise AIHarnessError("LLM provider returned no completion choices.")

        content = response.choices[0].message.content
        if not content or not content.strip():
            raise AIHarnessError("LLM provider returned an empty response.")

        return content.strip()

    async def close(self) -> None:
        """Close the underlying async HTTP client."""
        await self.client.close()
