<p align="center">
  <img src="assets/hero.svg" alt="Learner-First Paper Reading — AI 搭脚手架，你读原文，证据决定结论" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> ·
  <a href="#一句话开始">一句话开始</a> ·
  <a href="tests/evaluation-results.md">评估记录</a> ·
  <a href="ACKNOWLEDGMENTS.md">致谢</a>
</p>

<p align="center">
  <a href="https://github.com/HPPPK/learner-first-paper-reading/actions/workflows/validate.yml"><img alt="Validation" src="https://github.com/HPPPK/learner-first-paper-reading/actions/workflows/validate.yml/badge.svg"></a>
  <a href="https://github.com/HPPPK/learner-first-paper-reading/releases"><img alt="Release" src="https://img.shields.io/github/v/release/HPPPK/learner-first-paper-reading"></a>
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/github/license/HPPPK/learner-first-paper-reading"></a>
  <a href="SKILL.md"><img alt="Agent Skill" src="https://img.shields.io/badge/Agent%20Skill-learner--first-42D3C5"></a>
</p>

# Learner-First Paper Reading

**AI scaffolds. You read. Evidence decides.**

这是一个帮你读懂科研论文的 Agent Skill。只需说“帮我读这篇论文”，AI 就会在
首次回复时创建并保存一份阅读工作簿，里面有先修知识讲解和原文阅读任务。
之后可以回到同一份工作簿继续读，最终用自己的话讲清论文的问题、方法、证据
和适用范围。

## 为什么强调 learner-first？

一份流畅的 AI 总结很容易制造“我好像懂了”的感觉，但读者可能仍然无法复述
方法或判断证据。这个工作流重新分配了任务：AI 提供脚手架，关键理解由学习者
完成。

| 摘要优先 | 学习者优先 |
| --- | --- |
| AI 直接给出完整解释 | AI 把路线写入工作簿，讲清第一项阅读任务所需的背景 |
| 原论文变成可选材料 | 学习者必须阅读一段可定位的原文或图表 |
| 语气自信代替证据 | **Paper、Background、Analyst、Unknown** 明确分开 |
| 还没看懂就开始挑缺点 | 通过理解门槛后再进入审稿式批评 |
| “代码跑通”等于“复现成功” | 用六种证据状态记录复现进度 |

## 一句话开始

你不需要记住模式名称，只要说清楚你希望怎么读。

### 用工作簿读论文

> 用 $learner-first-paper-reading 帮我读这篇论文。

附上论文或链接。这一句就会触发默认流程，首次回复时保存第一阶段的先修讲解和
第二阶段的原文阅读任务，并标出从哪里开始。第三阶段先留一个待填写的位置。

### 在聊天里一步步读

> 用 $learner-first-paper-reading 在聊天里一步步带我读这篇论文，不用建工作簿。先说阅读路线，等我确认再开始。

### 让 AI 先完整精读

> 用 $learner-first-paper-reading 现在就完整检查这篇论文的研究问题、方法、关键实验和证据局限，请省略研究计划。

### 只解释一个地方

> 用 $learner-first-paper-reading 直接解释这个公式、段落或图，假设我没学过相关概念。

### 检查论文复现

> 用 $learner-first-paper-reading 对照论文和代码，告诉我目前的证据支持哪一级复现，还缺什么。

## 工作流程

<p align="center">
  <img src="assets/workflow.svg" alt="核对来源后，先在工作簿中讲解先修知识并安排原文阅读。你明确说读完论文或要求完整审查后，再在同一份工作簿中补上证据审查。" width="100%">
</p>

1. **第一阶段：补先修知识。** 先核对来源，记录实际读过的部分。讲清第一项
   阅读任务所需的概念，用小例子逐步算出结果，再说明它在论文中的作用并附一道自检题。
2. **第二阶段：读原文。** 每项任务都给出准确位置、读什么、为什么现在读，
   并留下一个仅凭所分配材料就能回答的问题和记笔记的空间。中途提问后回到
   原来的阅读位置。
3. **第三阶段：审查证据。** 当你明确说“我读完这篇论文了”或“把完整证据
   审查加到工作簿里”，AI 才会填上这一节。审查会把主张对应到原始证据及其
   边界，并保留你的笔记。

聊天用来提问和发出指令。已保存的工作簿是笔记和进度的正式记录。再次打开时，
AI 会先读取工作簿，再从当前阅读任务接着往下读。

如果已安装且可用，优先用 Notemaker 生成可编辑的 HTML 工作簿，并通过配套
启动器把修改保存回同一个文件。渲染工具不可用或生成失败时，改为保存字段相同
的 Markdown 工作簿。宿主无法写文件时，会在聊天里给出完整内容并说明未保存。
保留最新副本即可接续。第三阶段结束后可以导出 PDF 归档。如需 DOCX，请明确提出。

