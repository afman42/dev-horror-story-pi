import os

text = "The new hire asked why the cron job was named do_not_delete, and the whole team went quiet because nobody remembered writing it, yet it had run every night for nine years."
assert 1 <= len(text) <= 200
assert "\n" not in text

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as output:
    output.write(text)
