"""Command line entry point.  Usage:  python -m kaajrix.cli parse resume.pdf"""
import argparse
import sys
from pathlib import Path

from . import config
from .db import init_db
from .profile.parser import parse_resume


def cmd_parse(args: argparse.Namespace) -> int:
    profile, warnings = parse_resume(args.pdf, model=args.model)
    out = config.MASTER_PROFILE_PATH if args.out is None else Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(profile.model_dump_json(indent=2), encoding="utf-8")

    print(f"Saved master profile to {out}")
    print(f"  name: {profile.basics.name or '(not found)'}")
    print(f"  skills: {len(profile.skills)} | work: {len(profile.work)} | "
          f"education: {len(profile.education)} | projects: {len(profile.projects)}")
    if warnings:
        print("\nPlease review these items (possible model mistakes):")
        for w in warnings:
            print(f"  - {w}")
    print("\nOpen the JSON file, fix anything wrong, and add extra projects/skills you want available.")
    return 0


def cmd_init_db(args: argparse.Namespace) -> int:
    init_db()
    print(f"Database ready at {config.DB_PATH}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(prog="kaajrix")
    sub = parser.add_subparsers(dest="command", required=True)

    p_parse = sub.add_parser("parse", help="Parse a resume PDF into a master profile JSON")
    p_parse.add_argument("pdf", help="Path to your resume PDF")
    p_parse.add_argument("--out", help="Output JSON path (default: data/master_profile.json)")
    p_parse.add_argument("--model", help="Ollama model name (default from config)")
    p_parse.set_defaults(func=cmd_parse)

    p_db = sub.add_parser("init-db", help="Create the SQLite database and tables")
    p_db.set_defaults(func=cmd_init_db)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())