"""Fridge writes a dating profile, written to entry.txt at runtime."""
import os

LINE = "Emotionally available at 3 a.m., keeps things fresh, will hold your leftovers and your secrets — but he still opens me more than he opens up."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
