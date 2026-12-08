"""One Packet, One Genius Upgrade (make.fun batch 364).

Writes exactly one sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
Pure stdlib; deterministic; no network, no subprocess, no dynamic execution.
"""

import os

LINE = (
    "Crack one egg into the last 60 seconds, lid on, no stirring: "
    "the white sets into silk ribbons and the yolk turns the broth "
    "into a sauce that coats every strand."
)


def main():
    if not 1 <= len(LINE) <= 180:
        raise ValueError("entry line must be 1-180 characters, got %d" % len(LINE))
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
