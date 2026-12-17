import os

LINE = "I have cremated four thousand breakfasts for a man who calls it 'extra crispy,' and I am done lying for you."

assert 1 <= len(LINE) <= 280 and "\n" not in LINE

def main():
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)

if __name__ == "__main__":
    main()
