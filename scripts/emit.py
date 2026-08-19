#!/usr/bin/env python3
"""Emit a CrewAI project from an AGER bundle."""

from __future__ import annotations

import argparse
from pathlib import Path

from framework import generate
from ir import AgerGraph, load_bundle
from layout import write


def emit(graph: AgerGraph, out: Path) -> list[Path]:
    written = []
    for rel, content in generate(graph).items():
        written.append(write(out, rel, content))
    return written


def main() -> None:
    p = argparse.ArgumentParser(prog="crewai-ager")
    p.add_argument("--bundle", type=Path)
    p.add_argument("--out", type=Path, required=True)
    args = p.parse_args()
    written = emit(load_bundle(args.bundle), args.out)
    print(f"wrote {len(written)} files to {args.out}")
    for w in written:
        print(" ", w)


if __name__ == "__main__":
    main()
