from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from typing import Dict, Set

from dotenv import dotenv_values

import config


def load_env(path: Path) -> Dict[str, str]:
    if not path.exists():
        return {}
    return {k: v for k, v in dotenv_values(path).items() if v is not None}


def scan_env_keys(project_root: Path) -> Set[str]:
    """
    Heuristic scan for env vars in .py files:
    - os.environ.get("KEY"), os.environ["KEY"], os.getenv("KEY")
    - keys in .env / .env.example if present
    """
    keys: Set[str] = set()
    py_files = list(project_root.rglob("*.py"))
    patterns = [
        re.compile(r"os\.environ\.get\(['\"]([A-Z0-9_]+)['\"]"),
        re.compile(r"os\.environ\[['\"]([A-Z0-9_]+)['\"]\]"),
        re.compile(r"os\.getenv\(['\"]([A-Z0-9_]+)['\"]"),
    ]
    for path in py_files:
        try:
            text = path.read_text()
        except Exception:
            continue
        for pat in patterns:
            for m in pat.findall(text):
                keys.add(m)
    # include keys from .env/.env.example if present
    for env_file in [project_root / ".env", project_root / ".env.example"]:
        if env_file.exists():
            try:
                env_data = dotenv_values(env_file)
                for k in env_data.keys():
                    if k:
                        keys.add(k)
            except Exception:
                pass
    return keys


def check_env(env: Dict[str, str]) -> config.EnvReport:
    required_keys = set(config.REQUIRED_KEYS)
    optional_keys = set(config.OPTIONAL_KEYS)

    missing = [k for k in required_keys if k not in env or not env[k]]
    present = [k for k in required_keys if k in env and env[k]]
    optional_missing = [k for k in optional_keys if k not in env or not env[k]]
    return config.EnvReport(missing=missing, present=present, optional_missing=optional_missing)


def generate_example(env: Dict[str, str], output: Path) -> None:
    lines = []
    for key in config.REQUIRED_KEYS:
        val = env.get(key, "")
        lines.append(f"{key}={val}")
    for key in config.OPTIONAL_KEYS:
        val = env.get(key, "")
        lines.append(f"{key}={val}  # optional")
    output.write_text("\n".join(lines) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Env checker and .env.example generator")
    parser.add_argument(
        "--project",
        type=str,
        default=".",
        help="Path to project root where .env/.env.example live (default: current dir)",
    )
    parser.add_argument(
        "--generate-example",
        action="store_true",
        help="Write .env.example based on current .env values",
    )
    args = parser.parse_args()

    root = Path(args.project).resolve()
    env_path = root / ".env"
    example_path = root / ".env.example"

    # Scan project for potential env keys
    scanned_keys = scan_env_keys(root)
    if scanned_keys:
        config.REQUIRED_KEYS[:] = sorted(scanned_keys)

    env = load_env(env_path)
    # fallback to real env if .env missing
    if not env:
        env = {k: v for k, v in os.environ.items()}

    report = check_env(env)

    print(f"Project: {root}")
    print(f"Using .env at: {env_path if env_path.exists() else 'none (using process env)'}\n")
    if scanned_keys:
        print(f"Detected keys from source scan: {', '.join(sorted(scanned_keys))}")
    else:
        print(f"Using REQUIRED_KEYS from config.py: {', '.join(config.REQUIRED_KEYS)}")

    if report.present:
        print("✅ Present required keys:")
        for key in report.present:
            print(f"  - {key}")
    if report.missing:
        print("\n❗ Missing required keys:")
        for key in report.missing:
            print(f"  - {key}")
    if report.optional_missing:
        print("\nℹ️ Optional keys missing (set if needed):")
        for key in report.optional_missing:
            print(f"  - {key}")

    if args.generate_example:
        generate_example(env, example_path)
        print(f"\nSaved template to {example_path}")


if __name__ == "__main__":
    main()
