"""Rule-based starter bot; demonstrates explicit rules vs learned behavior."""
def reply(message: str) -> str:
    text = message.lower().strip()
    if not text:
        return "Silakan tulis pesan."
    if any(word in text for word in ("halo", "hai", "hello")):
        return "Halo! Saya TAQ AI versi aturan sederhana."
    if "python" in text:
        return "Python adalah bahasa pemrograman; topik apa yang ingin Anda pelajari?"
    if text in {"keluar", "exit", "quit"}:
        return "Sampai jumpa!"
    return "Saya belum punya aturan untuk pertanyaan itu."


if __name__ == "__main__":
    while True:
        answer = reply(input("Kamu: "))
        print("Bot:", answer)
        if answer == "Sampai jumpa!":
            break
