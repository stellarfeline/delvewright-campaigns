#!/usr/bin/env python3
"""The name of the question a delve's release ladder answers.

`release.yml` builds a level and plays it before anything is published. The same
commit is usually asked twice: by a dry run, then by the tag. The engine's
`tools/lib/tree_proof.py` lets the second accept the first when both asked the
SAME question of the same content tree with the same workflow file. A tree hash
covers the campaign, the prefabs (a Git LFS pointer names its object's sha256)
and the resource pack's sources, which are files of the campaign. This names
everything else the ladder reads:

* the engine release: its tag, the commit the validation rig is checked out at,
  and the sha256 of the archive `delvec` came from;
* every image the rig starts from: the `image:` rows of the engine's
  `validation/compose.yaml` and the `FROM` rows of the Dockerfiles it builds. A
  row pinned by digest names itself; a floating one is resolved to the digest its
  registry serves NOW, so an image that moved is a different question.

Not named: the build tools the bot's own image installs from its distribution.
They compile the bot and reach neither the delve nor its image.

An image that cannot be read or resolved is an error (exit 1), and the caller
then runs the ladder in full. A rig in which no image is found is the same error.

Usage:
  python3 tools/ladder-question.py --level campaign/<id> --engine DIR \\
      --engine-tag TAG --archive-sha256 HEX
Prints one line.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import subprocess
import sys

COMPOSE = "validation/compose.yaml"
DOCKERFILES = ("validation/Dockerfile.delve", "harness/Dockerfile")
DIGEST = re.compile(r"^sha256:[0-9a-f]{64}$")


class Unnamed(Exception):
    """Something the ladder reads cannot be named."""


def compose_images(text: str) -> list[str]:
    """The registry images a compose file starts. A `${…}` value names an image
    the rig builds itself; its base is a `FROM` row."""
    rows = re.findall(r"^\s*image:\s*(\S+)", text, re.MULTILINE)
    return [r.strip("\"'") for r in rows if "${" not in r]


def base_images(text: str) -> list[str]:
    """The images a Dockerfile starts from, `ARG` defaults applied, its own
    stages left out."""
    args = dict(re.findall(r"^ARG\s+(\w+)=(\S*)", text, re.MULTILINE))
    out, stages = [], set()
    for ref, stage in re.findall(r"^FROM\s+(?:--\S+\s+)*(\S+)(?:\s+[Aa][Ss]\s+(\S+))?", text, re.MULTILINE):
        full = re.sub(r"\$\{(\w+)\}|\$(\w+)", lambda m: args.get(m.group(1) or m.group(2), m.group(0)), ref)
        if "$" in full:
            raise Unnamed(f"`FROM {ref}` names an image this cannot read")
        if full not in stages and full != "scratch":
            out.append(full)
        if stage:
            stages.add(stage)
    return out


def registry_digest(ref: str) -> str:
    r = subprocess.run(
        ["docker", "buildx", "imagetools", "inspect", ref, "--format", "{{.Manifest.Digest}}"], capture_output=True, text=True
    )
    if r.returncode != 0:
        raise Unnamed(f"the registry did not answer for {ref}: {r.stderr.strip()}")
    return r.stdout.strip()


def pinned(ref: str, resolve=registry_digest) -> str:
    name, at, digest = ref.partition("@")
    if not at:
        digest = resolve(ref)
    if not DIGEST.match(digest):
        raise Unnamed(f"{ref} resolves to {digest!r}, not to a sha256 digest")
    return f"{name}@{digest}"


def question(level: str, engine: pathlib.Path, tag: str, commit: str, archive: str, resolve=registry_digest) -> str:
    if not re.fullmatch(r"[0-9a-f]{40}", commit) or not re.fullmatch(r"[0-9a-f]{64}", archive) or not tag or "/" not in level:
        raise Unnamed("the engine release or the level is not named in full")
    refs = compose_images((engine / COMPOSE).read_text(encoding="utf-8"))
    for name in DOCKERFILES:
        refs += base_images((engine / name).read_text(encoding="utf-8"))
    if not refs:
        raise Unnamed("no image was found in the engine's rig")
    images = sorted({pinned(r, resolve) for r in refs})
    return " ".join([f"ladder {level}", f"engine={tag}", f"commit={commit}", f"archive={archive}", *(f"image={i}" for i in images)])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="the name of the question a delve's release ladder answers")
    ap.add_argument("--level", required=True, help="<category>/<id>")
    ap.add_argument("--engine", type=pathlib.Path, required=True, help="the engine checkout the rig runs from")
    ap.add_argument("--engine-tag", required=True)
    ap.add_argument("--archive-sha256", required=True)
    args = ap.parse_args(argv)
    try:
        head = subprocess.run(["git", "-C", str(args.engine), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
        print(question(args.level, args.engine, args.engine_tag, head.stdout.strip(), args.archive_sha256))
    except (Unnamed, OSError, subprocess.CalledProcessError) as exc:
        print(f"ladder-question: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
