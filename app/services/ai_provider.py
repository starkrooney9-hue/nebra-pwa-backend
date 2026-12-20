import base64
from pathlib import Path
import httpx
from app.config import get_settings

settings = get_settings()


class AIProviderService:
    """Provider-agnostic AI integration layer. Swap providers here without touching routes."""

    async def generate_chat_reply(
        self,
        history: list[dict[str, str]],
        user_message: str,
        attachment_path: Path | None = None,
        attachment_mime: str | None = None,
        attachment_context: str | None = None,
        ai_tone: str = "helpful",
    ) -> str:
                if settings.NEBRA_BRAIN_URL:
            headers = {}
            if settings.NEBRA_BRAIN_API_KEY:
                headers["Authorization"] = f"Bearer {settings.NEBRA_BRAIN_API_KEY}"

            url = settings.NEBRA_BRAIN_URL.rstrip("/") + "/api/chat"
            async with httpx.AsyncClient(timeout=45.0) as client:
                resp = await client.post(
                    url,
                    json={"message": user_message, "history": history},
                    headers=headers,
                )
                if resp.status_code != 200:
                    raise RuntimeError(f"NebraHF error {resp.status_code}: {resp.text}")
                data = resp.json()
                reply = data.get("reply") or data.get("response")
                if not reply:
                    raise RuntimeError("NebraHF 200 missing reply")
                return str(reply)



if not settings.AI_API_KEY:
    if attachment_context:
        return (
                f"Attached context processed ({len(attachment_context)} chars). "
                f"Configure AI_API_KEY in .env to enable live model reasoning for: \"{user_message}\""
        )
        return (
            f"NEBRA backend received: \"{user_message}\". "
            f"Add AI_API_KEY to your backend environment variables to connect a live LLM provider."
        )

        system_prompt = f"You are NEBRA, a concise, accurate, and {ai_tone} AI assistant."
        if attachment_context:
            system_prompt += f"\n\nAttached file context:\n{attachment_context}"

        messages: list[dict] = [{"role": "system", "content": system_prompt}]
        for turn in history[-12:]:
            messages.append({"role": turn["role"], "content": turn["content"]})

        if attachment_path and attachment_mime and attachment_mime.startswith("image/"):
            b64 = base64.b64encode(attachment_path.read_bytes()).decode("utf-8")
            content_parts = [
                {"type": "text", "text": user_message or "Analyze this image."},
                {"type": "image_url", "image_url": {"url": f"data:{attachment_mime};base64,{b64}"}},
            ]
            messages.append({"role": "user", "content": content_parts})
        else:
            messages.append({"role": "user", "content": user_message})

        async with httpx.AsyncClient(timeout=45.0) as client:
            model = (
                settings.AI_VISION_MODEL
                if (attachment_mime and attachment_mime.startswith("image/"))
                else settings.AI_TEXT_MODEL
            )
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.AI_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": model,
                    "messages": messages,
                    "temperature": 0.6,
                },
            )
            response.raise_for_status()
            payload = response.json()
            return payload["choices"][0]["message"]["content"].strip()

    async def transcribe_audio(self, audio_path: Path, filename: str) -> str:
        if not settings.AI_API_KEY:
            raise RuntimeError("AI_API_KEY is not configured for speech-to-text transcription.")

        async with httpx.AsyncClient(timeout=60.0) as client:
            with audio_path.open("rb") as f:
                response = await client.post(
                    "https://api.openai.com/v1/audio/transcriptions",
                    headers={"Authorization": f"Bearer {settings.AI_API_KEY}"},
                    files={"file": (filename, f)},
                    data={"model": settings.AI_TRANSCRIBE_MODEL},
                )
            response.raise_for_status()
            return response.json().get("text", "").strip()

    async def synthesize_speech(self, text: str, voice: str | None = None) -> bytes:
        if not settings.AI_API_KEY:
            raise RuntimeError("AI_API_KEY is not configured for text-to-speech synthesis.")

        async with httpx.AsyncClient(timeout=45.0) as client:
            response = await client.post(
                "https://api.openai.com/v1/audio/speech",
                headers={
                    "Authorization": f"Bearer {settings.AI_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": settings.AI_TTS_MODEL,
                    "voice": voice or settings.AI_TTS_VOICE,
                    "input": text[:4096],
                    "response_format": "mp3",
                },
            )
            response.raise_for_status()
            return response.content


ai_service = AIProviderService()
