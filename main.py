import os

TEXT = """Kitchen Iris-Praline, inspired by La Vie Est Belle (original, not its formula): 50g, 20% perfume
Need perfume fragrance oils, 0.1g scale, beaker, pipettes, spray bottle. Respect supplier leave-on maxima: cut any oil above its limit, add difference as alcohol.
Top: blackcurrant 0.8g, pear 1.2g. Heart: iris/orris 1.6g, jasmine 1.2g, orange blossom 1.2g. Base: praline 1.6g, vanilla 1.2g, patchouli 0.6g, tonka bean 0.6g. Perfumer's alcohol 40.0g. Total 50.0g.
1) Tare beaker; add base, heart, then top; swirl 1 min. 2) Add alcohol slowly; stir 2 min until clear. 3) Cap, shake 30 sec; macerate 14 days dark/cool, shake daily 7 days, rest 3 days. 4) Decant, label/date. Too sweet next time: vanilla -0.2g, patchouli +0.2g.
Patch test: spray inner elbow, wait 24h; do not use if irritation occurs.
"""


def main():
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
