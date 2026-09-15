import time
import requests

from ai.providers.ollama.config import load_config


class OllamaClient:
    """
    Low-level client for local Ollama.

    ELIRA uses Ollama locally through:
        http://localhost:11434/api/chat
    """

    def __init__(self):

        self.config = load_config()

        self.base_url = self.config.base_url

    def chat(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
    ):

        start_time = time.perf_counter()

        # =====================================================
        # FORCE FINAL ANSWER ONLY
        # =====================================================

        final_prompt = (
            "Return ONLY the final answer.\n"
            "Do NOT provide reasoning.\n"
            "Do NOT provide analysis.\n"
            "Do NOT explain your answer.\n"
            "Do NOT describe your thinking.\n"
            "Do NOT include phrases such as "
            "'The user wants', 'Let me think', or 'First'.\n\n"
            "USER REQUEST:\n"
            + prompt
        )

        payload = {
            "model": model,

            "messages": [
                {
                    "role": "user",
                    "content": final_prompt
                }
            ],

            "stream": False,

            # Qwen3 supports disabling thinking.
            "think": False,

            "options": {
                "temperature": temperature,
                "num_predict": max_tokens
            }
        }

        # =====================================================
        # SEND REQUEST TO OLLAMA
        # =====================================================

        try:

            response = requests.post(
                f"{self.base_url}/api/chat",
                json=payload,
                timeout=300
            )

        except requests.RequestException as error:

            raise RuntimeError(
                f"Ollama connection failed: {error}"
            )

        latency = (
            time.perf_counter()
            - start_time
        )

        # =====================================================
        # HTTP ERROR
        # =====================================================

        if response.status_code >= 400:

            try:

                error_data = response.json()

            except Exception:

                error_data = response.text

            raise RuntimeError(
                f"Ollama HTTP "
                f"{response.status_code}: "
                f"{error_data}"
            )

        # =====================================================
        # JSON RESPONSE
        # =====================================================

        try:

            data = response.json()

        except Exception as error:

            raise RuntimeError(
                f"Ollama returned invalid JSON: {error}"
            )

        # =====================================================
        # MESSAGE
        # =====================================================

        message = data.get(
            "message",
            {}
        )

        if not isinstance(
            message,
            dict
        ):

            raise RuntimeError(
                "Ollama returned an invalid message."
            )

        # =====================================================
        # FINAL CONTENT ONLY
        # =====================================================

        text = message.get(
            "content",
            ""
        )

        if not text:

            raise RuntimeError(
                "Ollama returned no final content."
            )

        text = text.strip()

        if not text:

            raise RuntimeError(
                "Ollama returned empty final content."
            )

        # =====================================================
        # TOKEN USAGE
        # =====================================================

        prompt_tokens = data.get(
            "prompt_eval_count",
            0
        ) or 0

        completion_tokens = data.get(
            "eval_count",
            0
        ) or 0

        total_tokens = (
            prompt_tokens
            +
            completion_tokens
        )

        # =====================================================
        # FINISH REASON
        # =====================================================

        done_reason = data.get(
            "done_reason",
            "stop"
        )

        # =====================================================
        # RETURN
        # =====================================================

        return {
            "text": text,

            "model": data.get(
                "model",
                model
            ),

            "latency": latency,

            "prompt_tokens": prompt_tokens,

            "completion_tokens": completion_tokens,

            "total_tokens": total_tokens,

            "finish_reason": done_reason
        }