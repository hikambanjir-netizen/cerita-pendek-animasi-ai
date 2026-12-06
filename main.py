"""Warung Senja — a short story entry for the make.fun bounty
"Cerita Pendek Terbaik untuk Animasi AI".

Running this program writes the story, unchanged, to entry.txt inside
the output directory (MAKEFUN_OUTPUT_DIR, default /output). The story
is a single paragraph of Indonesian prose, well under the 1000
character gate, about a wooden food stall that opens only at dusk.
"""

import os

STORY = (
    "Di ujung jalan tanah ada warung kayu milik Nenek Sari, buka hanya "
    "saat senja. Pelanggannya datang tanpa suara, membayar dengan koin "
    "kusam, dan pergi tanpa jejak kaki. Nenek Sari tidak pernah bertanya. "
    "Suatu senja seorang gadis kecil memesan sop buntut, \"persis seperti "
    "buatan nenekku.\" Tangan Nenek Sari berhenti. Itu resepnya. Gadis itu "
    "cucunya — yang tak pernah sempat ia temui. Ia menyajikan semangkuk "
    "sop, gadis itu makan sambil menangis, \"Ayah selalu cerita tentang "
    "sop ini.\" Saat fajar, Nenek Sari menatap tangannya yang mulai tembus "
    "cahaya. Ia tersenyum. Akhirnya, ada yang pulang."
)


def main():
    # The bounty gate accepts 1..1000 characters; refuse to write
    # anything outside it so a bad edit can never slip through.
    if not 1 <= len(STORY) <= 1000:
        raise SystemExit(f"story length {len(STORY)} outside the gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(STORY)
    print(f"wrote {target} ({len(STORY)} chars)")


if __name__ == "__main__":
    main()
