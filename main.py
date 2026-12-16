import os

# Citrus opens the blend, mint and ginger keep it from going sweet,
# and the cedar, sandalwood and incense give it a dry wooden base.
# Every weight is in grams so a kitchen scale can measure the batch.
# The alcohol share makes it a light eau de toilette strength.
# Maceration is where the sharp edges settle into one scent.
# Decanting after a rest leaves sediment out of the spray bottle.
# The patch test is not decoration; citrus oils deserve respect.
# Simple, repeatable, and honest about safety is the design goal.

ENTRY = """Citrus-Woods EDT (100 g): lemon oil 1.2 g, grapefruit oil 1.0 g, mint oil 0.3 g, ginger oil 0.4 g, cedarwood oil 1.8 g, sandalwood oil 1.5 g, incense oil 0.6 g, perfumer's alcohol 93.2 g.
Mix the oils in a clean glass bottle, add the alcohol, cap and shake 1 minute. Macerate in a cool dark place 2-3 weeks, shaking gently once a day for the first week, then rest 2 days and decant into a spray bottle, leaving any sediment behind.
Safety: patch-test a drop on the inner elbow and wait 24 hours before wearing; stop if irritation occurs, keep off broken skin, and avoid sun on sprayed skin."""
MAX_CHARS = 800  # the gate accepts 1..800 characters


def entry_text():
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    text = entry_text()
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
