"""Hat Over His Eyes, Confetti in the Air.

One image: grandpa fast asleep in his armchair, party hat slipped over
his eyes and a snore bubble at his lips, while his family freezes
mid-surprise around him -- cake tilted, kid caught mid-leap, grandma
clamping her own shout shut, confetti suspended in the air.
The finished artwork ships beside this program; we copy it out.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "artwork.jpg"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB, 1024x1024


def main() -> None:
    data = ARTWORK.read_bytes()
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise SystemExit("artwork.jpg is not a whole JPEG (SOI/EOI missing)")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"artwork too large: {len(data)} > {MAX_BYTES}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, out)


if __name__ == "__main__":
    main()
