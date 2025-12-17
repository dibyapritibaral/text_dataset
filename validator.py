import json
import sys
import copy

REQUIRED_TOP_LEVEL_FIELDS = [
    "username",
    "full_name",
    "platform",
    "bio",
    "location",
    "public_email",
    "public_phone",
    "links",
    "stats",
    "posts",
    "comments"
]

REQUIRED_STATS_FIELDS = ["followers", "following"]
REQUIRED_ITEM_FIELDS = ["text", "timestamp", "keywords"]


def log(level, msg):
    print(f"[{level}] {msg}")


def auto_fix(data):
    fixed = copy.deepcopy(data)

    # Fix stats types
    if "stats" in fixed:
        for field in REQUIRED_STATS_FIELDS:
            value = fixed["stats"].get(field)
            if isinstance(value, str) and value.isdigit():
                fixed["stats"][field] = int(value)
                log("FIX", f"Converted stats.{field} to integer")

    # Normalize links
    if isinstance(fixed.get("links"), list):
        fixed["links"] = [l for l in fixed["links"] if l not in ("", "N/A", None)]

    # Normalize posts & comments
    for section in ("posts", "comments"):
        if isinstance(fixed.get(section), list):
            for item in fixed[section]:
                if item.get("timestamp") in ("", "N/A"):
                    item["timestamp"] = None
                if not isinstance(item.get("keywords"), list):
                    item["keywords"] = []

    # Normalize platform
    if isinstance(fixed.get("platform"), str):
        fixed["platform"] = fixed["platform"].capitalize()

    return fixed


def validate(data):
    issues = 0

    for field in REQUIRED_TOP_LEVEL_FIELDS:
        if field not in data:
            log("ERROR", f"Missing field: {field}")
            issues += 1

    if "stats" in data:
        for field in REQUIRED_STATS_FIELDS:
            if field not in data["stats"]:
                log("ERROR", f"Missing stats.{field}")
                issues += 1
            elif not isinstance(data["stats"][field], int):
                log("WARN", f"stats.{field} should be integer")

    for section in ("posts", "comments"):
        if section in data:
            if not isinstance(data[section], list):
                log("ERROR", f"{section} must be a list")
                issues += 1
            else:
                for i, item in enumerate(data[section], 1):
                    for field in REQUIRED_ITEM_FIELDS:
                        if field not in item:
                            log("ERROR", f"{section}[{i}] missing '{field}'")
                            issues += 1

    return issues


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python validator.py <file.json> [--fix]")
        sys.exit(1)

    file_path = sys.argv[1]
    fix_mode = "--fix" in sys.argv

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    log("OK", "JSON loaded successfully")

    issues = validate(data)

    if fix_mode:
        fixed_data = auto_fix(data)
        output_file = file_path.replace(".json", "_fixed.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(fixed_data, f, indent=4, ensure_ascii=False)
        log("OK", f"Fixed file saved as {output_file}")

    log("OK", f"Validation completed with {issues} issue(s)")


# ✅ CORRECT ENTRY POINT
if __name__ == "__main__":
    main()
