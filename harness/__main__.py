"""Local harness entry point. Discovery never invokes Gradle or Copilot."""
import argparse
import json
from pathlib import Path
from spring_migration.__main__ import inspect


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["inspect"])
    parser.add_argument("--repo", type=Path, required=True)
    args = parser.parse_args()
    if not args.repo.is_dir() or args.repo.is_symlink():
        parser.error("Expected a local project directory")
    try:
        print(json.dumps(inspect(args.repo), indent=2))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
