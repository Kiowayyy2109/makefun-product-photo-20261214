"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula (every photographic decision
locked as a labelled slot with a working default, so a seller swaps only
the product) plus one filled example, to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    'FORMULA (keep defaults, swap product): "Studio e-commerce photo of '
    "[product, colour, material], hero item centred, filling 85% of a "
    "square frame, even margins. BACKGROUND: [seamless matte-white sweep]. "
    "LIGHTING: [softbox 45° upper-left, faint fill right, 5500K, one soft "
    "shadow, controlled glass/metal reflections]. ANGLE: [three-quarter "
    "front, 15° above]. LENS: [85mm, f/8, sharp label/edges, true colour, "
    "no distortion]. STYLE: [clean premium catalogue; exact label/logo, "
    'no hands, props, invented text or watermark]."\n'
    'EXAMPLE: "Small cobalt-blue glass perfume bottle, brushed-brass cap '
    "beside it, centred on pale stone-grey sweep; softbox upper-left, "
    "faint fill, soft shadow; three-quarter front 15° above, 85mm f/8, "
    'crisp exact label, clean premium catalogue style."'
)


SLOTS = ("BACKGROUND:", "LIGHTING:", "ANGLE:", "LENS:", "STYLE:", "EXAMPLE:")


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a formula outside the brief's caps."""
    assert 1 <= len(text) <= 780, f"gate: {len(text)} chars, cap is 780"
    assert len(text.split()) < 120, f"brief: {len(text.split())} words, cap is 120"
    for slot in SLOTS:
        assert slot in text, f"missing locked slot {slot}"


def main() -> None:
    check_gate(ENTRY + "\n")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
