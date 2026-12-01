import os

LINE = "It's 2 AM and you've opened me four times — clearly the answer is the leftover cake; diets, like my light bulb, work better in the dark and unexamined."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Your Fridge's Worst Advice (final)
