import os
from pathlib import Path

RECIPE = (
    "Toast a soft plain bun, sear a thin 2 oz beef patty, melt American cheese on it "
    "and stack with dill pickles, diced onion, ketchup and mustard."
)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(RECIPE.encode("utf-8"))
