"""Save the Oversalted Soup: writes the rescue plan to /output/entry.txt."""

import os

TEXT = """1. Ladle 40% of the soup (about 1.5 litres from a 4-litre pot) into a container to freeze as salty stock; nothing is wasted.
2. Top the pot up with 1.2 litres of hot water from the kettle. Stir in 300g frozen peas or mixed vegetables and 100g small pasta, no salt.
3. Bring back to the boil, then simmer 8 minutes, until the pasta is tender. Taste.
4. Still sharp? Add 250ml more hot water, simmer 2 minutes, then finish with 1 tablespoon lemon juice or vinegar and 1 tablespoon olive oil. Serve with unsalted bread.
Why it works: swapping salty soup for unsalted volume truly dilutes the salt; acid and fat soften what remains.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)


if __name__ == "__main__":
    main()
