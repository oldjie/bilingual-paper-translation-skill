<div align="center">

<img src="skills/paper-zh-paragraph/assets/icon.svg" width="48" alt="论文中英对照">

# 论文中英对照

**英文一段，中文一段。图表公式，保留原貌。**

将英文论文整理为可直接阅读的双语文档。

[![License: MIT](https://img.shields.io/badge/License-MIT-2563eb.svg?style=flat-square)](LICENSE)
![逐段对照](https://img.shields.io/badge/阅读-逐段对照-0f766e?style=flat-square)
![保留图表公式](https://img.shields.io/badge/排版-保留图表公式-475569?style=flat-square)

</div>

## 阅读效果

| 逐段对照 | 公式原貌 |
| :---: | :---: |
| <img src="docs/images/paragraph-preview.png" width="320" alt="英文原段后紧跟中文译段"> | <img src="docs/images/formula-preview.png" width="320" alt="保留原公式的矩阵、上下标与编号，并翻译说明文字"> |

<sub>示例节选自 [FAST-LIVO2](https://arxiv.org/abs/2408.14035) 的中英对照结果。</sub>

## 适合怎样读论文

- **对着原文读**：英文段落后紧跟中文，合并跨栏、跨页续段，术语前后一致。
- **连同图表读**：复用原图、原表和公式，保留数字、符号、编号；图注双语，图内标签和表头附中文对应。
- **从头读到补充材料**：覆盖正文、脚注、算法说明和已提供的补充材料，保留参考文献检索信息。
- **接着上次读**：缓存原文、术语、译文和图表资产；中断后继续，调整字体和排版时复用译文。

默认生成一份双语 PDF。纯中文版、重点标记或 DOCX 可按需指定。

## 安装与使用

使用 [Skills CLI](https://github.com/vercel-labs/skills) 安装（Node.js 22.20+）：

```bash
npx skills add oldjie/paper-zh-paragraph --skill paper-zh-paragraph
```

也可以将 [`skills/paper-zh-paragraph`](skills/paper-zh-paragraph) 文件夹导入所用工具的技能目录。运行环境需具备对应的文档处理与导出能力。

上传英文文献，然后发送：

```text
使用 paper-zh-paragraph，将附件完整制作为逐段中英对照 PDF。
图表和公式保留原貌，图注、图内标签和表头提供中文对应。
```

支持 PDF、扫描件、DOCX、LaTeX、HTML 和粘贴文本。继续长文任务时，可直接说“沿用已有数据，继续未完成部分”。

<details>
<summary>流程与覆盖检查</summary>

以独立原文清单和稳定段落 ID 维护对应关系，再核对翻译范围与实际排版。

- [提取与分段](skills/paper-zh-paragraph/references/extraction.md)
- [图表保真与排版](skills/paper-zh-paragraph/references/layout.md)
- [数据约定与断点恢复](skills/paper-zh-paragraph/references/data.md)

校验脚本仅依赖 Python 3 标准库，从翻译任务目录运行：

```bash
python /path/to/paper-zh-paragraph/scripts/check_segments.py \
  segments.json --source source-extracted.json --assets assets.json
```

检查漏段、重复 ID、顺序变化、原文改动、未完成译文及资产缺失；翻译准确性和视觉效果另行核对。

</details>

## 许可

技能与代码采用 [MIT License](LICENSE)。论文示例保留原文来源。
