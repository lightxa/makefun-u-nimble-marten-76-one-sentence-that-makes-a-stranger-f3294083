"""One sentence that makes a stranger smile.

Builds the entry sentence from named fragments so each image in the
scene stays readable, then hands the finished line to the writer below.
"""

from pathlib import Path


def gather_fragments():
    opening = "At the bus stop in the rain, "
    stranger_arrives = "a stranger slides over without a word "
    shared_shelter = "and holds her umbrella above you too, "
    return [opening, stranger_arrives, shared_shelter]


def gather_closing_fragments():
    quiet_minutes = "and for two quiet minutes you share dry shoulders "
    rain_sound = "and the sound of rain on canvas, "
    parting_smile = (
        "smiling at the small kindness of someone "
        "whose name you will never know."
    )
    return [quiet_minutes, rain_sound, parting_smile]


def assemble_sentence():
    pieces = gather_fragments() + gather_closing_fragments()
    return "".join(pieces)


def deliver_sentence(destination):
    sentence = assemble_sentence()
    target = Path(destination)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(sentence, encoding="utf-8")
    return sentence


if __name__ == "__main__":
    deliver_sentence("/output/entry.txt")
