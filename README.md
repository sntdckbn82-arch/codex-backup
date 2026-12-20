# Codex Toolkit · Backup

**规则与技能文件备份** · [English](README.en.md)

独立社区项目 · v1.0.0 · Python 3.10+。在仓库根目录运行以下示例。

```sh
python backup.py save example ../demo-snapshot AGENTS.md
```

## 可选加密模式

在独立 Python 环境安装依赖。口令只在终端交互输入，至少 12 个字符，请使用独立长口令并离线保管。忘记口令无法恢复。

```sh
python -m pip install -r requirements.txt
python vault.py save example ../rules.ct AGENTS.md
python vault.py restore ../rules.ct ../restored
```

使用 cryptography 的 Scrypt 与 Fernet。密文仍可反映时间和大致大小。序列化内容最多 8 MiB。恢复文件是明文，请选可信的本地目录。仅恢复可信来源，先审查脚本再使用。

## 基础明文模式

只备份手工指定的 AGENTS.md、SKILL.md、openai.yaml、README.md 和 check_files.py，保留相对路径。Python 3.9+，标准库。适合迁移少量协作规则。

**明文保存。** 仅在自己控制的本地目录使用。先检查文档正文。不要将副本放进公开仓库。此工具不备份聊天、账号、密钥、其他脚本或完整应用状态。

## 用仓库里的虚构样本演练

在仓库根目录执行，确保上一级允许写入且两个目标目录均不存在。

```sh
python backup.py save example ../demo-snapshot AGENTS.md
python backup.py restore ../demo-snapshot ../demo-restored
```

两次都应显示 `Verified files: 1`。比较恢复文件和 example/AGENTS.md。再次向同一目标写入会停止。正式使用时换成自己的源目录和全新目标，多个文件用空格分隔，子目录使用正斜杠，例如 `skills/demo/SKILL.md`。

每次最多 100 份 UTF-8 文档，每份至多 1 MiB。路径仅支持字母、数字、点、短横线和下划线，跳过隐藏目录的需求请通过明确选取文件实现。拒绝链接和已有目标。失败可能留下部分副本，重试请换新目录。

恢复前逐项比对 SHA-256，写入后重新读取。校验值用于发现意外损坏，无法鉴定来源。只恢复可信副本，先审阅规则再手工合并。


## 测试输出

运行 `python -B test_toolkit.py`。图中为合成样本的测试输出。

![Test run](preview.svg)

[MIT](LICENSE) · [Privacy](PRIVACY.md) · [Changelog](CHANGELOG.md)

[Network Helper](https://github.com/sntdckbn82-arch/codex-network-helper) · [Workspace](https://github.com/sntdckbn82-arch/codex-workspace) · [Skills](https://github.com/sntdckbn82-arch/codex-skills) · [AGENTS.md](https://github.com/sntdckbn82-arch/awesome-agents-md) · [Backup](https://github.com/sntdckbn82-arch/codex-backup)
