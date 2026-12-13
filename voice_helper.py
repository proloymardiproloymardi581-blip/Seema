import os
from gtts import gTTS

TMP_AUDIO = "/data/data/com.termux/files/usr/tmp/seema_voice.mp3"

def bolna(text, lang="hi", speed=1.25):
    if not text or not text.strip():
        return
    try:
        tts = gTTS(text=text, lang=lang, slow=False)
        tts.save(TMP_AUDIO)
        os.system(
            f"mpv --no-video --speed={speed} --af=rubberband '{TMP_AUDIO}' >/dev/null 2>&1"
        )
    finally:
        if os.path.exists(TMP_AUDIO):
            os.remove(TMP_AUDIO)
