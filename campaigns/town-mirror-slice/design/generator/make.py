"""Write the whole slice: `python3 make.py` with `delvec` on the PATH.

Two passes: the site is written with no marks, the engine lays it out, and the
marks are then given to the places that own their cells.
"""
import json, os, subprocess, sys
import ground, marks, pieces, rigs, skins, stage


def allocation():
    out = subprocess.run(["delvec", "--prefabs", ground.PREFABS, "--json", "allocation", "--all", ground.CAMPAIGN],
                         capture_output=True, text=True)
    try:
        return {a["place"]: a for a in json.loads(out.stdout)}
    except (json.JSONDecodeError, TypeError):
        sys.exit(out.stdout[-3000:] + out.stderr[-3000:])


def chinese(lines):
    """The Chinese sidecar: every player-facing row the engine lists, by its line."""
    out = subprocess.run(["delvec", "--prefabs", ground.PREFABS, "l10n-inventory", ground.CAMPAIGN],
                         capture_output=True, text=True, check=True)
    rows = {e["key"]: e["en"] for e in json.loads(out.stdout)["entries"]}
    missing = sorted({v for v in rows.values() if v not in lines})
    if missing:
        sys.exit("no Chinese for: " + json.dumps(missing, indent=1))
    doc = {"campaign_id": ground.NAME, "dsl_version": ground.DSL, "kind": "l10n", "lang": "zh-cn",
           "content": {k: lines[v] for k, v in rows.items()}, "source": rows}
    with open(os.path.join(ground.CAMPAIGN, "l10n", "zh-cn.json"), "w") as f:
        json.dump(doc, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")


def main():
    import documents
    documents.write()
    skins.write()
    rigs.lamp()
    rigs.casks()
    ground.write({})
    alloc = allocation()
    owned = marks.by_place(alloc)
    ground.write({p: [(a, n) for a, n, _ in rows] for p, rows in owned.items()})
    cells = {p: {a: c for a, _, c in rows} for p, rows in owned.items()}
    for p in ground.PLACES:
        lo, ext = alloc["node/" + p]["world_min"], alloc["node/" + p]["extent"]
        x, z = lo[0] + ext[0] // 2, lo[2] + ext[2] // 2
        y = lo[1] + 1
        if p.startswith("flight"):
            y = stage.walk(z)
        cells.setdefault(p, {})[f"anchor/node-{p}"] = (x, y, z)
    pieces.build(cells, alloc)
    chinese(documents.ZH)


if __name__ == "__main__":
    main()
