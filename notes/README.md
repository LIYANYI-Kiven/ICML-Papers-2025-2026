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
| Writing Guide | [zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide) | 普林斯顿大学刘壮实验室的论文写作指南，用于论文论证、结构、表达及写作规范。 |
| Figure Guide | [zlab-princeton-internal/figure-guide](https://github.com/zlab-princeton-internal/figure-guide) | 同一实验室的科研图表指南，用于规划、设计、绘制和检查论文图表。 |
| AI Paper Checking | [zlab-princeton-internal/ai-paper-checking](https://github.com/zlab-princeton-internal/ai-paper-checking) | 同一实验室的 AI 辅助论文检查提示词和审查工作流，用于投稿前核查论文问题。 |

后三项为同一套资源，来源：[Zhuang Liu Lab at Princeton GitHub](https://github.com/zlab-princeton-internal)。其中 writing-guide 和 figure-guide 是指南，ai-paper-checking 是审查工作流/提示词；它们并不一定都以可安装的 Agent Skill 格式发布。外部资源的性能、适用性与语料统计以项目自身说明为准，使用前应核查版本、许可和指令。

## 三、组合使用原则

1. 选题与实验构思：参考科研方法笔记，先确定问题、假设、真实贡献。
2. 论文写作：使用写作 Skills 和指南辅助组织论证，以实际实验与文献证据为准。
3. 自审与投稿：参照 ICLR 反思，检查 baseline 公平性、论断边界、motivation、消融和 rebuttal 准备。
4. AI 与 Agent 仅辅助研究和写作；所有数字、引用、结果与真实贡献需由作者核验。

最后更新：2026-12-21
