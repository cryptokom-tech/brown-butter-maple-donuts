"""Brown-Butter Maple Donuts — make.fun Donut Duel entry.

Writes one donut recipe (813 characters) to /output/entry.txt.
Stdlib only, deterministic: the same bytes on every run.
"""
import os

RECIPE = (
    "Brown-Butter Maple Donuts \u2014 makes 12.\n"
    "Dough: 500 g bread flour, 60 g light brown sugar, 7 g instant yeast, "
    "8 g fine salt, 240 ml whole milk (40\u00b0C), 1 large egg, "
    "50 g brown butter, cooled.\n"
    "Maple glaze: 150 g icing sugar, 2 tbsp pure maple syrup, 1 tbsp milk, "
    "pinch of flaky salt.\n"
    "1. Brown the butter in a pan over medium heat, 3\u20134 minutes, until "
    "nutty and amber; cool 10 minutes.\n"
    "2. Whisk flour, sugar, yeast and salt. Add milk, egg and brown butter; "
    "knead 8 minutes until smooth and elastic.\n"
    "3. Cover and rise 60\u201390 minutes until doubled.\n"
    "4. Roll 1.5 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). "
    "Rest 30 minutes until puffy.\n"
    "5. Fry 3\u20134 at a time in oil at 175\u00b0C, 60\u201375 seconds a side, "
    "until deep golden. Drain 2 minutes.\n"
    "6. Whisk the glaze smooth, dip the warm donuts, sprinkle flaky salt, "
    "and set 10 minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Verify the write: read back and require an exact match, so a
    # truncated or mis-encoded file can never pass silently.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != RECIPE or not (1 <= len(written) <= 1000):
        raise SystemExit(f"entry verification failed: {len(written)} chars read back")
    print(f"wrote {len(RECIPE)} characters to {path} (verified)")


if __name__ == "__main__":
    main()
