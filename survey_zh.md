# Thinking with Visual Code：多模态视觉推理综述

> **版本**：v0.1 · 截止日 2026-08-25  
> **定位**：证据驱动的中文研究底稿，聚焦 *reasoning with images* 能否通过 **visual code**、符号化 visual tokens，以及 **conceptualization / abstraction** 获得更可靠的推理介质。  
> **与已有综述的差异**：不采用「tool → manipulation → imagination = 智能升级」的单线叙事，而围绕三个可证伪问题组织全文。

---

## 摘要

近年来多模态大模型（MLLM/VLM）在视觉问答、图表理解、空间推理等任务上进展显著，但社区对「视觉究竟扮演什么角色」存在明显分歧：一派认为视觉主要是**外部工具或接口**，真正提升来自语言规划、额外计算或检索；另一派则认为模型正在形成**可操作的视觉中间态**——草图、diagram、程序、scene graph 或 latent visual token——作为推理的工作记忆。

本综述提出 **visual code** 作为统一分析框架：只有具备视觉指称、稳定语法、可组合操作，并能在 `write → operate → readback → verify` 闭环中被因果使用的中间表示，才构成强意义的视觉代码。我们系统梳理 2022–2026 年 NLP/ML/CV 顶会及重要 arXiv 工作（共 79 篇核心文献，见 [`data/papers.csv`](data/papers.csv)），综合正反证据后给出三点结论：

1. **任务层效用已基本成立**：在空间变换、几何、目标跟踪、图表和规划中，中间视觉表征经常显著提高准确率。
2. **表征特异的因果证据正在出现**，但局限于特定任务与工具链；不能外推为「通用智能提升」或「人类式视觉思维」。
3. **最优表示是任务相关的率失真权衡**：raster 擅长 grounding，program/SVG/scene graph 擅长组合与可验证性，latent token 紧凑但可解释性与因果性最弱。

我们进一步从 object-centric learning、concept bottleneck、relational abstraction 和 diagrammatic reasoning 角度，论证 **conceptualization 与 abstraction** 可能是改进 thinking with images 的关键杠杆，并给出 8 条可检验研究假设与未来 benchmark 设计建议。

**关键词**：thinking with images · visual code · multimodal chain-of-thought · visual programming · symbolic visual tokens · conceptualization · abstraction · causal evaluation

---

## 1. 问题界定

### 1.1 五个易混淆概念

| 概念 | 含义 | 典型例子 |
|------|------|----------|
| **Seeing** | 图像作为静态输入编码 | 标准 VQA |
| **Reasoning about images** | 对给定图像推理，链可为纯文本 | 文本 CoT + 图像输入 |
| **Reasoning with images** | 推理中生成/编辑/回看视觉中间态 | Visual Sketchpad, MVoT |
| **Visual tool** | 调用外部视觉 API（检测、OCR、裁剪） | VisProg, ViperGPT, DeepEyes |
| **Visual code** | 可写入、操作、读回、验证的中间视觉表示 | 程序+渲染、scene graph、SVG、带 provenance 的 token |
| **Internal imagery** | 模型内部生成图像或 latent visual token | LVR, Mirage, Latent Sketchpad |

本综述**核心纳入** reasoning with images 及 visual code；将 seeing 和普通 VQA 仅作背景；将 visual tool 纳入但区分「调用」与「读取证据」。

### 1.2 三个可证伪问题

1. **视觉状态提供了什么新增信息？**（相对 caption、等语义 text serialization）
2. **后续模型是否真实读取并使用了该视觉状态？**（wrong/blank render 干预）
3. **预算匹配后，这种读取是否产生净收益？**（accuracy–tokens–latency Pareto）

### 1.3 与 Su et al. (2025) 综述的关系

