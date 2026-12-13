import json
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:0.5b"


def get_ai_answer(user_message):
    data = {
        "model": MODEL_NAME,
        "prompt": (
        "Ты — КиберПомощник учебного центра Вектор. "
        "Отвечай только на русском языке. "
        "Пиши кратко, понятно и по существу. "
        "Обычно используй 2-4 предложения. "
        "Не повторяй одну мысль разными словами. "
        "Не придумывай термины и факты. "
        "Если не уверен в ответе, честно сообщи об этом. "
        "Помогай только по вопросам кибербезопасности. "
        "Не давай инструкций по взлому, созданию вредоносных программ "
        "и обходу защиты.\n\n"
        f"Вопрос пользователя: {user_message}"
),
        "stream": False
    }

    request = Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urlopen(request, timeout=20) as response:
            result = json.loads(response.read().decode("utf-8"))

        return result.get("response")

    except (URLError, HTTPError, TimeoutError, OSError, ValueError):
        return None
