#!/usr/bin/env python3
"""Build index.html: single self-contained file = template + vendored chess.js + presets.json."""
import json, re, pathlib

root = pathlib.Path(__file__).resolve().parent
tpl = (root / "src" / "template.html").read_text()
engine = (root / "vendor" / "chess.esm.js").read_text()
presets = json.loads((root / "src" / "presets.json").read_text())

# strip ESM exports, alias Chess for the inline classic script
m = re.search(r"export\{([^}]*)\};?", engine)
exports = dict(p.strip().split(" as ")[::-1] for p in m.group(1).split(","))
engine = engine.replace(m.group(0), "")
engine = re.sub(r"//# sourceMappingURL=\S+", "", engine)
engine += f"\nconst Chess = {exports['Chess']};\n"

out = tpl.replace("/*__ENGINE__*/", engine).replace("/*__PRESETS__*/null", json.dumps(presets))
(root / "index.html").write_text(out)
print(f"built index.html — {len(out):,} bytes, {len(presets)} presets")
