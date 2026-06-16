from pathlib import Path

from PIL import Image


root = Path(__file__).resolve().parents[2]
src = root / "latex" / "figures" / "fig8" / "fig8.png"
backup = Path(__file__).with_name("fig8_active_before_replacement.png")

img = Image.open(src).convert("RGBA")
w, h = img.size

# The user-approved manuscript order is (a) S1-4, (b) Pareto rank overlay,
# and (c) T5 support. The active raster already contains those three panels;
# this operation only swaps the second and third panel regions.
cuts = [0, w // 3, 2 * w // 3, w]
panel_a = img.crop((cuts[0], 0, cuts[1], h))
panel_c_t5 = img.crop((cuts[1], 0, cuts[2], h))
panel_b_pareto = img.crop((cuts[2], 0, cuts[3], h))

out = Image.new("RGBA", (w, h), "white")
out.paste(panel_a, (cuts[0], 0))
out.paste(panel_b_pareto, (cuts[1], 0))
out.paste(panel_c_t5, (cuts[2], 0))
out.convert("RGB").save(src, dpi=img.info.get("dpi", (300, 300)))

print(f"source={src}")
print(f"backup={backup}")
print(f"size={w}x{h}")
print("operation=panel_a unchanged; panel_b_pareto moved to middle; panel_c_t5 moved to right")
