"""Validate bilingual alignment and local assets, not translation quality. Stdlib only."""
import argparse
import json
from pathlib import Path


def index_rows(rows, label, errors):
    if not isinstance(rows, list):
        errors.append(f"{label}: expected a JSON array")
        return {}
    if not rows:
        errors.append(f"{label}: empty list")
    result = {}
    for i, row in enumerate(rows):
        where = f"{label}[{i}]"
        if not isinstance(row, dict):
            errors.append(f"{where}: expected an object")
            continue
        key = row.get("id")
        if not isinstance(key, str) or not key.strip():
            errors.append(f"{where}: missing or invalid id")
            continue
        if key in result:
            errors.append(f"{label}: duplicate id: {key}")
        result[key] = row
    return result


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def check(rows, source=None, assets=None, base=Path(".")):
    errors, warnings = [], []
    translated = index_rows(rows, "segments", errors)
    original = index_rows(source, "source", errors) if source is not None else None
    if original is None:
        warnings.append("No source inventory: source coverage and retained exemptions not verified")
    else:
        missing = sorted(original.keys() - translated.keys())
        extra = sorted(translated.keys() - original.keys())
        errors.extend(f"missing segment: {key}" for key in missing)
        errors.extend(f"unexpected segment: {key}" for key in extra)
        if not missing and not extra and list(original) != list(translated):
            errors.append("segment order differs from source inventory")
        for key, item in original.items():
            if not nonempty(item.get("en")):
                errors.append(f"source {key}: missing en")
            if not isinstance(item.get("translate", True), bool):
                errors.append(f"source {key}: translate must be boolean")
    referenced = set()
    for key, row in translated.items():
        src = original.get(key) if original is not None else None
        if not nonempty(row.get("en")):
            errors.append(f"{key}: missing en")
        if src is not None and row.get("en") != src.get("en"):
            errors.append(f"{key}: original text changed")
        retained = src is not None and src.get("translate", True) is False
        if retained:
            if row.get("status") != "retained":
                errors.append(f"{key}: source-preserved item must have retained status")
        else:
            if not nonempty(row.get("zh")):
                errors.append(f"{key}: missing zh")
            if row.get("status") not in ("translated", "checked"):
                errors.append(f"{key}: unfinished or invalid status")
            if nonempty(row.get("zh")) and row.get("zh") == row.get("en"):
                warnings.append(f"{key}: en and zh identical; review if translation is needed")
        ids = row.get("asset_ids", [])
        if not isinstance(ids, list) or any(not nonempty(x) for x in ids):
            errors.append(f"{key}: asset_ids must be an array of nonempty strings")
        else:
            referenced.update(ids)
        if src is not None:
            src_ids = src.get("asset_ids", [])
            if not isinstance(src_ids, list) or any(not nonempty(x) for x in src_ids):
                errors.append(f"source {key}: invalid asset_ids")
            else:
                referenced.update(src_ids)
                if ids != src_ids:
                    errors.append(f"{key}: asset references differ from source")
    if assets is None:
        if referenced:
            errors.append("asset references found; provide --assets to validate them")
    elif isinstance(assets, list) and not assets:
        errors.extend(f"unknown asset: {key}" for key in sorted(referenced))
    else:
        inventory = index_rows(assets, "assets", errors)
        errors.extend(f"unknown asset: {key}" for key in sorted(referenced - inventory.keys()))
        for key, asset in inventory.items():
            path = asset.get("path")
            if not nonempty(path) or not (base / path).is_file():
                errors.append(f"asset {key}: missing file")
            label_ids = asset.get("label_segment_ids", [])
            if not isinstance(label_ids, list) or any(not nonempty(x) for x in label_ids):
                errors.append(f"asset {key}: invalid label_segment_ids")
            else:
                errors.extend(f"asset {key}: missing label segment {x}"
                              for x in label_ids if x not in translated)
    return {"segments": len(translated), "errors": errors, "warnings": warnings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("segments", type=Path)
    parser.add_argument("--source", type=Path)
    parser.add_argument("--assets", type=Path)
    args = parser.parse_args()
    try:
        def read(path):
            value = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(value, list):
                raise ValueError(f"{path.name}: expected a JSON array")
            return value
        result = check(read(args.segments),
                       read(args.source) if args.source else None,
                       read(args.assets) if args.assets else None,
                       args.assets.resolve().parent if args.assets else args.segments.resolve().parent)
    except (OSError, ValueError) as exc:
        result = {"segments": 0, "errors": [str(exc)], "warnings": []}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return bool(result["errors"])


if __name__ == "__main__":
    raise SystemExit(main())
