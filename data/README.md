# HarmonyOS NPM 兼容包列表数据

本目录包含已在 HarmonyOS 平台验证通过的 npm 包列表数据。

## 目录结构

```
data/
├── index.json              # 索引：总条目数、各文件条目数、最后更新日期
├── stats.md                # 统计摘要（自动生成，供 README 引用）
├── a.jsonl ~ z.jsonl       # 按首字母拆分的包列表（含 scoped 包）
└── 0-9.jsonl               # 首字母为数字的包
```

## 数据格式

每个 JSONL 文件每行一个 JSON 对象：

```json
{"name": "lodash", "version": "4.17.21"}
{"name": "@babel/core", "version": "8.0.0"}
{"name": "react", "version": "latest"}
```

| 字段 | 类型 | 说明 |
|------|------|------|
| `name` | string | npm 包名（含 scope） |
| `version` | string | 验证时的版本号，`latest` 表示未记录具体版本 |

## 查询方式

```bash
# 模糊搜索
grep "lodash" data/l.jsonl

# 精确搜索（使用 jq）
jq -c 'select(.name == "lodash")' data/l.jsonl
jq -c 'select(.name == "@babel/core")' data/b.jsonl
```

## 维护方式

1. 更新 xlsx 源数据
2. 运行生成脚本：`python3 gen_packages.py`
3. 脚本全量重新生成所有 JSONL 文件、index.json 和 stats.md
4. `git add -A && git commit -m "update: 新增 N 个验证通过的包"`
