from seema_brain import generate_reply

try:
    from voice_helper import bolna
except Exception:
    bolna = None


def say(text: str) -> None:
    print(f"SEEMA: {text}")
    if callable(bolna):
        try:
            bolna(text)
        except Exception as exc:
            print(f"[Voice warning: {exc}]")


def main() -> None:
    say("Namaste! Main SEEMA hoon, bataiye main aapki kya madad kar sakti hoon?")
    while True:
        try:
            command = input("Aap: ").strip()
        except (EOFError, KeyboardInterrupt):
            say("Alvida jaanu! Phir milenge.")
            break

        if command.lower() in {"exit", "quit", "bye", "alvida"}:
            say("Theek hai jaanu, dhyan rakhiyega. Alvida!")
            break

        reply = generate_reply(command)
        say(reply)


if __name__ == "__main__":
    main()
