"""Guards for `tools/ladder-question.py`: whatever a delve's ladder reads from
outside the content tree changes the question's name, so no proof about one set
of inputs is taken for another."""

from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "ladder-question.py"
_spec = importlib.util.spec_from_file_location("ladder_question", SCRIPT)
lq = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(lq)

# Assembled: a digest written out here would be a pin the registry must hold.
A, B, C = ("sha256:" + c * 64 for c in "abc")
COMMIT, ARCHIVE = "1" * 40, "2" * 64


class LadderQuestion(unittest.TestCase):
    def setUp(self) -> None:
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.engine = Path(tmp.name)
        for name, text in {
            lq.COMPOSE: f"services:\n  a:\n    image: ${{DELVE_IMAGE:-delve:local}}\n  b:\n    image: example.invalid/tool@{A}\n",
            lq.DOCKERFILES[0]: f"ARG BASE=example.invalid/base@{B}\nFROM ${{BASE}}\n",
            lq.DOCKERFILES[1]: "FROM node:24 AS deps\nFROM deps\n",
        }.items():
            path = self.engine / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")

    def ask(self, *, level="campaign/x", tag="delvec--v1.0.0", commit=COMMIT, archive=ARCHIVE, node=C) -> str:
        return lq.question(level, self.engine, tag, commit, archive, resolve=lambda _ref: node)

    def edit(self, name: str, old: str, new: str) -> None:
        text = (self.engine / name).read_text(encoding="utf-8")
        self.assertEqual(text.count(old), 1)
        (self.engine / name).write_text(text.replace(old, new), encoding="utf-8")

    def test_every_image_is_named_by_digest_and_none_the_rig_builds(self) -> None:
        self.assertEqual(
            [w for w in self.ask().split() if w.startswith("image=")],
            [f"image=example.invalid/base@{B}", f"image=example.invalid/tool@{A}", f"image=node:24@{C}"],
        )

    def test_the_same_inputs_are_the_same_question(self) -> None:
        self.assertEqual(self.ask(), self.ask())

    def test_each_input_moves_the_question(self) -> None:
        base = self.ask()
        for change in (
            {"level": "campaign/y"},
            {"level": "reference/x"},
            {"tag": "delvec--v1.0.1"},
            {"commit": "3" * 40},
            {"archive": "4" * 64},
            {"node": A},
        ):
            self.assertNotEqual(base, self.ask(**change), change)

    def test_a_base_image_that_moved_in_the_rig_moves_the_question(self) -> None:
        base = self.ask()
        self.edit(lq.DOCKERFILES[0], B, C)
        self.assertNotEqual(base, self.ask())

    def test_what_cannot_be_named_is_refused(self) -> None:
        for change in ({"node": ""}, {"node": "latest"}, {"commit": "main"}, {"archive": ""}, {"tag": ""}):
            with self.assertRaises(lq.Unnamed, msg=str(change)):
                self.ask(**change)

    def test_a_from_row_with_an_argument_nobody_defaults_is_refused(self) -> None:
        self.edit(lq.DOCKERFILES[0], f"ARG BASE=example.invalid/base@{B}", "ARG BASE")
        with self.assertRaises(lq.Unnamed):
            self.ask()

    def test_a_rig_with_no_image_is_refused(self) -> None:
        for name in (lq.COMPOSE, *lq.DOCKERFILES):
            (self.engine / name).write_text("", encoding="utf-8")
        with self.assertRaises(lq.Unnamed):
            self.ask()


if __name__ == "__main__":
    unittest.main()
