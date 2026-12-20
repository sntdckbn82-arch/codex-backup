"""Copy selected rule files into a fresh directory. Python 3.9+."""
from pathlib import Path
import argparse
import hashlib
import json
import stat


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def safe(path):
    for p in [*reversed(path.parents), path]:
        st = p.lstat()
        check(not stat.S_ISLNK(st.st_mode) and not getattr(st, "st_file_attributes", 0) & 1024,
              "Links and reparse points are unsupported")
    check(stat.S_ISREG(st.st_mode) and 0 < st.st_size <= 2**20, "Expected small regular file")
    return path.read_bytes()


def validate(names):
    check(0 < len(names) <= 100 and len(set(names)) == len(names), "Invalid selection")
    check(len({n.casefold() for n in names}) == len(names), "Case collision")
    for name in names:
        parts = name.split("/")
        check(len(parts) <= 12 and all(p and not p.startswith(".") and
              all(c.isalnum() or c in "-_." for c in p) and not p.endswith(".")
              and not Path(p).is_reserved() for p in parts), "Invalid relative name")
        check(parts[-1] in ("AGENTS.md", "SKILL.md", "openai.yaml", "README.md", "check_files.py"), "Unsupported file")


def transfer(src, dst, names=None):
    restoring = names is None
    if restoring:
        manifest = json.loads(safe(src / "manifest.json"))
        check(isinstance(manifest, dict), "Invalid manifest")
        names = list(manifest)
    validate(names)
    data, hashes = {}, {}
    for name in names:
        content = safe(src / name)
        content.decode("utf-8")
        data[name] = content
        hashes[name] = hashlib.sha256(content).hexdigest()
    if restoring:
        check(manifest == hashes, "Digest mismatch")
    dst.mkdir(mode=0o700, exist_ok=False)
    if not restoring:
        data["manifest.json"] = json.dumps(hashes, indent=2).encode()
    for name, content in data.items():
        path = dst / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(content)
        check(safe(path) == content, "Readback failure")
    print("Verified files:", len(names))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["save", "restore"])
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("files", nargs="*")
    args = parser.parse_args()
    if args.action == "restore" and args.files:
        parser.error("Restore uses the manifest")
    try:
        transfer(args.source.absolute(), args.destination.absolute(),
                 args.files if args.action == "save" else None)
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        raise SystemExit("Stopped: " + type(exc).__name__ + ". Check inputs and use a fresh destination.")