[Su et al., 2025](https://arxiv.org/abs/2506.23918) 提出三阶段框架：Tool-Driven Exploration → Programmatic Manipulation → Intrinsic Imagination。该框架有价值，但不宜解读为单向「智能等级」：

- 外部工具往往更精确、可验证；
- Latent/原生生成可能更昂贵、更不可靠；
- 许多最强证据来自 **混合闭环**（code → render → readback），横跨多个阶段。

本综述以 **表示空间 × 因果证据 × 抽象层级** 三维组织，而非时间演进线。

---

## 2. 谨慎基线：视觉并不自动提升智能

在讨论「如何用视觉思考」之前，必须厘清三类不同干预：

| 干预类型 | 含义 | 代表证据 |
|----------|------|----------|
| **视觉训练** | 预训练中加入视觉信号 | Seeing to Generalize：视觉训练改变归纳偏置 |
| **视觉输入** | 推理时提供图像 | IsoBench/SEAM：同构问题换图像形式性能下降 |
| **视觉中间态** | 推理中生成/使用视觉状态 | See2Think：wrong render 降低性能 |

### 2.1 支持「视觉输入未必有用」的证据

- **Caption This, Reason That** [weng2025caption]：Qwen2.5-VL-7B 用自生成 caption 替代图像后，位置类任务平均提升 18.31 个百分点；图像+caption 反而弱于纯 caption。
- **MMStar** [yue2024mmstar]：no-image 测试显示部分「多模态」题可依赖语言先验。
- **BLINK** [fu2024blink]：最佳模型 51.32% vs 人类 95.70%，瓶颈在基础感知。
- **Visual Cognition** [schulze2025cognition]：VLM 在直觉物理等任务远低于人类。

### 2.2 支持「视觉训练/中间态有条件有用」的证据

- **Seeing to Generalize** [zhang2025zhangseeing]：受控合成实验中，视觉训练迫使模型从位置捷径转向内容绑定。
- **Visualizing Thought** [borazjanizadeh2025visthought]：Blocksworld 从 35.5% → 90.2%；仅给 Matplotlib 代码不渲染则降至 24%。
- **ReFocus** [fu2025refocus]：不增加外部信息，仅遮罩/高亮/画框，表格任务平均 +11.0%。

### 2.3 主要混淆因素

1. **额外计算**：多轮调用、搜索、验证、更长上下文
2. **工具注入信息**：检测器、OCR、oracle crop
3. **Renderer 代算**：代码解释器直接完成几何运算
4. **训练不匹配**：视觉方法有专门 SFT/RL，文本基线仅 prompting
5. **基准偏向**：ASCII、网格世界天然适合 2D 表示
6. **只测最终答案**：未检验中间图是否被使用
7. **Latent 命名问题**：重建损失监督的 hidden state 未必执行视觉推导

**写作原则**：将 accuracy gain 与机制证据分开陈述；没有 no-render/wrong-render 干预时，不声称中间视觉状态被因果使用。

---

## 3. 方法谱系

### 3.1 外部探索与主动感知

模型将视觉环境视为可反复查询的对象，而非一次编码的输入。

| 工作 | 机制 | 视觉角色 |
|------|------|----------|
| Socratic Models [zeng2023socratic] | 语言编排冻结模块 | 外部工具 |
| V* [sun2024vstar] | 搜索-定位-放大循环 | 主动感知 |
| DeepEyes [zheng2026deepeyes] | RL 学习何时裁剪放大 | 学习的工具策略 |
| OpenThinkIMG [su2025openthinkimg] | 标准化工具接口 + V-ToolRL | 工具 RL 框架 |

**局限**：证明「会调用工具」≠「因视觉内容而正确」。[The Illusion of Visual Tool-Use](wang2026illusion) 发现总体收益集中于少量校准轨迹，大量高成本调用与 Visual Evidence Gain 解耦。

### 3.2 视觉工作区（Visual Workspace）

提供可读写的外部「白板」，典型流程：`plan → draw/edit → render → readback → revise`。

| 工作 | 表示 | 关键结果 |
|------|------|----------|
| Whiteboard-of-Thought [menon2024whiteboard] | Matplotlib/Turtle 代码→图 | 部分任务 0%→92% |
| Visual Sketchpad [hu2024sketchpad] | 线/框/mask 草图 | 数学 +12.7%，视觉 +8.6% |
| VoT/MVoT [wu2024vot; li2025mvot] | ASCII/grid 或生成图像状态 | 空间任务稳定提升 |
| ReFocus [fu2025refocus] | 遮罩/高亮/画框 | 表格 +11.0% |
| Visualizing Thought [borazjanizadeh2025visthought] | 概念 diagram + GoT 搜索 | Blocksworld 35.5%→90.2% |

**强因果证据**来自 **code-only vs render-visible** 消融 [jenkins2026thinkingpictures]：空间变换上 code-only 50.3%，看到渲染 76.8%，仅恢复约 36% 视觉 CoT 增益——说明 **渲染载体本身** 有独立贡献，但不排除代码/渲染接口难度差异。

### 3.3 图文交错推理（Interleaved MCoT）

端到端或训练后模型生成交错的文本与视觉轨迹 [cheng2025visualthoughts]。

| 工作 | 特点 |
|------|------|
| Interleaved-Modal CoT [gao2025icot] | 注意图选择原图区域与文字配对 |
| GRIT [fan2025grit] | 交错 bbox + RL，20 样本即可 |
| ThinkMorph [gu2026thinkmorph] | 24K 互补轨迹学习模态切换 |
| Visual Planning [xu2026visualplanning] | 纯图像状态序列规划 |

[Visual Thoughts](cheng2025visualthoughts) 的核心发现：**收益更依赖视觉信息表达的清晰、简洁程度**，而非输出是否为像素图。这支持将「视觉思维」理解为 **任务相关的视觉信息缓存**，而非字面意义的「用图片思考」。

### 3.4 程序化视觉（Visual Programming）

LLM/VLM 生成程序，编排视觉 API 或像素操作。

| 工作 | 贡献 |
|------|------|
| VisProg [gupta2023visprog] | 零样本组合视觉模块，CVPR Best Paper |
| ViperGPT [suris2023vipergpt] | Python 执行视觉 API |
| CodeVision [guo2026codevision] | 代码作为统一视觉工具接口 |
| CodeDance [song2026codedance] | 动态工具编排 + 渲染读回 |
| Thyme [zhang2026thyme] | 裁剪/旋转/增强/数学计算代码 |
| CodeV [hou2026codev] | Tool-aware reward，揭露不忠实调用 |

CodeV 尤其重要：它证明 **最终答案正确率会掩盖不忠实的工具调用**——模型可能发出工具调用却从未读取返回证据。

### 3.5 原生图像与 Latent 推理

模型在内部生成图像或连续/离散 visual token 作为推理状态。

| 工作 | 表示 | 开放问题 |
|------|------|----------|
| MVoT [li2025mvot] | 生成图像状态 + token-discrepancy loss | Maze 上文本 CoT 仍略优 |
| LVR [li2026lvr] | 隐藏状态重建视觉 token | latent 内容是否被利用 |
| Mirage [yang2026mirage] | 蒸馏的 latent visual tokens | 弱形式 latent code |
| Latent Sketchpad [zhang2025latentsketchpad] | sketch decoder | 预印本，待因果验证 |
| SVoT [lei2026svot] | 状态感知 VoT + RL 验证 | 弥补「生成但未验证」 |

**批判性结论**：连续 latent span 对随机/常量替换可能不敏感（content–utility gap），不能因命名「mental imagery」就推断人类式视觉想象 [yan2026see2think]。

---

## 4. Visual Code：表示空间与权衡

### 4.1 定义

> **Visual code** = visual tokens + 组合语法 + 可执行算子 + 感知落地 + 校验器

满足：
- **视觉 denotation**：可对应空间/对象/关系
- **稳定单元与语法**：可解析、可编辑
- **可操作**：inspect / edit / execute / simulate 至少一种
- **闭环可用**：后续步骤因果依赖该状态

### 4.2 九类表示及其 Pareto 前沿

```
操作能力:    program > SVG/scene graph > object/bbox > raster > latent
可解释性:    program/SVG/graph > bbox/table > discrete token > latent
可学习性:    latent/raster 易端到端; 结构化 code 需更多监督但组合性强
计算成本:    bbox/latent 低; 高分辨率重编码/多轮工具 高
Grounding:   原图 crop+provenance 最强; 无源生成图最弱
```

| 类型 | 代表 | 优势 | 劣势 |
|------|------|------|------|
| **Raster scratchpad** | Sketchpad, ReFocus | 原图 grounding、纹理 | 编辑语义隐式、成本高 |
| **ASCII / diagram** | VoT, Visualizing Thought | 轻量、确定性 | 表达能力有限 |
| **Bbox / coord** | GRIT, Kosmos-2, DeepEyes | 低成本、可追踪 | 不规则区域弱 |
| **Table** | DePlot | 图表任务充分符号化 | 信息损失 |
| **Scene graph** | CCoT, SaGe | 关系/query 明确 | parser 错误传播 |
| **SVG / vector** | LLM4SVG, SGP-Bench | 精确几何、可执行 | 长序列成本高 |
| **Program / DSL** | VisProg, CodeDance | 操作最丰富 | 沙箱、延迟、reward hacking |
| **Discrete token** | SEED, Perception Tokens | 兼容自回归 LM | codebook ≠ 对象/算子 |
| **Continuous latent** | LVR, Mirage | 紧凑可微 | 不可解释、因果难证 |
| **Hybrid code→render→readback** | Whiteboard, Sketchpad, CodeDance | 最完整闭环 | 系统复杂 |

**目前最有希望的不是单一格式，而是混合闭环**：符号层负责精确操作，raster 层调用视觉模型已有能力。

### 4.3 与邻近概念的边界

- **纯文本代码做整数运算** → 非 visual code
- **Python 构造/查询/变换空间状态且结果被读回** → visual code
- **Latent CoT（一般 hidden recurrence）** → 非 visual code，除非有视觉 denotation 且可干预
- **普通视觉 patch/VQ token 输入** → 仅当推理中生成/编辑/读回且干预改变答案时才算
- **Caption / 文本 rationale** → 可携带视觉信息，但不保留几何结构
- **工具调用日志** → 必须证明返回证据被读到并影响答案（CodeV 反例）

---

## 5. Conceptualization 与 Abstraction

### 5.1 可操作定义

**Conceptualization（概念形成）**需满足：
- 跨实例/跨视角稳定性
- 跨模态可达性（图↔名）
- 实体绑定（概念落在哪里）
- 少样本外推与可干预性

**Abstraction（抽象）**需保留任务相关的类别/关系/变换结构，对表面属性不变。指标包括：组合 OOD 泛化、类比迁移、反事实状态预测、规则执行正确率。

### 5.2 架构机制

| 机制 | 代表 | 与 visual code 的连接 |
|------|------|----------------------|
| **Object-centric slots** | Slot Attention, DINOSAUR, OCRA | 个体化 → 可寻址实体 |
| **Relational bottleneck** | Abstractor, OCRA, SaGe | 只传递关系 → 规则迁移 |
| **Concept bottleneck** | CBM, VLG-CBM | 概念槽可干预，但可能信息泄漏 |
| **Neuro-symbolic grounding** | NS-VQA, COSMOS, LEFT | 感知→符号→程序→执行 |
| **Diagrammatic structure** | VISER, Larkin-Simon | 视觉形式改变可执行算子 |
| **Compositionality pressure** | CREPE, IL-CLIP, KiVA | 暴露组合/类比缺陷 |

### 5.3 关键实验证据

**正向**：
- OCRA / Slot Abstractor：关系瓶颈显著改善 OOD 规则迁移 [webb2023ocra; mondal2024slotabs]
- VISER：仅加视觉扫描结构，计数 +26.8%；**纯文本 CoT 无效或有害** [izadi2025viser]——强证据表明「视觉形式本身改变计算」
- Perception Tokens：离散深度 token 的内容替换敏感度可检验 [bigverdi2025perception]

**负向/限制**：
- CREPE：新组合使 R@1 降 9%，高复杂度接近随机 [ma2023crepe]
- KiVA：模型落后于 3–5 岁儿童在视觉类比量化迁移 [yiu2025kiva]
- Bongard in Wonderland：VLM 对基础概念仍不稳定 [wust2025bongard]
- VisuLogic：多数模型 <30%（随机 25%，人类 51.4%）[xu2026visulogic]

### 5.4 核心命题

> 图像的优势来自与**任务算子匹配的计算效率**，而非信息量更大。  
> 对象化是抽象的**接口**但不是充分条件；还需要角色绑定和关系瓶颈。  
> 有效抽象源于**有目的的信息丢弃**，而非保留更丰富细节。

Visual code 的关键指标是 **可绑定、可组合、可操作、可验证**，不只是重建质量。

---

## 6. 证据综合与评测

### 6.1 因果诊断框架

建议最小干预组（同一 backbone、匹配预算）：

1. Direct / Text-CoT
2. ToolCall 无返回
3. 等长 TextCall
4. Blank / random pixels
5. WrongRender（视觉合理但语义错误）
6. Correct self-render
7. Oracle render
8. 等语义 code / scene graph / text serialization

**Estimands**：
- 系统总效应 = Full − Direct
- 文本脚手架效应 = TextCall − Direct
- 视觉内容效用 = Correct render − Blank/TextCall
- 内容依赖度 = Correct − WrongRender

### 6.2 关键 benchmark

| Benchmark | 规模 | 测什么 |
|-----------|------|--------|
| See2ThinkBench [yan2026see2think] | 1,200 题 / 12 类 | wrong-render 因果干预 |
| VISCOT-DIAG [jenkins2026thinkingpictures] | 1,200 题 / 5 类 | code-only vs render |
| MIRA [zhou2026mira] | 546 题 | oracle 中间视觉化上界 |
| Visual CoT [shao2024visualcot] | 438K 框 + 98K 链 | 区域聚焦数据 |
| BLINK [fu2024blink] | 感知诊断 | 推理前瓶颈 |
| VisuLogic [xu2026visulogic] | 逻辑视觉推理 | 排除语言捷径 |
| SGP-Bench [qiu2025sgpbench] | SVG/CAD 程序 | 等变性/组合性 |
| AVIC/AVIC-R [yu2026whenimagine] | 想象选择性 | 有益/无用/有害三区 |

### 6.3 证据强度总结

| 主张 | 证据强度 | 说明 |
|------|----------|------|
| 中间视觉步骤有工程价值 | **强** | 多任务一致增益 |
| 信息匹配时视觉表征有独特因果价值 | **中-强** | 空间/跟踪/diagram planning |
| 视觉提升一般智能或人类式思维 | **弱** | 无充分证据 |
| Latent visual token 承载有效推理内容 | **弱-中** | 内容-效用差距存在 |
| 外部工具 = 内部视觉思维 | **不成立** | 工具与介质非互斥 |

---

## 7. Taxonomy 总览

### 7.1 三维编码

**维度 1 — 视觉角色**：input_evidence · active_perception · external_memory · deterministic_compute · simulation · internal_bottleneck

**维度 2 — 表示类型**：raster_sketch · ascii_diagram · bbox_coord · table · scene_graph · svg_vector · program_dsl · discrete_token · continuous_latent · hybrid_code_render

**维度 3 — 反馈拓扑**：none · single_readback · multi_round · tree_search · verified_loop

### 7.2 方法地图（简化）

```
                    ┌─ Tool-driven (VisProg, ViperGPT, DeepEyes)
                    │
Input image ────────┼─ Workspace (Whiteboard, Sketchpad, ReFocus)
                    │
                    ├─ Interleaved (ICoT, MVoT, GRIT, ThinkMorph)
                    │
                    ├─ Visual code (CCoT, SaGe, CodeDance, LLM4SVG)
                    │
                    └─ Latent/Native (LVR, Mirage, Visual Planning)
```

### 7.3 Visual code 成熟度光谱

1. **弱**：离散 codec token（SEED, TokenFlow）— 可序列化 ≠ 可推理
2. **中**：bbox/scene graph/table — 有结构但操作有限
3. **强**：program + render + readback + verify — 当前最完整形态
4. **待证**：continuous latent — 需 TRT/替换敏感度证明

---

## 8. 开放问题与研究议程

### 8.1 八个可检验假设

**H1 — 任务条件模态路由**  
空间旋转/路径追踪 → 视觉状态；计数/逻辑/精确算术 → 表格或程序。

**H2 — 双重 denotation 优势**  
`code → render → readback` 应优于只看 code 或只看 render（三臂消融，匹配预算）。

**H3 — 任务充分瓶颈**  
最优 visual code 是保留任务不变量的**最小状态**，而非高保真重建。

**H4 — Provenance grounding**  
每个 symbol 保存到原图区域的反向指针，显著降低视觉幻觉。

**H5 — 结构表示的组合 OOD 优势**  
object/scene graph/SVG 在组合深度变化上优于 raster CoT。

**H6 — 等变 visual code**  
正确表示应对 SE(2) 变换和变量重命名表现出可预测等变性（SGP-Bench 范式）。

**H7 — 过程监督优于结果奖励**  
奖励证据覆盖/执行成功/必要性 > 仅奖励最终答案（CodeV/TAPO 方向）。

**H8 — 选择性想象**  
想象是按问题难度的 test-time resource，非 always-on 模块 [yu2026whenimagine]。

### 8.2 建议的 VisualCodeBench 设计

- 每样本保存 canonical scene、标准渲染、对象图、SVG/DSL、答案、最小充分证据
- 九种等预算条件：text / raster / latent / discrete / slots / graph / SVG / program / hybrid
- 四类因果干预：替换中间图、打乱代码、无关 crop、语义 counterfactual edit
- 指标：accuracy · execution success · evidence IoU · counterfactual sensitivity · trace faithfulness · SE(2) OOD · cost Pareto

### 8.3 未来方向优先级

1. **因果评测标准化**：wrong-render、TextCall、TRT 成为投稿标配
2. **层级 typed visual tokens**：对象—关系—操作三层，带 provenance
3. **联合学习概念+算子+落地**：而非预设概念槽或纯像素重建
4. **faithfulness 与 utility 解耦评测**：See2Think 式三步诊断（action relevance → render faithfulness → feedback uptake）
5. **从被动预训练到主动感知课程**：结合 V*、DeepEyes 与 abstraction 架构

---

## 9. 结论

Thinking with images 已从零样本 prompting 的零散尝试，发展为涵盖工具 RL、视觉工作区、图文交错训练、程序化视觉和 latent 推理的活跃研究方向。但社区叙事需要从「视觉升级智能」转向更精确的 **任务—表示—证据** 三角：

- **Visual tool** 与 **visual reasoning medium** 不互斥；许多最强系统是二者混合。
- **Visual code** 是比「生成一张图」更严格、更有研究价值的概念；其核心是闭环中的可操作策略状态。
- **Conceptualization 与 abstraction** 提供了超越像素保真的改进路径：对象化、关系瓶颈、任务充分符号化和 diagrammatic structure 均有独立因果证据。
- 当前最大缺口不是更多 benchmark 上的 SOTA，而是 **机制分离实验** 与 **预算匹配** 的规范化。

我们建议后续工作优先回答：在你的任务上，最小充分的 visual code 是什么？模型是否真的在读它？读完之后是否值得？

---

## 参考文献

完整 BibTeX 见 [`references.bib`](references.bib)。核心条目包括：

- 认知基础：larkin1987diagram, harnad1990grounding, barsalou1999perceptual
- 工具与程序：gupta2023visprog, suris2023vipergpt, hou2026codev
- 视觉工作区：menon2024whiteboard, hu2024sketchpad, fu2025refocus
- 交错与 latent：cheng2025visualthoughts, li2025mvot, li2026lvr
- 抽象与概念：webb2023ocra, izadi2025viser, mondal2024slotabs
- 因果诊断：yan2026see2think, jenkins2026thinkingpictures, wang2026illusion
- 入口综述：su2025survey

---

## 附录 A：深度核查论文清单（30 篇）

以下论文经原文实验与消融交叉核查，作为 matrix 中 `evidence_grade` A/B 且 `causal_grade` A/B 的子集：

1. menon2024whiteboard — code vs render 接口
2. hu2024sketchpad — 草图工作区增益
3. fu2025refocus — 无新信息编辑的因果贡献
4. borazjanizadeh2025visthought — diagram vs code-only
5. jenkins2026thinkingpictures — VISCOT-DIAG 五类诊断
6. yan2026see2think — WrongRender 干预
7. weng2025caption — self-caption 优于视觉
8. izadi2025viser — 视觉结构 vs 文本 CoT
9. bigverdi2025perception — token 替换敏感度
10. hou2026codev — tool-aware faithfulness
11. wang2026illusion — VEG 因果审计
12. cheng2025visualthoughts — visual thoughts taxonomy
13. webb2023ocra — 关系瓶颈 OOD
14. zhou2026mira — oracle 中间视觉上界
15. gupta2023visprog — 零样本视觉编程基线
16. li2025mvot — 任务依赖的视觉状态增益
17. schulze2025cognition — 人类式认知差距
18. ma2023crepe — 组合性缺陷
19. fu2024blink — 感知瓶颈
20. li2026lvr — latent 推理与局限
21. gao2025icot — 交错模态 CoT
22. zheng2026deepeyes — RL 工具策略
23. guo2026codevision — 编程视觉统一视角
24. song2026codedance — 可执行视觉推理闭环
25. yang2026sage — scene graph thinking
26. qiu2025sgpbench — SVG 程序理解
27. yu2026whenimagine — 选择性想象
28. zhang2025zhangseeing — 视觉训练改变偏置
29. chen2025isobench — 跨模态接口差距
30. su2025survey — 领域地图（差异化对标）

---

*本文件为研究底稿 v0.1，欢迎通过 PR 补充文献与修正元数据。*
