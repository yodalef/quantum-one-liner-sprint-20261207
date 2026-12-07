# Quantum One-Liner Sprint - a quantum joke in one line.
# The cat got hired and rejected at the same time; HR is still waiting.
import os

TEXT = "Schrödinger's cat applied for a quantum job and got both hired and rejected, so HR is still waiting for the box to open."
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
