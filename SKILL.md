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

先结合用户上下文、已有代码和基线自行判断七维：**目标与非目标、角色与权限、数据与持久化、异常与边界态、外部依赖与成本、老数据兼容/迁移、验收场景**。明显不涉及的维度直接标“不适用”并简述依据，不查户口式逐项盘问。只挑真正有风险或歧义的项分轮追问，每题附推荐选项及影响；上一轮回答用于收敛下一轮问题。技术事实自行调查，产品取舍交用户。

不要求用户先调用额外的独立访谈流程；需求充分后才落盘规格，未决事项标明，不伪装成已确认。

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

## 首轮合并拍板与实施

1. 落盘 `01-prd.md`（bugfix 为 `01-issues.md`），执行 `prd` 门禁。
2. 对照真实代码和 CURRENT 做首轮技术调研，一次性合并交付：
   - **Spec 挑刺**：与现有代码的冲突、遗漏的边界态和待定取舍；无问题也说明核对范围。
   - **开源轮子对比**：复用/二开 vs 自研，含许可证兼容性、最近维护活跃度、与现有技术栈/体量契合度，记录来源与核对日期。仅调研代码库与开源项目，不混入无关工具检索；bugfix 免此项。
   - **静态 HTML Demo**：standard 涉及新页面/明显交互改版时在 `demo/` 制作纯静态、无构建依赖的 HTML，不放 `node_modules`；用户明确跳过则记录授权。backend/bugfix 免此项。
   合并回报后暂停交用户拍板，不提前编码。bugfix 合并报告问题核对与修复方向。
3. 用户拍板后连续完成：冻结适用的 `02-ui.md` → 生成 `03-plan.md` → 执行 `plan` 门禁 → 按项目既有工程规范实现、审查和真实验收 → 回写 CURRENT → 执行 `closeout` 门禁。静态 Demo 不替代正式功能验证。

老项目缺 CURRENT：方向明确时先落盘 PRD，prd 仅提示缺基线，首轮调研顺手只读扫描代码并补齐文档；发现冲突合并回报。过于陌生聊不清需求时先单独“补基线”。回写只记录已落地能力、约束、运行验证方式与版本演进，不把计划当事实。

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
