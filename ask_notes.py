from pathlib import Path
import ollama

notes = (Path(__file__).parent / "notes.txt").read_text(encoding="utf-8")

rules = f"""You are a shop assistant. Use these notes:
{notes}

If the notes limit a service to one place or time, answer No and explain.
Example: Do you deliver to Zarqa? No, we only deliver inside Amman.
If the topic is not in the notes, say: I don't know."""

history = [{"role": "system", "content": rules}]

while True:
    text = input("You: ")

    if text.lower() == "bye":
        break

    history.append({"role": "user", "content": text})
    response = ollama.chat(model="llama3.2:3b", messages=history)
    reply = response["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    print("Bot:", reply)