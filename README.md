# Codex Backup · 规则文档备份

只备份手工指定的 AGENTS.md 和 SKILL.md，保留相对路径。Python 3.9+，标准库。适合迁移少量协作规则。

**明文保存。** 仅在自己控制的本地目录使用。先检查文档正文。不要将副本放进公开仓库。此工具不备份聊天、账号、密钥、技能脚本或完整应用状态。

## 用仓库里的虚构样本演练

在仓库根目录执行，确保上一级允许写入且两个目标目录均不存在。

```sh
python backup.py save example ../demo-snapshot AGENTS.md
python backup.py restore ../demo-snapshot ../demo-restored
```

两次都应显示 `Verified files: 1`。比较恢复文件和 example/AGENTS.md。再次向同一目标写入会停止。正式使用时换成自己的源目录和全新目标，多个文件用空格分隔，子目录使用正斜杠，例如 `skills/demo/SKILL.md`。

每次最多 100 份 UTF-8 文档，每份至多 1 MiB。路径仅支持字母、数字、点、短横线和下划线，跳过隐藏目录的需求请通过明确选取文件实现。拒绝链接和已有目标。失败可能留下部分副本，重试请换新目录。

恢复前逐项比对 SHA-256，写入后重新读取。校验值用于发现意外损坏，无法鉴定来源。只恢复可信副本，先审阅规则再手工合并。
