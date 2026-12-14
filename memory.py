import json
import os
from datetime import datetime

MEMORY_FILE = "seema_memory.json"


def init_memory():
    if not os.path.exists(MEMORY_FILE):
        data = {
            "profile": {
                "assistant_name": "Seema",
                "user_name": "Proloy Mardi",
                "likes": [],
                "dislikes": []
            },
            "memories": [],
            "mood_history": []
        }
        save_memory(data)
    return load_memory()


def load_memory():
    with open(MEMORY_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_memory(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def remember(text, category="general", importance=3):
    data = load_memory()
    entry = {
        "id": len(data["memories"]) + 1,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "category": category,
        "importance": importance,
        "text": text
    }
    data["memories"].append(entry)
    save_memory(data)
    return entry


def record_mood(mood, note=""):
    data = load_memory()
    data["mood_history"].append({
        "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "mood": mood,
        "note": note
    })
    save_memory(data)


def add_preference(item, pref_type="like"):
    """pref_type: 'like' या 'dislike'"""
    data = load_memory()
    key = "likes" if pref_type == "like" else "dislikes"
    if item not in data["profile"][key]:
        data["profile"][key].append(item)
        save_memory(data)
    return data["profile"][key]


def search_memories(keyword="", category=None, limit=5):
    data = load_memory()
    kw = keyword.strip().lower()
    results = []

    for item in data["memories"]:
        match_kw = (not kw) or (kw in item["text"].lower()) or (kw in item["category"].lower())
        match_cat = (not category) or (item["category"].lower() == category.lower())
        if match_kw and match_cat:
            results.append(item)

    results.sort(key=lambda x: (x["importance"], x["time"]), reverse=True)
    return results[:limit]


def show_memories(limit=5):
    items = search_memories(limit=limit)
    for item in items:
        print(f"#{item['id']} [{item['category']} | imp={item['importance']}] {item['text']} ({item['time']})")


if __name__ == "__main__":
    init_memory()
    add_preference("long-term memory building", "like")
    matches = search_memories("मेमोरी")
    print(f"मिली हुई यादें: {len(matches)}")
    show_memories()
