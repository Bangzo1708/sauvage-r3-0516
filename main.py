import os

ENTRY = """Sauvage-inspired DIY (original): 30 g, 15%
Concentrate 4.50 g: Calabrian bergamot FCF 1.60 g (top); lavender 0.90 g, Sichuan pepper oil 0.30 g, star anise oil 0.10 g (heart); ambroxan 1.20 g, vanilla absolute 0.40 g (base).
Method: weigh on a 0.01 g scale. Ventilated room, gloves on: put ambroxan + vanilla in glass with 12 g perfumer's alcohol 96%; stand in warm (not hot) water, swirl till dissolved - no flame, alcohol is flammable. FCF bergamot cuts sun-sensitivity. Add lavender, Sichuan pepper, star anise, then bergamot last; top up with alcohol to 30.0 g total (25.5 g alcohol, 15% concentrate). Cap and shake 30 seconds.
Macerate 14 days dark/cool, shake daily week 1; if cloudy, coffee-filter, rest 48 h more. Bergamot opens; peppered lavender/anise is the heart; ambroxan-vanilla is the dry woody-sweet trail.
Safety: patch-test inner elbow, wait 24 h, stop if irritated; keep from flames, heat and children; avoid eyes and broken skin; store upright, dark, cool, tightly capped."""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
