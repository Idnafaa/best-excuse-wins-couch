"""Best Excuse Wins: write the deadline excuse as entry.txt."""

from os import environ, makedirs
from os.path import join


# The couch gets its hearing; the deadline, sadly, does not wait.
TEXT = (
    "I missed the deadline because my couch staged an intervention "
    "and legally I had to hear it out."
)
ENV_KEYS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")


def resolve_folder():
    for key in ENV_KEYS:
        chosen = environ.get(key, "").strip()
        if chosen:
            return chosen
    return "/output"


def entry_point():
    folder = resolve_folder()
    makedirs(folder, exist_ok=True)
    with open(join(folder, "entry.txt"), "wb") as stream:
        stream.write(TEXT.encode("utf-8"))


entry_point()
