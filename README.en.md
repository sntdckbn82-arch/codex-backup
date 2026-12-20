# Codex Toolkit · Backup

[中文](README.md) · Independent community project · v1.0.0

Save selected files and restore to a fresh folder. The basic command creates plaintext. Use Python 3.10+ from the repository root.

```sh
python backup.py save example ../demo-snapshot AGENTS.md
```

Restore with python backup.py restore ../demo-snapshot ../demo-restored. For encrypted snapshots install requirements.txt and use vault.py instead. Keep the passphrase offline. No account or conversation export.

Run `python -B test_toolkit.py` for local checks. The preview shows synthetic test output.

![Test run](preview.svg)

[MIT](LICENSE) · [Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md)

[Network Helper](https://github.com/sntdckbn82-arch/codex-network-helper) · [Workspace](https://github.com/sntdckbn82-arch/codex-workspace) · [Skills](https://github.com/sntdckbn82-arch/codex-skills) · [AGENTS.md](https://github.com/sntdckbn82-arch/awesome-agents-md) · [Backup](https://github.com/sntdckbn82-arch/codex-backup)
