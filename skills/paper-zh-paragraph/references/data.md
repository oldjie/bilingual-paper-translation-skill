# 数据与检查

在任务目录保存：`project.json`（指纹、范围、输出选项、阶段、下一批 ID）、`source-extracted.json`（已核对原文清单）、`segments.json`（翻译结果）、`glossary.json`、`assets.json`、`assets/`、`checks.json` 和 `output/`。按环境规则持久保存；不要硬编码会话路径。

原文清单为有序 JSON 数组；`translate` 默认 true，只有姓名、检索信息等原样保留条目设为 false：

```json
[
  {"id":"s01-p001","kind":"paragraph","source_pages":[1],"en":"Original paragraph.","translate":true,"asset_ids":[]},
  {"id":"ref01","kind":"reference","source_pages":[3],"en":"Author. Original title. 2024.","translate":false,"asset_ids":[]}
]
```

译文数组保留相同 ID、顺序和 `en`；新增 `zh` 与 `status`。需翻译条目的状态为 `pending` → `translated` → `checked`，原样保留条目设 `retained`，其 `zh` 可为空。`checked` 只代表已实际逐段核对。

```json
{"id":"s01-p001","kind":"paragraph","source_pages":[1],"en":"Original paragraph.","zh":"对应中文段落。","status":"translated","asset_ids":[]}
```

资产清单为数组，每项含 `id`、`kind`（figure/table/equation）、`source_pages`、`bbox`（PDF 时）、`path`（相对任务目录）、`number`；可增加 `label_segment_ids`。优先保存矢量区域或原始资源；图片路径指向实际用于排版的完整资产。术语表仅保留当前文献实际需要的术语和译法。

从任务目录运行（将路径替换为技能实际位置）：

```bash
python <skill-dir>/scripts/check_segments.py segments.json --source source-extracted.json --assets assets.json
```

检查脚本验证 ID、顺序、原文一致性、完成状态、资产引用及文件存在性；省略 `--source` 仅作初步检查，不作为最终覆盖验收。它不能发现未录入原文清单的内容，也不能判断翻译质量或裁剪是否正确。将人工核对与版面检查结果另写入 `checks.json`；不要由检查脚本自动授予 checked。

每批只读相关条目、术语和少量前后文；原文和资产提取一次复用。修改排版不重新翻译，换版先比对内容。不要把整篇数据反复打印到上下文。
