"""Encrypted snapshots of explicitly selected text files. Requires cryptography."""
import argparse
import base64
import getpass
import json
import os
from pathlib import Path
import warnings
from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from backup import check, safe, validate


def cipher(password, salt):
    kdf = Scrypt(salt=salt, length=32, n=2**17, r=8, p=1)
    return Fernet(base64.urlsafe_b64encode(kdf.derive(password.encode())))


def save(src, dst, names, password):
    validate(names)
    files = {n: safe(src / n).decode("utf8") for n in names}
    payload = json.dumps(files, ensure_ascii=False).encode()
    check(len(payload) <= 8 * 1024**2, "Snapshot too large")
    salt = os.urandom(16)
    box = cipher(password, salt)
    blob = b"CT01" + salt + box.encrypt(payload)
    with dst.open("xb") as out:
        out.write(blob)
    check(dst.read_bytes() == blob and box.decrypt(blob[20:]) == payload, "Readback failed")


def restore(src, dst, password):
    with src.open("rb") as stream:
        blob = stream.read(12 * 1024**2 + 1)
    check(len(blob) <= 12 * 1024**2 and blob.startswith(b"CT01"), "Invalid format")
    files = json.loads(cipher(password, blob[4:20]).decrypt(blob[20:]))
    check(isinstance(files, dict), "Invalid snapshot")
    validate(list(files))
    check(all(isinstance(v, str) and 0 < len(v.encode()) <= 2**20 for v in files.values()), "Invalid file")
    dst.mkdir(mode=0o700)
    for name, content in files.items():
        target = dst / name
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as f:
            f.write(content.encode())
        check(safe(target) == content.encode(), "Readback failed")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["save", "restore"])
    p.add_argument("source", type=Path)
    p.add_argument("destination", type=Path)
    p.add_argument("files", nargs="*")
    args = p.parse_args()
    warnings.simplefilter("error", getpass.GetPassWarning)
    try:
        pwd = getpass.getpass("Passphrase: ")
        if args.action == "save":
            check(len(pwd) >= 12 and pwd == getpass.getpass("Repeat: "), "Check password")
            save(args.source.absolute(), args.destination.absolute(), args.files, pwd)
        else:
            check(not args.files, "Restore takes no file list")
            restore(args.source.absolute(), args.destination.absolute(), pwd)
    except (InvalidToken, OSError, EOFError, ValueError, TypeError, getpass.GetPassWarning):
        raise SystemExit("Stopped. Check password, names, permissions and snapshot.")
    print("Readback OK")
