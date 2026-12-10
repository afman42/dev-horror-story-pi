import os

ENTRY_TEXT = "The new hire asked why the cron job was named do_not_delete, and the whole team went quiet because nobody remembered writing it, yet it had run every night for nine years."


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 200
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output:
        output.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
