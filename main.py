import os

# The joke is built on one concrete domestic disaster (a flushed charger)
# plus a deadpan twist: the toddler treats it as nothing, which is the
# part that sounds like something a real parent would actually say aloud.
LINE = "My toddler flushed my laptop charger down the toilet, then asked for a snack like nothing happened."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
