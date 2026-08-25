# Thinking with Visual Code Survey

> 证据驱动的中文综述研究底稿：*reasoning with images* 能否通过 **visual code**、符号化 visual tokens，以及 **conceptualization / abstraction** 构成更可靠的推理介质。

**版本** v0.1 · **最后更新** 2026-08-25 · **核心文献** 79 篇

---

## 核心问题

本 survey 不预设「视觉必然提升智能」，而围绕三个可证伪问题：

1. 视觉中间态提供了什么**新增信息**？
2. 模型是否**真实读取**并使用了该状态？
3. 预算匹配后是否产生**净收益**？

## 主要结论（摘要）

| 主张 | 证据强度 |
|------|----------|
| 特定任务上中间视觉态有工程价值 | 强 |
| 匹配信息时视觉表征有独特因果价值 | 中-强（空间/几何/规划） |
| 视觉提升一般智能或人类式思维 | 弱 |
| Latent visual token 承载有效推理内容 | 弱-中（content–utility gap） |

**Visual code** 定义为：具备视觉指称、稳定语法、可组合操作，并能在 `write → operate → readback → verify` 闭环中被因果使用的中间表示。当前最有希望的是 **混合闭环**（code → render → readback），而非单一 token 格式。

## 文件导航

| 文件 | 说明 |
|------|------|
| [`survey_zh.md`](survey_zh.md) | 中文综述正文（定义、taxonomy、证据综合、研究议程） |
| [`data/papers.csv`](data/papers.csv) | 79 篇论文矩阵（可筛选、可扩展） |
| [`references.bib`](references.bib) | BibTeX 引用库（与 CSV `cite_key` 对齐） |
| [`search_protocol.md`](search_protocol.md) | 检索协议、纳入/排除标准、证据评级规则 |
| [`dashboard/index.html`](dashboard/index.html) | **交互式看板**（筛选、排序、展开详情；双击本地打开） |

## 与已有综述的差异

[Su et al., 2025 — *Thinking with Images for Multimodal Reasoning*](https://arxiv.org/abs/2506.23918) 提供了有价值的三阶段框架（tool → manipulation → imagination）。本仓库：

- 以 **visual code** 为主线概念，而非仅按时间演进
- 强调 **因果干预**（wrong-render、TextCall、token replacement）区分依赖与效用
- 系统纳入 **conceptualization / abstraction** 文献（object-centric、relational bottleneck、diagrammatic structure）
- 对「视觉只是 tool」与「视觉是推理介质」采取**中性、证据驱动**立场

## Taxonomy 速览

**视觉角色**：input_evidence · active_perception · external_memory · deterministic_compute · simulation · internal_bottleneck

**表示类型**：raster_sketch · ascii_diagram · bbox_coord · table · scene_graph · svg_vector · program_dsl · discrete_token · continuous_latent · hybrid_code_render

**反馈拓扑**：none · single_readback · multi_round · tree_search · verified_loop

## 使用方式

```bash
# 浏览论文矩阵
head -5 data/papers.csv

# 打开交互式看板（或双击 dashboard/index.html）
# Windows: start dashboard/index.html

# 更新 CSV 后重建看板
python scripts/build_dashboard.py
```

按 [`search_protocol.md`](search_protocol.md) 的流程可月度/季度更新文献。

## 维护

- **月度**：arXiv 补检 + [Awesome Think With Images](https://github.com/zhaochen0110/Awesome_Think_With_Images) diff
- **季度**：顶会 proceedings 批量导入
- 新增论文：同时更新 `papers.csv`、`references.bib`，并在 `survey_zh.md` 相应章节补充

## 许可与引用

本项目为学术研究底稿。若在工作中使用，请引用核心文献原文。入口综述：

```bibtex
@article{su2025survey,
  title={Thinking with Images for Multimodal Reasoning: Foundations, Methods, and Future Frontiers},
  author={Su, Zhaochen and others},
  journal={arXiv preprint arXiv:2506.23918},
  year={2025}
}
```

## 贡献

欢迎通过 Issue / PR 补充文献、修正元数据或扩展章节。请遵循 `search_protocol.md` 中的纳入标准与证据评级规则。
