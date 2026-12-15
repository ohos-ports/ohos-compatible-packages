# ohos-compatible-packages

已在 HarmonyOS 平台验证通过的 npm 包列表。这些包可直接在 HarmonyOS 上使用，无需额外适配。

## 📊 统计摘要

> 更新日期：2026-12-15 | 兼容包总数：**79,981**

## 🔍 在线查询

👉 **[点击打开搜索页](https://ohos-ports.github.io/ohos-compatible-packages/)**（支持按包名搜索 + 按字母浏览）

页面提供两个页签：
- **Node 验证结果**：在 HarmonyOS Node.js 运行时验证通过的包（数据在 `data/`）
- **Electron 验证结果**：在鸿蒙 PC Electron 环境验证通过的包（数据在 `data-electron/`）

**按字母浏览**（GitHub Markdown 表格）：

| 字母 | 包数量 | 浏览表格 |
|------|--------|---------|
| 0-9 | 141 | [0-9](data/0-9.md) |
| A | 5,563 | [A](data/a.md) |
| B | 3,278 | [B](data/b.md) |
| C | 5,619 | [C](data/c.md) |
| D | 2,623 | [D](data/d.md) |
| E | 3,988 | [E](data/e.md) |
| F | 2,754 | [F](data/f.md) |
| G | 3,015 | [G](data/g.md) |
| H | 1,665 | [H](data/h.md) |
| I | 2,128 | [I](data/i.md) |
| J | 1,788 | [J](data/j.md) |
| K | 946 | [K](data/k.md) |
| L | 2,593 | [L](data/l.md) |
| M | 3,956 | [M](data/m.md) |
| N | 3,385 | [N](data/n.md) |
| O | 1,746 | [O](data/o.md) |
| P | 4,683 | [P](data/p.md) |
| Q | 257 | [Q](data/q.md) |
| R | 6,142 | [R](data/r.md) |
| S | 7,118 | [S](data/s.md) |
| T | 9,345 | [T](data/t.md) |
| U | 1,666 | [U](data/u.md) |
| V | 2,365 | [V](data/v.md) |
| W | 1,745 | [W](data/w.md) |
| X | 535 | [X](data/x.md) |
| Y | 408 | [Y](data/y.md) |
| Z | 529 | [Z](data/z.md) |

> 💡 在表格页面中可使用浏览器 `Ctrl+F` 搜索包名。

## ⚠️ 免责声明

兼容性验证结果由 AI 自动验证生成，可能存在部分与实际不符的情况。如发现错误：
- [提交 Issue](https://github.com/ohos-ports/ohos-compatible-packages/issues) 反馈
- 或使用 [迁移工具链](https://gitcode.com/OpenHarmonyPCDeveloper/JavaScript_Package_For_HarmonyOS) 自行验证后提交 PR

## 📁 项目结构

```
├── index.html               # GitHub Pages 搜索页
├── gen_packages.py           # 数据生成脚本
├── exclude.txt               # 需鸿蒙化适配的排除列表
└── data/
    ├── index.json            # 索引（总条目数、各文件条目数）
    ├── *.md                  # Markdown 表格（GitHub 在线浏览）
    ├── *.jsonl               # JSONL 格式（命令行 grep/jq 查询）
    └── stats.md              # 统计摘要
```

## 🔗 相关仓库

| 仓库 | 用途 |
|------|------|
| [ohos-ports/ohos-compatible-packages](https://github.com/ohos-ports/ohos-compatible-packages) | 已验证兼容的 npm 包（本仓库） |
| [ohos-ports/ohos-ports](https://github.com/ohos-ports/ohos-ports) | 需鸿蒙化编译的包（@ohos-ports scope） |
| [JavaScript_Package_For_HarmonyOS](https://gitcode.com/OpenHarmonyPCDeveloper/JavaScript_Package_For_HarmonyOS) | 迁移验证工具链（GitCode） |

## 📖 使用方式

### 在线查询

访问 [搜索页](https://ohos-ports.github.io/ohos-compatible-packages/)，输入包名即可搜索，或按字母浏览。

### 命令行查询

```bash
git clone https://github.com/ohos-ports/ohos-compatible-packages.git
cd ohos-compatible-packages

# 模糊搜索
grep "lodash" data/l.jsonl

# 精确搜索
jq -c 'select(.name == "lodash")' data/l.jsonl
jq -c 'select(.name == "@babel/core")' data/b.jsonl
```

### 程序中引用

```javascript
const fs = require('fs');
const packages = fs.readFileSync('data/l.jsonl', 'utf8')
  .trim().split('\n').map(JSON.parse);
```

## 🔧 数据更新

```bash
# 1. 更新 xlsx 源数据
# 2. 运行生成脚本（自动排除 exclude.txt 中的包）
python3 gen_packages.py <xlsx文件路径>
# 3. 提交
git add -A && git commit -m "update: 新增 N 个验证通过的包"
git push
```

## 许可证

MIT
