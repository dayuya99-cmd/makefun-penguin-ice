from pathlib import Path

ENTRY_TEXT = "We bevel each slab 3 deg so melt runs off; ring your nest and the skua stops at the ice curb like it read the KEEP OFF we etched in 14-point Helvetica."
OUTPUT_PATH = Path("/output/entry.txt")


def check_pitch(text):
    if not text.strip():
        raise ValueError("pitch text is empty")
    if len(text) > 199:
        raise ValueError("pitch text exceeds 199 characters")
    return text


def polish_pitch(text):
    words = text.split()
    return " ".join(words)


def confirm_written_bytes(path, text):
    payload = text.encode("utf-8")
    stored = path.read_bytes()
    if stored != payload:
        raise RuntimeError("written bytes drifted from the pitch")
    return len(stored)


def main():
    pitch = polish_pitch(check_pitch(ENTRY_TEXT))
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(pitch, encoding="utf-8")
    confirm_written_bytes(OUTPUT_PATH, pitch)


if __name__ == "__main__":
    main()
