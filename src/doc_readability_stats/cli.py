"""CLI for doc-readability-stats."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import analyse_text


def build_parser():
    p = argparse.ArgumentParser(
        prog="doc-readability-stats", description="Compute readability statistics."
    )
    p.add_argument("files", nargs="*", type=Path)
    p.add_argument("--wpm", type=int, default=200)
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        texts = (
            [(str(p), p.read_text(encoding="utf-8")) for p in args.files]
            if args.files
            else [("<stdin>", sys.stdin.read())]
        )
        reports = [
            {"file": name, **analyse_text(text, words_per_minute=args.wpm)} for name, text in texts
        ]
        if args.json or args.format == "json":
            print(json.dumps(reports, indent=2))
        else:
            for report in reports:
                print(
                    f"{report['file']}: FK grade {report['flesch_kincaid_grade']} "
                    f"Flesch {report['flesch_reading_ease']} "
                    f"Fog {report['gunning_fog']} SMOG {report['smog_index']} "
                    f"~{report['reading_time_minutes']} min"
                )
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
