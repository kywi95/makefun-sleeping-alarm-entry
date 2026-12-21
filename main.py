"""Entry untuk bounty Funniest Excuse for Sleeping Through Your Alarm."""

# Joke-nya: alarm tidak diabaikan, melainkan salah ditafsirkan sebagai
# latihan kebakaran di dalam mimpi — jadi respons "aman"-nya justru
# mengungsi makin dalam ke tidur, bukan bangun. Punchline di akhir.
# Revisi: frasa "evacuated deeper" dipertahankan sebagai beat terakhir
# karena kontras evakuasi vs tidur adalah inti lucunya.
ENTRY = (
    "My alarm rang, but I thought it was my dream's fire drill, "
    "so I evacuated deeper into sleep."
)

MAX_CHARS = 120


def main() -> None:
    assert "\n" not in ENTRY, "Entry must be a single line."
    assert len(ENTRY) <= MAX_CHARS, f"Entry exceeds {MAX_CHARS} characters."
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
