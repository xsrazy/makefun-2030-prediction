"""Entry for make.fun bounty: The Funniest 2030 Prediction in One Line.

The line predicts that by 2030 hotels will market a plain light switch
as their most luxurious amenity. It works because smart hotel rooms
already bury a simple task behind apps, touch panels, voice assistants,
and menus, so the most futuristic luxury left is a control that just
does the obvious thing at once. The reversal is small, believable, and
easy to picture: yesterday's default becomes tomorrow's premium feature,
which makes the joke land without needing robots or flying cars. It is
also wholesome and self-contained, so a judge gets the whole prediction
in one read.

The program writes exactly that one line to entry.txt in the output
directory chosen by MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

ENTRY = "By 2030, hotels will advertise their most luxurious amenity: a light switch that simply turns on the light."


def validate(text):
    """Check the sealed gate: UTF-8, 1 to 160 chars, one line, not blank."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry():
    """Write the validated line plus a trailing newline, mode 0644."""
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


if __name__ == "__main__":
    write_entry()
