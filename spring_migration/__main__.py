"""Read-only, conservative Gradle declaration inventory."""
import argparse
import json
import re
from pathlib import Path

CONFIG = Path(__file__).resolve().parent.parent / "campaigns/boot-4.1.3.json"
PLUGIN = re.compile(r"""id\s*\(?\s*['"]org\.springframework\.boot['"]\s*\)?\s*version\s*\(?\s*['"]([\w.-]+)['"]\s*\)?""")
BOM = re.compile(r"""(?:implementation|api)\s*\(?\s*(?:platform|enforcedPlatform)\s*\(\s*['"]([\w.-]+:[\w.-]+):([\w.-]+)['"]\s*\)\s*\)?""")
SAFE = re.compile(r"""(?:plugins|dependencies)\s*\{|\}|id\s*\(?\s*['"]java['"]\s*\)?|java|implementation\s*\(?\s*['"]org\.springframework\.boot:spring-boot-starter[\w-]*['"]\s*\)?""")

def inspect(root):
    config = json.loads(CONFIG.read_text())
    findings, reasons = [], []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if any(x in {".gradle", ".git", "build"} for x in rel.parts):
            continue
        if path.is_symlink():
            reasons.append(f"Skipped link {rel}")
            continue
        if not path.is_file():
            continue
        if path.name not in {"build.gradle", "build.gradle.kts"}:
            if path.name.endswith((".gradle", ".gradle.kts", ".versions.toml")) or path.name == "gradle.properties":
                reasons.append(f"Check additional configuration in {rel}")
            continue
        if rel.parent != Path("."):
            reasons.append(f"Check module inheritance in {rel}")
        source = path.read_text(encoding="utf8")
        if "/*" in source or '"""' in source or "'''" in source:
            reasons.append(f"Unsupported multiline syntax in {rel}")
            continue
        for n, raw in enumerate(source.splitlines(), 1):
            line = raw.strip()
            if not line or line.startswith("//") or SAFE.fullmatch(line):
                continue
            plugin, bom = PLUGIN.fullmatch(line), BOM.fullmatch(line)
            if plugin:
                kind, component, version = "plugin", "org.springframework.boot", plugin[1]
                owner = "application"
            elif bom:
                kind, component, version = "runtime_platform", bom[1], bom[2]
                owner = "upstream" if component in config["platforms"] else "unknown"
                if owner == "unknown":
                    reasons.append(f"Unclassified platform at {rel}:{n}")
            else:
                reasons.append(f"Unsupported line at {rel}:{n}")
                continue
            findings.append(dict(module=str(rel.parent), file=str(rel), line=n,
                                 kind=kind, owner=owner, component=component,
                                 declared_version=version))
    if len(findings) != 1:
        reasons.append("Verify missing or multiple declarations")
    elif findings[0]["kind"] == "plugin" and findings[0]["declared_version"] != config["pilot"]:
        reasons.append("Outside pilot version")
    route = "review" if reasons else ("check_platform" if findings[0]["owner"] == "upstream" else "preview_candidate")
    return dict(campaign=config["id"], target=config["target"], route=route,
                resolved_boot_version=None, findings=findings, review_reasons=reasons)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["inspect"])
    parser.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true", help="JSON is the default")
    args = parser.parse_args()
    if not args.path.is_dir() or args.path.is_symlink():
        parser.error("Expected a local project directory")
    try:
        print(json.dumps(inspect(args.path), indent=2))
    except (OSError, ValueError) as error:
        parser.error(str(error))

if __name__ == "__main__":
    main()
