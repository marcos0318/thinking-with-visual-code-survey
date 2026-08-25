# 检索协议与纳入标准

> 截止日：**2026-08-25**  
> 目标：为 *Thinking with Visual Code* survey 建立可复现、可更新的文献筛选流程。

---

## 1. 核心研究问题

本 survey 围绕三个可证伪问题组织，而非预设“视觉必然提升智能”：

1. **视觉状态提供了什么新增信息？**（相对纯文本、caption 或等语义序列化）
2. **后续模型是否真实读取并使用了该视觉状态？**（因果干预可检验）
3. **在预算匹配后，这种读取是否产生净收益？**（accuracy–tokens–latency Pareto）

---

## 2. 术语边界

| 术语 | 定义 | 纳入边界 |
|------|------|----------|
| **Seeing** | 将图像作为静态输入编码 | 仅作背景，不单独纳入 |
| **Reasoning about images** | 对给定图像做问答/理解，推理链可为纯文本 | 仅当讨论中间视觉态或工具闭环时纳入 |
| **Reasoning with images** | 推理过程中生成、编辑、回看或使用视觉中间态 | **核心纳入** |
| **Visual tool** | 裁剪、检测、OCR、分割等外部视觉 API 调用 | 纳入；需区分“调用”与“读取证据” |
| **Visual code** | 具有视觉指称、稳定语法/单元、可组合操作，能在闭环中被写入、执行/渲染、读回和因果干预的中间表示 | **主线概念** |
| **Internal imagery** | 模型内部生成图像或 latent visual token 作为推理状态 | 纳入；需与 post-hoc 解释区分 |

**强意义 visual code** 需同时满足：

- 有视觉 denotation（可对应到空间/对象/关系）
- 有稳定单元与组合语法
- 支持 inspect / edit / execute / simulate 中至少一种操作
- 在 `write → operate → readback → verify` 闭环中被后续步骤使用

普通输入 patch token、一次性 caption、或仅用于展示的生成图 **不自动** 算作 visual code。

---

## 3. 时间范围与来源

### 3.1 时间

- **主范围**：2022-01-01 — 2026-08-25
- **前驱例外**（仅当直接支撑 taxonomy 或认知基础）：
  - Diagrammatic reasoning（Larkin & Simon 1987 等）
  - Symbol grounding（Harnad 1990 等）
  - Perceptual symbols / dual coding（Barsalou 1999, Paivio 1986）
  - Neuro-symbolic VQA、Slot Attention 等奠基工作（≤2021）

### 3.2 优先 venue

ICLR, ICML, NeurIPS, ACL, EMNLP, NAACL, CVPR, ICCV, ECCV, AAAI, TMLR, Nature Machine Intelligence, Cognitive Science, Trends in Cognitive Sciences

### 3.3 元数据优先级

1. 官方 proceedings / ACL Anthology / CVF Open Access / PMLR / OpenReview **接收页**
2. 期刊 DOI 页面
3. arXiv（标注为 preprint）
4. 项目页 / GitHub（辅助，不替代出处）

**规则**：

- `Submitted to X` **不等于** 已录用 → 标为 `preprint`
- 同一论文合并 arXiv 与会议版，优先引用会议版
- 记录 `version_date` 与 `status`（published / workshop / preprint）

---

## 4. 检索策略

### 4.1 种子入口

