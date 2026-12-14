from memory import init_memory, remember, record_mood, add_preference, search_memories


def generate_reply(user_text):
    text = user_text.strip()
    lower = text.lower()

    if lower.startswith("याद रखो:") or lower.startswith("remember:"):
        note = text.split(":", 1)[1].strip()
        if note:
            remember(note, category="chat", importance=4)
            return f"ठीक है, मैंने यह बात दिल में सहेज ली: \"{note}\""
        return "क्या याद रखना है, वह भी बताइए।"

    if lower.startswith("पसंद:") or lower.startswith("like:"):
        pref = text.split(":", 1)[1].strip()
        if pref:
            add_preference(pref, "like")
            return f"अच्छा, तो आपको \"{pref}\" पसंद है—मैं इसे याद रखूँगी।"
        return "किस चीज़ की पसंद जोड़नी है, बताइए।"

    if "मूड" in lower or "mood" in lower or "थक" in lower or "अच्छा लग" in lower or "खुश" in lower:
        mood_tag = "tired" if "थक" in lower else "attentive"
        record_mood(mood_tag, text)
        if mood_tag == "tired":
            return "लगता है आप थक गए हैं। थोड़ा आराम कर लीजिए, मैं यहीं हूँ।"
        return "मैं आपकी भावना समझ रही हूँ। बताइए, अभी कैसा महसूस कर रहे हैं?"

    matches = search_memories(text, limit=1)
    if matches:
        m = matches[0]
        return f"मुझे इससे जुड़ी एक पुरानी बात याद आई: \"{m['text']}\"। आप इसी बारे में बात करना चाहते हैं?"

    return "मैं सुन रही हूँ। आप चाहें तो कोई बात 'याद रखो: ...' कहकर सहेज सकते हैं या सीधे बातचीत जारी रख सकते हैं।"


def start_chat():
    init_memory()
    print("सीमा तैयार है। (बाहर निकलने के लिए 'exit' या 'bye' लिखें)")
    while True:
        try:
            user_input = input("\nआप: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nसीमा: ठीक है, फिर मिलते हैं।")
            break

        if not user_input:
            continue
        if user_input.lower() in ("exit", "bye", "quit"):
            print("सीमा: अपना ख्याल रखिएगा, फिर बात करते हैं।")
            break

        reply = generate_reply(user_input)
        print(f"सीमा: {reply}")


if __name__ == "__main__":
    start_chat()
