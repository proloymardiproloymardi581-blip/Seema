from datetime import datetime
import asyncio
import subprocess
import edge_tts

VOICE = "hi-IN-SwaraNeural"
VOICE_RATE = "+12%"
VOICE_PITCH = "+2Hz"
AUDIO_FILE = "seema_reply.mp3"

async def _save_speech(text: str):
    communicate = edge_tts.Communicate(text, VOICE, rate=VOICE_RATE, pitch=VOICE_PITCH)
    await communicate.save(AUDIO_FILE)

def speak(text: str):
    if not text or not text.strip():
        return
    try:
        asyncio.run(_save_speech(text))
        subprocess.run(["mpv", "--no-video", "--really-quiet", AUDIO_FILE], check=False)
    except Exception as e:
        print(f"[वॉइस एरर: {e}]")

import json
import os
import requests

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"


def load_persona(path: str = "persona.txt") -> str:
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return f.read().strip()
    return "तुम Seema हो—एक मददगार, सहज और इंसानी अंदाज़ में बात करने वाली AI असिस्टेंट।"


def load_memory(path: str = "memory.json") -> list:
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except (json.JSONDecodeError, OSError):
            pass
    return []


def save_memory(history: list, path: str = "memory.json") -> None:
    trimmed = history[-30:]
    with open(path, "w", encoding="utf-8") as f:
        json.dump(trimmed, f, ensure_ascii=False, indent=2)


def build_contents(history: list, user_message: str) -> list:
    contents = []
    for item in history:
        role = item.get("role")
        text = item.get("text", "")
        if role in ("user", "model") and text:
            contents.append({
                "role": role,
                "parts": [{"text": text}],
            })
    contents.append({
        "role": "user",
        "parts": [{"text": user_message}],
    })
    return contents


def ask_gemini(api_key: str, persona: str, history: list, user_message: str) -> str:
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": api_key,
    }
    payload = {
        "system_instruction": {
            "parts": [{
                "text": (
                    f"{persona}\n\n"
                    f"[वर्तमान समय और तारीख: {datetime.now().strftime('%A, %d %B %Y, %I:%M %p')}. "
                    f"जब यूज़र समय या तारीख पूछे, तो इसी वर्तमान समय और तारीख के आधार पर सही उत्तर दें।]"
                )
            }]
        },
        "contents": build_contents(history, user_message),
        "generationConfig": {
            "temperature": 0.8,
        },
    }
    resp = requests.post(API_URL, headers=headers, json=payload, timeout=60)
    resp.raise_for_status()
    data = resp.json()

    candidates = data.get("candidates", [])
    if not candidates:
        return ""
    parts = candidates[0].get("content", {}).get("parts", [])
    return "".join(p.get("text", "") for p in parts if "text" in p)


def chat_loop() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        print("त्रुटि: GEMINI_API_KEY सेट नहीं है।")
        print('कृपया चलाएँ: export GEMINI_API_KEY="आपकी_API_KEY"')
        return

    persona = load_persona()
    history = load_memory()

    print("Seema तैयार है! (निकलने के लिए 'exit' लिखें, याददाश्त साफ़ करने के लिए 'clear')\n")

    while True:
        user_input = input("आप: ").strip()
        if not user_input:
            continue

        if user_input.lower() in ("exit", "quit"):
            print("Seema: ठीक है, फिर मिलते हैं! अपना ध्यान रखना।")
            break

        if user_input.lower() == "clear":
            history = []
            save_memory(history)
            print("Seema: पुरानी बातचीत की याददाश्त साफ़ कर दी है।\n")
            continue

        try:
            reply = ask_gemini(api_key, persona, history, user_input)
            print(f"\nSeema: {reply}\n")
            speak(reply)
            history.append({"role": "user", "text": user_input})
            history.append({"role": "model", "text": reply})
            save_memory(history)
        except requests.HTTPError as e:
            print(f"\nAPI त्रुटि: {e}\n{e.response.text if e.response is not None else ''}\n")
        except Exception as e:
            print(f"\nत्रुटि: {e}\n")


if __name__ == "__main__":
    chat_loop()
