import os

ENTRY = """Santal 33 at the Kitchen Table (inspired by, not a replica)
100 g batch (~20% concentrate). Weigh on a 0.01 g scale into a clean amber bottle; don't count drops:
Perfumer's alcohol 80.0 g; sandalwood oil 7.0 g; ambroxan (ambrox) 3.5 g; Atlas cedarwood oil 3.0 g; leather accord (10% in DPG) 2.0 g; papyrus (cypriol) oil 1.8 g; iris (orris) butter 1.2 g; cardamom oil 0.9 g; violet leaf absolute 0.6 g. Total 100.0 g.
Sandalwood/ambrox lead; iris/violet soften, cardamom lifts, leather-papyrus-cedar dries the base.
1. Put ambroxan in the alcohol, cap, stand in warm (not hot) water and shake now and then until clear.
2. Add the rest, cap, swirl gently 1 minute.
3. Macerate 4 weeks cool/dark, shaking gently every few days; rest 1 week (5 weeks curing total). Coffee-filter if cloudy; bottle in a sprayer.
Safety: flammable; obey supplier skin limits. Patch-test a small patch of inner-elbow skin for 24 hours first; don't use more widely if it itches/burns/reddens, never on broken skin."""

def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
