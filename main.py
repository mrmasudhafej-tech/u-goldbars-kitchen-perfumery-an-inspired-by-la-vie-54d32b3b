import os

ENTRY = """Sweet Life, Kitchen Version — 30 g inspired by La Vie Est Belle
Use cosmetic-grade oils, a 0.1 g scale and a clean glass bottle. Weigh, taring between oils:
Top: blackcurrant 0.6 g, pear 0.6 g.
Heart: iris 0.8 g, jasmine 0.7 g, orange blossom 0.5 g.
Base: praline accord 1.0 g, vanilla 0.8 g, patchouli 0.3 g, tonka bean 0.7 g.
Perfumer's alcohol 24.0 g. Total 30.0 g (20% oils).
Mix: add base, then heart, then top, swirling 30 seconds after each. Add alcohol slowly away from flames, cap, shake 1 minute.
Macerate 14 days in a dark cupboard, labelled with the date, shaking 10 seconds daily in week one, then leave still. Decant to a spray bottle; if cloudy, rest 2 days and pour off the top.
Patch test: spray your inner elbow, wait 24 hours, and do not use it if your skin reacts."""

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)

if __name__ == "__main__":
    main()
