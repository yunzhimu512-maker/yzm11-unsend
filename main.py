import os

# The one message we wish we could unsend, written verbatim to the entry file.
LINE = "I love you too. Sorry, wrong person, that was meant for Emma."


def write_entry():
    targets = ["/output/entry.txt", "output/entry.txt"]
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            return path
        except OSError:
            continue
    raise RuntimeError("could not write entry.txt")


if __name__ == "__main__":
    write_entry()
