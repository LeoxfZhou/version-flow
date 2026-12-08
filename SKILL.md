---
name: version-flow
description: "新项目、新模块、大功能、重大改版的版本化规划与文档门禁：需求澄清、轮子选型、Demo 冻结和基线回写。支持“走版本流”完整流程与“补基线”逆向建档；小文案、纯样式微调和普通单点 Bug 沿用常规轻量流程。"
---

# 版本规划与门禁

只负责需求澄清、版本文档资产、轮子选型、Demo 冻结、门禁校验与基线回写。具体编码、测试与代码审查沿用项目或客户端既有工程流程。本流程不绑定特定模型、工具链或多 Agent 分工。

## 入口与模式

- 新项目、新模块、大功能、重大改版默认启用；小文案、纯样式微调、普通单点 Bug 不触发。
- **“走版本流”**强制进入完整流程，先分轮聊透需求，再落盘规格。
- **“补基线”**仅只读扫描现有代码，生成/更新精简的 `docs/CURRENT.md`（含 Mermaid 模块与数据流架构图）；不改业务代码、不启动新功能。这里“只读”限定代码调查，用户已授权基线文档写入；若明确禁止任何写入，仅在聊天交付草稿。
- `standard`：涉及页面与交互的版本；新页面/明显交互改版默认静态 Demo。此模式的 plan 门禁要求 Demo 和 UI 冻结文件；其他界面迭代如需省略，也须用户明确跳过。
- `backend`：纯后端或无界面改动，天然免 Demo 与 `02-ui.md`，仍做规格、轮子调研与架构图。
- `bugfix`：集中修 Bug，使用 `01-issues.md` + `03-plan.md`，跳过 Demo、`02-ui.md` 与轮子对比；普通单点 Bug 不因此升级为版本流。

## 分轮理清需求

先结合用户上下文、已有代码和基线自行判断七维：**目标与非目标、角色与权限、数据与持久化、异常与边界态、外部依赖与成本、老数据兼容/迁移、验收场景**。明显不涉及的维度直接标“不适用”并简述依据，不查户口式逐项盘问。只挑真正有风险或歧义的项分轮追问，每题附推荐选项及影响；上一轮回答用于收敛下一轮问题。

不要求用户先调用额外的独立访谈流程；问答结束后**禁止直接动手**（不直接落盘 PRD、不做 Demo、不写代码），必须先给出白话功能方案草案，经用户确认后再进入下一阶段。未决事项标明，不伪装成已确认。

## 文档资产

全部纳入项目 Git 管理，但不因此自动执行 commit、push 或创建 PR：

```text
docs/
├── CURRENT.md
└── versions/v<N>-<slug>/
    ├── 01-prd.md      # bugfix 改用 01-issues.md
    ├── 02-ui.md       # backend/bugfix 或用户明确跳过时可省
    ├── demo/          # 同上；纯静态 HTML，无构建依赖、无 node_modules
    └── 03-plan.md
```

按需使用 [CURRENT](templates/CURRENT.md)、[PRD](templates/01-prd.md)、[问题清单](templates/01-issues.md)、[UI 冻结](templates/02-ui.md)、[开发计划](templates/03-plan.md) 模板，用真实内容替换占位。

融合 OpenSpec 的结构化规格表达，不依赖其 CLI：PRD 对照 CURRENT 列出 **ADDED / MODIFIED / REMOVED** 增量清单，新项目或不适用项填“无”；包含至少一张 Mermaid 业务/状态流程图和 Given / When / Then 可测验收场景，至少一条异常/失败场景。`03-plan.md` 与 CURRENT 默认各配一张轻量 Mermaid 模块与数据流架构图；仅超大或极陌生复杂系统按需补充交互式架构图。bugfix 的图按需，脚本不强制。

## 分阶段拍板与实施

凡进入版本流的任务均属中大型改动，**严格按以下 4 阶段执行，禁止跳过停顿点直接行动**：

