# ICML 2025–2026 论文与摘要汇总

本仓库用于系统整理 **ICML 2025 和 ICML 2026 主会正式论文**的书目信息与英文摘要，并保留每篇论文的官方出处，便于检索、统计、阅读和后续科研分析。

## 官方数据来源

- **ICML 2025：** [PMLR Volume 267](https://proceedings.mlr.press/v267/)
- **ICML 2026：** [PMLR Volume 306](https://proceedings.mlr.press/v306/)

以 PMLR 正式论文集为准，不混入 workshop、未录用投稿或未经核实的预印本。

## 目录结构

```text
.
├── data/
│   ├── papers.json          # 论文完整记录（含摘要）
│   ├── papers.csv           # CSV 表格
│   └── README.md
├── scripts/
│   └── collect_pmlr.py      # 下载并解析 PMLR 官方 BibTeX
├── .github/workflows/
│   └── update-papers.yml    # 手动和定期更新
├── README.md
├── README_CN.md
├── CITATION.cff
└── requirements.txt
```

## 本地运行

需要 Python 3.10 或更高版本：

```bash
python -m pip install -r requirements.txt
python scripts/collect_pmlr.py
```

脚本会下载两个 PMLR 卷的官方 BibTeX 文件，提取论文元数据和摘要，并生成 UTF-8 编码的 JSON、CSV 文件。

## 首次收集结果

首次成功同步官方数据源，共收集 **9,882 篇论文**：
- ICML 2025 / PMLR 267：**3,330** 条记录
- ICML 2026 / PMLR 306：**6,552** 条记录

本次官方 BibTeX 数据中的 9,882 条记录均包含摘要。自动检查未发现重复论文 ID，也没有标题、作者、摘要、PMLR 原文链接或 PDF 链接缺失的记录。

## 数据字段

每条记录尽可能包含：论文 ID、年份、会议名称、PMLR 卷号、可读标题及原始 BibTeX 标题、作者、保留原始格式的摘要及纯文本摘要、页码、PMLR 官方页面、PDF、OpenReview、BibTeX 来源和抓取时间。官方来源没有提供的字段留空，不进行猜测补全。

## 自动更新

GitHub Actions 支持手动触发和每周定期更新；检测到数据变化时，会自动提交更新后的数据文件。

## 版权与引用

PMLR 的 [Publication Agreement](https://proceedings.mlr.press/pmlr-license-agreement.html) 规定作者向公众授予文章的 **CC BY 4.0** 许可，并要求注明原始论文集出版信息及链接到 PMLR 原文页面。

本仓库中的摘要取自 PMLR 官方 BibTeX 记录。每条记录均保留原论文页面和 BibTeX 来源链接，以便核验和正确署名。仓库中的脚本及数据处理代码采用 MIT 许可；代码许可不取代单篇论文适用的来源许可。如某篇论文另有具体权利声明，应以该论文声明为准。

## 纠错

请提交 GitHub Issue，并附上 PMLR 原文链接及需要修正的字段。请勿在没有一手来源的情况下提交推测性修改。
