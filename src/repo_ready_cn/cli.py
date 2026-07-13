"""Command-line interface for RepoReady CN."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .audit import AuditResult, audit_repository


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="repo-ready",
        description="Audit open-source repository health with bilingual guidance.",
    )
    parser.add_argument("path", nargs="?", default=".", help="repository directory (default: current directory)")
    parser.add_argument("--format", choices=("text", "json"), default="text", dest="output_format")
    parser.add_argument("--lang", choices=("en", "zh"), default="zh", help="text output language")
    parser.add_argument(
        "--fail-below",
        type=int,
        default=0,
        metavar="SCORE",
        help="exit with status 1 when the score is below SCORE",
    )
    return parser


def _render_text(result: AuditResult, language: str) -> str:
    is_zh = language == "zh"
    header = "开源仓库健康度" if is_zh else "Open-source repository health"
    summary = "通过" if is_zh else "passed"
    lines = [
        f"{header}: {result.score}/{result.maximum_score}",
        f"{result.passed_checks}/{result.total_checks} {summary}",
        "",
    ]
    for check in result.checks:
        mark = "PASS" if check.passed else "MISS"
        label = check.label_zh if is_zh else check.label_en
        lines.append(f"[{mark}] {label} (+{check.weight}) — {check.evidence}")
        if not check.passed:
            suggestion = check.suggestion_zh if is_zh else check.suggestion_en
            lines.append(f"       {suggestion}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if not 0 <= args.fail_below <= 100:
        _parser().error("--fail-below must be between 0 and 100")

    try:
        result = audit_repository(Path(args.path))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if args.output_format == "json":
        print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))
    else:
        print(_render_text(result, args.lang))

    return 1 if result.score < args.fail_below else 0


if __name__ == "__main__":
    raise SystemExit(main())