1. **阶段 1｜需求澄清 + 功能方案确认（停顿点 1）**：分轮聊清需求后，用白话给出功能方案草案（每个模块/步骤做什么、输入输出、目录放法、不做什么），**暂停等用户确认功能范围**；未确认前不落盘 PRD、不做 Demo、不写代码。
2. **阶段 2｜只读技术调研 + 细节选型方案（停顿点 2）**：对照真实代码和 `CURRENT.md` 做**纯只读**调研（不写 PRD、不做 Demo、不动业务代码），把重大改动的关键细节摊开，**列出备选方案的 Pros & Cons 与推荐项**，交用户逐项拍板：
   - **Spec 挑刺与风险**：与现有代码的冲突、遗漏的边界态、安全/成本约束；无问题也说明核对范围。
   - **技术栈与架构选型**：备选方案、各自 Pros & Cons 与推荐项。
   - **开源轮子选型**：复用/二开 vs 自研，含许可证兼容性、最近维护活跃度、与现有技术栈/体量契合度及 **Pros & Cons**，记录来源与核对日期。仅调研代码库与开源项目，不混入无关工具检索；`bugfix` 免此项。
   - **目录结构与模块边界**：新模块落位与共享契约/配置边界。
   - **UI 风格与页面布局选项**：`standard` 模式必问（视觉风格、核心布局与页面步骤方向，或确认是否跳过 Demo）；`backend`/`bugfix` 免此项。
   回报后**暂停等用户拍板完整方案**，严禁提前制作 Demo 或编码。`bugfix` 此阶段汇报问题核对、根因方向与修复方案并暂停确认。
3. **阶段 3｜落盘 PRD + 制作静态 Demo（停顿点 3）**：按用户已拍板的完整方案落盘 `01-prd.md`（`bugfix` 为 `01-issues.md`），执行 `prd` 门禁。`standard` 涉及新页面/明显交互改版时，按已确认的功能与 UI 风格在 `demo/` 制作纯静态、无构建依赖的 HTML（不放 `node_modules`），**暂停等用户预览确认，确认后冻结 `02-ui.md`**；用户明确跳过则记录授权。`backend`/`bugfix`（或已授权跳过 Demo）免 Demo 与 `02-ui.md`，过 `prd` 门禁后直接进入阶段 4。
4. **阶段 4｜开发计划 + 正式实施与验收**：生成 `03-plan.md` → 执行 `plan` 门禁 → 按项目既有工程规范实现、审查和真实验收 → 回写 `docs/CURRENT.md` → 执行 `closeout` 门禁。静态 Demo 不替代正式功能验证。

老项目缺 CURRENT：方向明确时在阶段 2 只读调研顺手扫描代码梳理基线，随阶段 2 方案一并回报并在阶段 3 补齐文档；过于陌生聊不清需求时先单独“补基线”。回写只记录已落地能力、约束、运行验证方式与版本演进，不把计划当事实。

看 Demo 或编码中途需求变化，先轻量更新当前版本对应 PRD / UI / plan（bugfix 更新 issues），再改代码；小调整不重走整套访谈与拍板，但受影响门禁须重跑。

## 硬门禁与授权例外

使用本 Skill 目录下的 [scripts/validate_version.py](scripts/validate_version.py)，Python 3 标准库即可：

```bash
python3 <skill目录>/scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage prd
python3 <skill目录>/scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage plan
python3 <skill目录>/scripts/validate_version.py --version-dir docs/versions/v1-init --mode standard --stage closeout
```

`--docs-root` 可显式指定基线目录，默认从版本目录向上定位 docs。各模式每个门禁（prd、plan、closeout）都必须执行并记录退出码与缺项；不通过则阻断后续阶段，prd/plan 不通过不得进入正式编码，closeout 不通过不得宣称完成。脚本只检核心结构，不证明语义正确、用户授权或真实验收通过。

只有用户本人明确授权跳过 Demo，才在 **standard + plan** 使用 `--skip-demo`，报告会打印“已按用户授权跳过 Demo 与 02-ui.md 校验”。其他模式/阶段该参数无放行效力。其他跳过仅在用户本人明确指定“跳过某项放行”时生效：仍运行脚本，保留真实失败结果，在当前版本计划和汇报记录授权原话、跳过项及影响，不伪造脚本通过、不擅改门禁。非豁免缺项仍阻断。
