"""Local smoke tests. Run without Python optimization."""
from pathlib import Path
import tempfile

if not __debug__:
    raise SystemExit("Run without -O")


def reject(kind, fn, *args):
    try:
        fn(*args)
    except kind:
        return
    raise AssertionError("Expected rejection")


def run(root):
    from backup import transfer, validate
    src = Path(__file__).parent.absolute() / "example"
    names = ["AGENTS.md"]
    transfer(src, root / "plain", names)
    transfer(root / "plain", root / "copy")
    assert (root / "copy" / names[0]).read_bytes() == (src / names[0]).read_bytes()
    reject(FileExistsError, transfer, root / "plain", root / "copy")
    reject(ValueError, validate, ["../AGENTS.md"])
    (root / "plain" / names[0]).write_text("changed")
    reject(ValueError, transfer, root / "plain", root / "invalid")
    print("PASS  Copy, readback and digest checks")
    try:
        from vault import save, restore, InvalidToken
    except ModuleNotFoundError as exc:
        if exc.name != "cryptography":
            raise
        print("SKIP  Install cryptography for vault tests")
    else:
        import secrets
        password = secrets.token_urlsafe()
        archive = root / "rules.ct"
        save(src, archive, names, password)
        restore(archive, root / "clear", password)
        assert (root / "clear" / names[0]).read_bytes() == (src / names[0]).read_bytes()
        print("PASS  Encrypted round trip")
        reject(InvalidToken, restore, archive, root / "bad", secrets.token_urlsafe())
        archive.write_bytes(archive.read_bytes()[:-7])
        reject(InvalidToken, restore, archive, root / "bad", password)
        assert not (root / "bad").exists()
        print("PASS  Wrong password and damaged archive")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        run(Path(temp))
