#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — make.fun bounty entry 2.

Writes one short story (Indonesian, <=1000 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt and prints it to stdout. No network, no
dependencies, fully deterministic: the same story every run.

The story: Laras, a market photographer with her late father's old
Polaroid — a camera that prints photos of tomorrow. She photographs
Dimas, a boy selling kites. The print shows his stall collapsed in the
rain, kites scattered in puddles. She spends the day guarding him,
moving his stall under a shop awning, tying the kite strings twice as
tight. At dusk the rain comes and the stall collapses exactly as in
the photo — but Dimas is safe under Laras's umbrella, laughing, holding
the photo. In the photo, changed now, her umbrella stands beside him.
"""

import os

STORY = (
    "Laras memotret keliling pasar dengan Polaroid tua warisan ayahnya "
    "\u2014 kamera yang mencetak foto esok hari. Pagi ini ia memotret Dimas, "
    "bocah penjual layang-layang yang selalu menawar dengan senyum ompong. "
    "Di hasil cetaknya, lapak Dimas roboh diterpa hujan, layang-layang "
    "berserakan di genangan. Jari Laras gemetar memegang foto itu. Seharian ia "
    "menjaga Dimas, memindahkan lapaknya ke emper toko, mengikat tali "
    "layang-layang dua kali lebih kuat. Menjelang magrib hujan turun juga "
    "dan lapak itu roboh persis seperti di foto \u2014 tapi Dimas aman di bawah "
    "payung Laras, tertawa sambil memegang foto itu. Di foto yang kini "
    "berubah, payung Laras berdiri di sampingnya."
)


def main():
    # Gate self-check: the sealed scorer requires 1-1000 chars, UTF-8,
    # and not whitespace only. Fail loudly here rather than shipping
    # an invalid entry.
    assert 1 <= len(STORY) <= 1000, "entry must be 1-1000 characters"
    assert STORY.strip(), "entry must not be whitespace only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY)
    print(STORY)


if __name__ == "__main__":
    main()
