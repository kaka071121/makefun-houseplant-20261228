from pathlib import Path

ENTRY = "I hereby resign: you watered me with leftover coffee, called it love, and wondered why I gave up."

def main():
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
