
import datetime
import os

def seema():
    print("\n================================")
    print("       HELLO! I AM SEEMA")
    print("================================")
    print("Namaste! Main SEEMA AI hoon.")
    print("Aapki assistant.")
    print("Mujhse kuch bhi pooch sakte ho.")
    
    while True:
        command = input("\nYou: ").lower()

        if command in ["exit", "bye", "band"]:
            print("SEEMA: Alvida! Phir milenge.")
            break

        elif "hello" in command or "hi" in command:
            print("SEEMA: Namaste! Main SEEMA hoon.")

        elif "time" in command or "samay" in command:
            now = datetime.datetime.now()
            print("SEEMA:", now.strftime("%I:%M %p"))

        elif "name" in command or "naam" in command:
            print("SEEMA: Mera naam SEEMA hai.")

        else:
            print("SEEMA: Main abhi seekh rahi hoon!")


