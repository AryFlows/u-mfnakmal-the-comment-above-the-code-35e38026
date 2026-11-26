import os

# The comment above the code: one line, at most 200 characters.
LINE = "// The tests pass because the test data is wrong in exactly the same way the code is."

MAX_CHARS = 200

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

if __name__ == "__main__":
    main()
