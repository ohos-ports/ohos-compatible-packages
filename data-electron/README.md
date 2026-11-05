# Electron 验证结果数据

本目录存放 **在鸿蒙 PC Electron（34/37/40）环境验证通过** 的 npm 包列表。

数据格式与 `../data/`（Node 验证结果）完全一致：

- `a.jsonl` ~ `z.jsonl`、`0-9.jsonl`：按首字母拆分的包列表，每行一个 JSON 对象 `{"name": "包名", "version": "版本"}`
- `index.json`：索引（总条目数、各文件条目数、最后更新日期），`files` 的 key 必须是 `<字母>.jsonl`
- `stats.md`：统计摘要（可选）

首字母规则：普通包取包名首字母；scoped 包（如 `@scope/pkg`）取 `@` 后首字母；非字母归入 `0-9`。

生成数据后，网页上「Electron 验证结果」页签即可搜索浏览。
