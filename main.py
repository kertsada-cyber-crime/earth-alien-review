"""Earth, Reviewed by a Polite Alien.

One-sentence travel review of Earth, written by a polite, confused
alien tourist. Writes the line to /output/entry.txt.
"""

LINE = (
    # One specific, warm observation per clause: apologising to
    # furniture, queuing for unseen things, waving at strangers.
    # No stock alien gags (probes, tentacles, abductions); the joke
    # is a polite guest misreading ordinary human life.
    "Five stars: the locals apologise to chairs they bump into, "
    "queue for things they cannot see, and wave at strangers "
    "\u2014 I understood nothing, and I loved it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"gate: {len(text)} chars, need 1-160"
    assert text == text.strip() and "\n" not in text
    assert text.count(".") == 1 and text.endswith(".")
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
