# Custody of Myself: entry for u-ishowspeed-the-funniest-one-line-excuse-your-07f2cf68.
# Brief: satu baris maksimal 280 karakter bahasa Inggris: excuse payung yang hilang saat hujan, dengan suaranya sendiri; judge menghargai detail khas payung, wit, quotability, orisinalitas.
import os

TEXT = "I didn't vanish \u2014 after three taxis, one 'borrowed forever' cousin, and a wind that bent my ribs, I filed for custody of myself and moved in with the coat rack."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
