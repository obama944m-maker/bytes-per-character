"""
MP049 - Character Encoding Explorer
FEE 3131 Module 5: Text as numbers: ASCII and UTF-8
Shows how many bytes different kinds of text take in UTF-8.
"""

import matplotlib.pyplot as plt

samples = {
    "English": "Hello World! This is a test.",
    "Kiswahili": "Habari yako? Mambo vipi, karibu sana!",
    "Kiswahili + accents": "Café na chai, asante sana.",
    "Emoji": "Hello 😀🚗❤️ Karibu! ☕🎓",
}

def analyze_text(name, text):
    print(f"\n{'=' * 60}")
    print(f"{name}: {text!r}")
    print(f"{'=' * 60}")
    print(f"{'Char':<6} {'Code point':<14} {'Decimal':<10} {'UTF-8 bytes':<22} {'# Bytes'}")
    print("-" * 60)

    total_bytes = 0
    non_ascii = []

    for char in text:
        code_point = ord(char)
        utf8_bytes = char.encode("utf-8")
        num_bytes = len(utf8_bytes)
        total_bytes += num_bytes
        bytes_hex = " ".join(f"{b:02X}" for b in utf8_bytes)
        print(f"{char!r:<6} U+{code_point:04X}       {code_point:<10} {bytes_hex:<22} {num_bytes}")
        if code_point > 127:
            non_ascii.append((char, code_point, num_bytes))

    avg = total_bytes / len(text) if text else 0
    print("-" * 60)
    print(f"Characters: {len(text)}")
    print(f"Total UTF-8 bytes: {total_bytes}")
    print(f"Average bytes per character: {avg:.2f}")

    if non_ascii:
        print("Non-ASCII characters:")
        for char, code_point, num_bytes in non_ascii:
            print(f"  {char!r}  U+{code_point:04X}  ({num_bytes} bytes)")
    else:
        print("Non-ASCII characters: none")

    return avg, total_bytes

def hand_checked_tests():
    print("\nHAND-CHECKED TESTS")
    print("-" * 60)
    assert ord("A") == 65
    assert len("A".encode("utf-8")) == 1
    print("'A' -> code point 65, 1 byte in UTF-8  [PASS]")
    assert len("é".encode("utf-8")) == 2
    print(f"'é' -> code point {ord('é')}, 2 bytes in UTF-8  [PASS]")

def wrong_encoding_demo():
    print(f"\n{'=' * 60}")
    print("WRONG ENCODING DEMO")
    print(f"{'=' * 60}")
    original = "Café na Habari"

    with open("wrong.txt", "w", encoding="latin-1") as f:
        f.write(original)
    print(f"Saved {original!r} using latin-1")

    try:
        with open("wrong.txt", "r", encoding="utf-8") as f:
            print("Read as UTF-8:", f.read())
    except UnicodeDecodeError as e:
        print(f"UnicodeDecodeError when reading as UTF-8: {e}")

    with open("wrong.txt", "r", encoding="utf-8", errors="replace") as f:
        print("Read as UTF-8 with errors='replace':", f.read())

    with open("wrong.txt", "r", encoding="latin-1") as f:
        print("Read correctly as latin-1:", f.read())

def compare_utf8_utf16():
    print(f"\n{'=' * 60}")
    print("STRETCH: UTF-8 vs UTF-16")
    print(f"{'=' * 60}")
    print(f"{'Sample':<24} {'Chars':<8} {'UTF-8':<8} {'UTF-16*':<8}")
    print("-" * 60)
    for name, text in samples.items():
        utf8_size = len(text.encode("utf-8"))
        utf16_size = len(text.encode("utf-16-le"))
        print(f"{name:<24} {len(text):<8} {utf8_size:<8} {utf16_size:<8}")
    print("* UTF-16LE, without BOM")

def make_plot(names, averages):
    plt.figure(figsize=(8, 5))
    bars = plt.bar(names, averages)
    plt.ylabel("Average bytes per character")
    plt.xlabel("Text sample")
    plt.title("MP049: Average UTF-8 Bytes per Character by Sample")
    plt.ylim(0, max(averages) * 1.25)
    for bar, value in zip(bars, averages):
        plt.text(bar.get_x() + bar.get_width() / 2, value + 0.03,
                 f"{value:.2f}", ha="center")
    plt.tight_layout()
    plt.savefig("plot.png", dpi=200)
    plt.show()
    print("\nPlot saved as plot.png")

def main():
    hand_checked_tests()
    names = []
    averages = []
    for name, text in samples.items():
        avg, _ = analyze_text(name, text)
        names.append(name)
        averages.append(avg)
    wrong_encoding_demo()
    compare_utf8_utf16()
    make_plot(names, averages)

if __name__ == "__main__":
    main()