- Su et al., *Thinking with Images for Multimodal Reasoning* (arXiv:2506.23918)
- [Awesome Think With Images](https://github.com/zhaochen0110/Awesome_Think_With_Images)
- 代表作：Visual Sketchpad, Whiteboard-of-Thought, VisProg, ViperGPT, MVoT, Visual Thoughts, See2Think

### 4.2 检索式（布尔组合）

```
("thinking with images" OR "visual chain of thought" OR "visual chain-of-thought"
 OR "visual sketchpad" OR "whiteboard-of-thought" OR "visualization-of-thought"
 OR "interleaved-modal chain-of-thought" OR "multimodal chain-of-thought")

AND (reasoning OR planning OR manipulation OR tool OR program OR code)

("visual programming" OR "visual code" OR "executable visual" OR ViperGPT OR VisProg)
AND (VLM OR MLLM OR multimodal)

(scene graph OR SVG OR "vector graphics" OR diagram OR sketchpad OR layout)
AND (reasoning OR program)

("visual token" OR "discrete visual" OR "latent visual" OR "perception token"
 OR SEED OR TokenFlow)
AND (reasoning OR multimodal)

("object-centric" OR "relational bottleneck" OR "concept bottleneck"
 OR compositional OR abstraction OR analogy)
AND (vision OR multimodal OR reasoning)

("wrong render" OR "no render" OR "code-only" OR TextCall OR "visual evidence gain"
 OR faithfulness OR "modality collapse")
AND (multimodal OR VLM)
```

### 4.3 数据库与站点

- arXiv (`cs.CV`, `cs.CL`, `cs.AI`, `cs.LG`)
- OpenReview
- ACL Anthology (`site:aclanthology.org`)
- CVF Open Access (`site:openaccess.thecvf.com`)
- NeurIPS / ICML / ICLR proceedings
- Semantic Scholar / Google Scholar（citation snowballing）
- Crossref（DOI 核验）

### 4.4 Snowballing 流程

1. 从种子论文提取 references（backward）
2. 在 Semantic Scholar 查看 citing papers（forward）
3. 对 2025–2026 预印本做月度补检
4. 去重：标题归一化 + arXiv ID + 作者首篇匹配

---

## 5. 纳入标准

论文 **至少满足一项**：

1. 提出或系统使用 **视觉中间态**（生成图、编辑图、草图、diagram、visual token、latent）
2. 将视觉表示形式化为 **可执行/可编辑代码**（program、SVG、scene graph、坐标 DSL）
3. 对 image/no-image、render/no-render、correct/wrong render 等做 **因果干预**
4. 比较 pixels vs code vs text serialization vs symbolic/latent tokens
5. 研究 **faithfulness**、modality dominance、text leakage 或 benchmark contamination
6. 从 **conceptualization / abstraction** 角度改进视觉推理（object-centric、relational bottleneck、concept bottleneck 等）

---

## 6. 排除或降级标准

| 情形 | 处理 |
|------|------|
| 纯 VQA / 文本 CoT，无视觉中间态 | 排除 |
| 仅图像生成/编辑，推理链不读回中间图 | 排除 |
| 只有 demo、案例图、人工挑选轨迹 | 降级为 `D` |
| 无 no-image / text-only / no-render 对照 | 证据等级上限 `C` |
| 混淆额外计算、工具 oracle、检测器注入信息 | 标注 confound |
| 仅 attention 可视化声称因果 | 不采信机制结论 |
| 同一技术报告多版本 | 保留最新，注明差异 |

---

## 7. Taxonomy 编码字段

### 7.1 视觉角色 (`visual_role`)

- `input_evidence` — 静态输入
- `active_perception` — 搜索、裁剪、放大
- `external_memory` — 白板、草图、外部工作区
- `deterministic_compute` — 渲染器/解释器代算
- `simulation` — 世界模型、物理仿真
- `internal_bottleneck` — latent/discrete visual token 瓶颈

### 7.2 表示类型 (`representation`)

`raster_sketch` | `ascii_diagram` | `bbox_coord` | `table` | `scene_graph` | `svg_vector` | `program_dsl` | `discrete_token` | `continuous_latent` | `hybrid_code_render`

### 7.3 反馈拓扑 (`feedback_loop`)

`none` | `single_readback` | `multi_round` | `tree_search` | `verified_loop`

---

## 8. 证据质量评分（0–16）

每项 0–2 分，共 8 维：

| # | 维度 | 2 分标准 |
|---|------|----------|
| 1 | 构念定义 | 明确区分视觉角色与表示 |
| 2 | 语义/信息匹配 | TextCall、等语义 code 对照 |
| 3 | 预算匹配 | token/FLOPs/延迟/采样对齐 |
| 4 | 中间态干预 | wrong/blank/random render 或 TRT |
| 5 | 泄漏检查 | no-image、caption-only、污染检测 |
| 6 | 统计严谨 | CI、多 seed、paired test |
| 7 | 泛化 | 多模型、多任务、OOD |
| 8 | 可复现 | 代码、数据、超参完整 |

**等级**：A (13–16) | B (9–12) | C (5–8) | D (0–4)

**因果主张等级**（独立于 venue）：

- **A**：直接干预中间内容 + 预算匹配
- **B**：强消融，仍有接口/信息量混淆
- **C**：端到端增益，机制未分离
- **D**：案例/演示

---

## 9. “有影响力 arXiv” 判断

满足 **≥2 项** 可纳入核心矩阵：

- 被后续顶会论文引用并作为 baseline
- 发布公开代码/数据/benchmark 且被采用
- 形成命名范式（如 “Visual Sketchpad” 类方法名）
- GitHub stars / 社区讨论显著（辅助，非充分）
- 提供关键因果诊断（如 See2Think、CodeV）

---

## 10. 维护与更新

- **月度**：arXiv 补检 + Awesome list diff
- **季度**：顶会 proceedings 批量导入
- **字段变更**：更新 `data/papers.csv` 表头文档（本文件 §7）
- **版本**：在 README 记录 `last_updated` 与论文总数

---

## 11. Paper Matrix 字段说明

见 [`data/papers.csv`](data/papers.csv) 表头。核心字段：

`cite_key`, `title`, `authors`, `year`, `venue`, `status`, `url`, `arxiv_id`, `category`, `visual_role`, `representation`, `feedback_loop`, `abstraction_level`, `benchmarks`, `causal_controls`, `budget_controls`, `key_finding`, `limitations`, `evidence_grade`, `causal_grade`, `notes`
