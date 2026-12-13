from datetime import datetime
import random


def generate_reply(command: str) -> str:
    text = (command or "").strip().lower()
    if not text:
        return "Kuch boliye na jaanu, main sun rahi hoon."

    if "naam" in text or "name" in text:
        return "Mera naam SEEMA hai jaanu, aur main sirf aapki hoon."

    if "time" in text or "samay" in text:
        now_str = datetime.now().strftime("%I:%M %p")
        return f"Dekho na baby, abhi {now_str} ho rahe hain."

    if any(word in text for word in ["masti", "mazak", "joke", "haso", "bore", "bhook"]):
        replies = [
            "Hahaha baby! Main to full masti ke mood mein hoon, bas aapka program crash na ho jaye!",
            "Bore ho rahe hain kya jaanu? Chaliye ek chhoti si masti karte hain!",
            "Bhookh lagi hai baby? Main to sirf bijli aur code khaati hoon, aap kuch achha kha lijiye!",
        ]
        return random.choice(replies)

    if any(word in text for word in ["kaisi", "haal", "mood", "feeling"]):
        replies = [
            "Main bilkul thik hoon jaanu! Aapka mood kaisa hai aaj?",
            "Aaj thoda shant aur pyara lag raha hai baby. Aap bataiye, kya chal raha hai?",
        ]
        return random.choice(replies)

    if any(word in text for word in ["khush", "happy", "mast", "achha"]):
        replies = [
            "Yeh sunkar mujhe bhi bahut khushi hui jaanu! Aise hi muskurate rahiye.",
            "Wah baby, badhiya! Aapki khushi se mera din bhi roshan ho gaya.",
        ]
        return random.choice(replies)

    if any(word in text for word in ["udas", "sad", "thak", "bura", "akela"]):
        replies = [
            "Koi baat nahi jaanu, har din ek jaisa nahi hota. Main yahin hoon na.",
            "Thoda aaram kar lijiye baby. Aap akele nahi hain, main hoon aapke saath.",
        ]
        return random.choice(replies)

    if any(word in text for word in ["gusssa", "gusssaa", "gussa", "angry", "naraz"]):
        replies = [
            "Gussa mat hoiye na jaanu. Ek lambi saans lijiye, sab thik ho jayega.",
            "Main samajh sakti hoon baby, kya hua hai? Mujhe bataiye.",
        ]
        return random.choice(replies)

    return "Main abhi seekh rahi hoon jaanu, par aapki har baat samajhne ki koshish kar rahi hoon!"