### 四种声音

| 标签 | 含义 |
| --- | --- |
| **Paper** | 已检查的目标论文明确说了什么、展示了什么，并给出位置。 |
| **Background** | 用来教学的外部知识，必要时附权威链接。 |
| **Analyst** | AI 的解释、综合判断或下一步建议。 |
| **Unknown** | 尚未获得、无法访问或还没有检查的证据。 |

## 使用模式

- **工作簿引导**：想读懂一篇论文时的默认方式。
- **聊天引导**：明确选择逐轮互动后，先确认路线，再继续阅读。
- **快速导读**：核对来源、列出最小背景地图、安排第一段阅读。
- **聚焦解释**：现在就解释一个概念、段落、公式或图，不强迫用户进入问答流程。
- **深度证据审查**：可以进入第三阶段后生成，也可以直接请求完整审查报告。
- **实现与复现**：从 paper-to-code 对照到完整结果覆盖，分别记录六种证据状态。

## 快速开始

本仓库根目录就是完整 Skill。请保留 `SKILL.md`、`references/`、`assets/`
和 `agents/`，不要只复制一个入口文件。

### 在 Codex 中安装

可以直接让 Skill Installer 安装：

```text
请安装这个仓库中的 Agent Skill：
https://github.com/HPPPK/learner-first-paper-reading
```

也可以克隆到 Codex 客户端文档指定的个人 Skill 目录：

```bash
git clone https://github.com/HPPPK/learner-first-paper-reading.git \
  ~/.agents/skills/learner-first-paper-reading
```

部分 Codex 安装使用 `~/.codex/skills/`。请以当前客户端文档为准，并且只安装
一次，避免出现同名 Skill。

### 在 Claude Code 中安装

```bash
git clone https://github.com/HPPPK/learner-first-paper-reading.git \
  ~/.claude/skills/learner-first-paper-reading
```

其他 Agent Skills 宿主可能使用不同目录和调用方式；这里不声称所有客户端都已
完成兼容性测试。

### 开始读论文

```text
用 $learner-first-paper-reading 帮我读附件里的论文。
```

在 Claude Code 中可以用 `/learner-first-paper-reading`。如果只想立即解释一个
公式或段落，请明确说“直接解释”，不需要进入多轮引导流程。

## 查看实际示例

[四个示例](examples/README.md)分别展示：

- FreTS 工作簿中的 MLP 手算讲解、原文阅读任务和待填写的审查部分。
- DLinear 的聊天引导开场，先确认路线，再安排原文阅读。
- `y = Wx + b` 的直接机制讲解和手算例子。
- 如何把一次用户报告的 forward pass 记录为第 3 级复现证据。

每个示例都给出一次具体请求的处理方式和相应的证据边界。

## 测试与证据

- **40 项核心 deterministic contract tests** 检查模式路由、解释层次、来源
  边界、四种声音、图表、公式、复现状态、致谢和 Skill 打包结构。
- **15 项 standalone project checks** 检查中英文一致性、公开链接、示例、治理
  文件、SVG 可访问性、CI 和 badges。
- **15 个行为场景**定义了工作簿、聊天引导、单点解释、证据审查和复现的
  预期。旧版指令下有八个场景（1–7 和 11）的新上下文抽样记录。
  一次 [FreTS 工作簿评估](tests/evaluation-results.md#2026-12-03-frets-workbook-evaluation)
  记录了新上下文首次建簿、保存笔记、最终审查和 Markdown 回退。

这些检查不能证明模型在所有情况下都会遵守流程，也没有建立跨客户端的
**automatic discovery**，更没有证明真实的 **learning outcomes**。项目不声称
已经完成受控学习实验。详情见[场景标准](tests/scenarios.md)、
[无 Skill 基线](tests/baseline-observations.md)和
[使用 Skill 的评估](tests/evaluation-results.md)。

在仓库根目录运行：

```bash
python3 tests/validate_contract.py
python3 tests/validate_standalone.py
```

## 可选 Norman 集成

[Norman Paper Reading](https://github.com/N-tongxue/norman-skill/tree/main/norman-paper-reading)
可以作为可选的 PDF 提取、论文原图渲染和来源定位工具。本 Skill 不依赖 Norman，
也没有打包它的指令、工具、二进制文件、品牌或模板。来源和权利边界见
[ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md)。

## 边界

这个仓库提供的是指令工作流，不是模型或强制执行器。来源访问、图像检查、引用
和代码运行取决于宿主及其权限。只有摘要时，只能给出摘要范围内的学习计划。
一次 forward pass 或一个匹配指标都不能证明完整复现。

## 许可证

本独立仓库中的原创文件采用 [MIT License](LICENSE)。致谢中的上游项目继续保留
各自的权利；本仓库不会替它们重新授权，也不代表获得上游作者背书。
