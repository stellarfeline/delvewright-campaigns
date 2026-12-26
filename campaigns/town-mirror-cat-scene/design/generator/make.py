"""Write the whole level: `python3 make.py`, with `delvec` on the PATH."""
import json, os, subprocess, sys
import documents, lines, piece, skins
from place import CAMPAIGN, DSL, NAME, PREFABS


def chinese():
    out = subprocess.run(["delvec", "--prefabs", PREFABS, "l10n-inventory", CAMPAIGN], capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stdout[-3000:] + out.stderr[-3000:])
    rows = {e["key"]: e["en"] for e in json.loads(out.stdout)["entries"]}
    missing = sorted({v for v in rows.values() if v not in lines.ZH})
    if missing:
        sys.exit("no Chinese for: " + json.dumps(missing, indent=1))
    os.makedirs(os.path.join(CAMPAIGN, "l10n"), exist_ok=True)
    with open(os.path.join(CAMPAIGN, "l10n", "zh-cn.json"), "w") as f:
        json.dump({"campaign_id": NAME, "dsl_version": DSL, "kind": "l10n", "lang": "zh-cn",
                   "content": {k: lines.ZH[v] for k, v in rows.items()}, "source": rows}, f, indent=2, sort_keys=True,
                  ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    piece.write()
    skins.write()
    documents.write()
    chinese()
