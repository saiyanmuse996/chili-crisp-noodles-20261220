"""A single spoonful does the heavy lifting here.

Chili crisp goes in after the pan leaves the burner, so the
garlic keeps its crunch while the oil turns the broth glossy.
"""

from pathlib import Path

LINE = "Stir chili crisp into the noodles off the heat so its smoky oil coats every strand, the crunchy garlic stays crisp, and each bite tingles instead of merely tasting salty."
LIMIT = 180  # gate ceiling for this bowl


def deliver() -> None:
    if not 1 <= len(LINE) <= LIMIT:
        raise ValueError(len(LINE))
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(LINE + "\n", encoding="utf-8")
            print(f"wrote {target} ({len(LINE)} chars)")
            return
        except OSError:
            continue
    raise RuntimeError("no writable output folder")


if __name__ == "__main__":
    deliver()
