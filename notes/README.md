# 科研方法、论文写作与审稿资源

本目录为独立科研方法笔记与外部资源索引，与仓库中的 ICML 官方论文元数据和摘要数据分开维护。笔记中的用户提供案例或观点不代表 ICML 官方立场。

## 一、科研方法与投稿经验

| 文件 | 主要内容 |
| --- | --- |
| [“焚决”：效率–性能权衡与成本补偿](./efficiency-tradeoff-method.md) | 选择效率基线、放宽预算、互补优化、论证与验证 |
| [一种简单却高效的论文创新方法](./baseline-module-adaptation-method.md) | 顶会基线复现、模块解构、同期替换、领域适配、消融 |
| [ICLR 223 → 233 → Accept：审稿与科研反思](./iclr-review-rebuttal-reflection.md) | 避免 overclaim、公平基线、提前准备 rebuttal、motivation driven、通过消融获得 insight |

以上笔记均保留用户提供的原文，并补充可执行的研究与验证原则。

## 二、论文写作 Skills 与指南

| 资源 | GitHub / 项目链接 | 用途 |
| --- | --- | --- |
| Best-Paper-Writing-Skill | [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) · [项目网页](https://gulucaptain.github.io/Best-Paper-Writing-Skill/) | 根据项目自述，从 60 篇 CVPR、ICCV、NeurIPS 获奖论文总结写作模式，为 Claude Code 和 Codex 提供摘要、引言、方法、实验与图表组织辅助。 |
| Writing-guide（同名候选：论文写作 Skill） | [write-with-ai/paper-writing-guide](https://github.com/write-with-ai/paper-writing-guide) | 学术论文写作结构、表述、审阅及各章节的组织原则。 |
| Writing-guide（同名候选：检查清单） | [SYSUSELab/academic-writing-guide](https://github.com/SYSUSELab/academic-writing-guide) | 中文科研写作教程和图表、正文、引文、参考文献检查清单。 |
| Writing-guide（同名候选：科研人员指南） | [msimchowitz/writing-skills — human-writing-guide](https://github.com/msimchowitz/writing-skills/tree/main/for-humans/human-writing-guide) | 面向研究人员的论文写作指南，并配套独立的 Agent 写作 Skills。 |

说明：Best-Paper-Writing-Skill 已确认与用户所提名称对应；“writing-guide”目前有多个可识别的同名或近似项目，此处暂列相关的经过检索的候选链接，待明确作者/仓库后再将指定项目标记为正式条目。外部资源的性能、适用性与语料统计以项目自身说明为准，使用前应核查版本、许可和指令。

## 三、组合使用原则

1. 选题与实验构思：参考科研方法笔记，先确定问题、假设、真实贡献。
2. 论文写作：使用写作 Skills 和指南辅助组织论证，以实际实验与文献证据为准。
3. 自审与投稿：参照 ICLR 反思，检查 baseline 公平性、论断边界、motivation、消融和 rebuttal 准备。
4. AI 与 Agent 仅辅助研究和写作；所有数字、引用、结果与真实贡献需由作者核验。

最后更新：2026-12-21
