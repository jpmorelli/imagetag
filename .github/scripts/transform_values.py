#!/usr/bin/env python3
import sys
from pathlib import Path
import yaml


def set_nested(d, keys, value):
    cur = d
    for k in keys[:-1]:
        if not isinstance(cur.get(k), dict):
            cur[k] = {}
        cur = cur[k]
    cur[keys[-1]] = value


def main():
    if len(sys.argv) != 4:
        print("Usage: transform_values.py <values.yaml> <dot.key> <value>")
        sys.exit(2)

    file_path = Path(sys.argv[1])
    key = sys.argv[2]
    raw_value = sys.argv[3]

    if not file_path.exists():
        print(f"File not found: {file_path}")
        sys.exit(1)

    with file_path.open("r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    # Try to parse the provided value as YAML to preserve types
    try:
        parsed_value = yaml.safe_load(raw_value)
    except Exception:
        parsed_value = raw_value

    keys = key.split(".") if key else [key]
    set_nested(data, keys, parsed_value)

    with file_path.open("w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, sort_keys=False)

    print(f"Updated {file_path} -> {key} = {parsed_value}")


if __name__ == "__main__":
    main()
